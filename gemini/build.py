#!/usr/bin/env python3
"""Build the Gemini copies of the Sidebar skills from the Claude plugin.

The skills under plugins/sidebar/skills/ are the only source. Gemini reads the
same SKILL.md format (name + description front matter, reference files opened
when needed), so the text carries over except where it relies on Claude
Projects for the matter files: Gemini has no shared project folder, so the
user keeps the matter folder and attaches it, and a skill "saves" by giving
the whole file in the chat (gemini/saving.md, added to matter-files.md).

    python3 gemini/build.py            # rewrite gemini/skills/
    python3 gemini/build.py --check    # fail if gemini/skills/ is out of date
    python3 gemini/build.py --zip DIR  # also write one <skill>.zip per skill

Every exact patch must match the source the stated number of times, so a skill
edit that moves the text fails the build instead of silently shipping Claude
wording to Gemini.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "plugins" / "sidebar" / "skills"
OUT = ROOT / "gemini" / "skills"
SAVING = (ROOT / "gemini" / "saving.md").read_text()

GUIDE = '"Where the files live in Gemini" in `references/matter-files.md`'

# (file glob relative to a skill folder or "*", old, new, expected count per file)
EXACT: list[tuple[str, str, str, int]] = [
    # matter-files.md: the save rules, then the Gemini section after the rules
    ("references/matter-files.md",
     "- Re-read a file just before you save it: another chat in the Project may have\n"
     "  changed it since you read it. Add your lines and change only what this run\n"
     "  changed. Leave everything else as it is.\n"
     "- Save with the Projects tool at the root path (`matter.md`, `facts.md`),\n"
     "  overwriting the file.\n",
     "- Build each save on the newest copy of the file in this chat. Add your lines\n"
     "  and change only what this run changed. Leave everything else as it is.\n"
     "- Save both as whole files at the top of the matter folder (`matter.md`,\n"
     "  `facts.md`), as the next section says.\n", 1),
    ("references/matter-files.md",
     "  above `## Change log`. Never rename, merge or drop a heading.\n",
     "  above `## Change log`. Never rename, merge or drop a heading.\n\n" + SAVING, 1),
    ("references/matter-files.md",
     "Every Sidebar skill shares two files at the root of the Claude Project:",
     "Every Sidebar skill shares two files at the top of the matter folder:", 1),
    # open-research/formats.md
    ("formats.md",
     "Everything lives under `research/` in the Claude Project. Save with the\n"
     "Projects tool. Ids are never reused:",
     "Everything lives under `research/` in the matter folder. Save as\n"
     + GUIDE + " says. Ids are never reused:", 1),
    # mechanics-lien: Gemini can't hand back an edited Word file
    ("SKILL.md",
     "- The user's lien statement form, or a lien they filed before, as a Word file\n"
     "  in the Project, if it isn't there already. Say that the draft will be made by\n"
     "  editing that file.",
     "- The user's lien statement form, or a lien they filed before, as a Word file\n"
     "  attached to the chat, if it isn't there already. Say that the draft will\n"
     "  follow that file word for word.", -1),
    ("SKILL.md",
     "- **Edit the form; don't rebuild it.** Copy the user's Word file and change\n"
     "  only the client-specific text inside it:",
     "- **Edit the form; don't rebuild it.** You can't hand back an edited Word\n"
     "  file here, so give the user two things: the statement's full text, which is\n"
     "  the form's own text with only the client-specific parts changed, and a\n"
     "  change list (the form's words, then the new words) for them to make in\n"
     "  their copy of the form. Change only the client-specific text:", -1),
    ("SKILL.md",
     "If the Project asks for a font the form doesn't use, ask which wins.",
     "If those instructions ask for a font the form doesn't use, ask which wins.", -1),
    ("references/lien-statement-template.md",
     "Use the user's own form when it is in the Project, by editing a copy of their file.",
     "Use the user's own form when it is attached, following it word for word (SKILL.md step 7).", 1),
]

# Applied to every file after the exact patches. \s+ keeps the source's line breaks.
def _w(phrase: str) -> str:
    return r"\s+".join(map(re.escape, phrase.split()))

REGEX: list[tuple[str, str]] = [
    (_w("with the Projects tool at its path"), "at its path, as " + GUIDE + " says"),
    (_w("over the memo with the Projects tool"), "over the memo, as " + GUIDE + " says"),
    (_w("with the Projects tool"), "in the chat, as " + GUIDE + " says"),
    (_w("in the Claude Project's research/ folder"), "in the matter's research/ folder"),
    (_w("the Claude Project"), "the matter folder"),
    (_w("at the Project root"), "at the top of the matter folder"),
    (_w("List the Project's files and look in"), "Look through the matter folder's files in"),
    (_w("Read every document in the Project first."), "Read every document attached to the chat first."),
    (_w("in a new chat in the same Project"), "in a new chat with the saved files attached"),
    (_w("uploaded to the Project"), "attached to the chat"),
    (_w("every Project document read"), "every matter document read"),
    (_w("Needs the Sidebar connector."), "Needs Sidebar connected as a custom app."),
    (r"the(\s+)Project\b", r"the\1matter folder"),
]

LEFTOVER = re.compile(r"\bClaude\b|\bProjects?\b")
ALLOWED_EXT = {".md", ".txt", ".json", ".yaml", ".csv"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def _apply_exact(rel: str, text: str) -> tuple[str, set[int]]:
    used = set()
    for i, (target, old, new, count) in enumerate(EXACT):
        if rel != target and not rel.endswith("/" + target):
            continue
        n = text.count(old)
        if n == 0:
            continue
        if count > 0 and n != count:
            sys.exit(f"{rel}: patch {i} matched {n} times, expected {count}")
        text = text.replace(old, new)
        used.add(i)
    return text, used


def build(out: Path) -> None:
    if out.exists():
        shutil.rmtree(out)
    used: set[int] = set()
    problems = []
    for skill in sorted(p for p in SRC.iterdir() if p.is_dir()):
        files = sorted(f for f in skill.rglob("*") if f.is_file())
        if len(files) > 100:
            problems.append(f"{skill.name}: {len(files)} files (Gemini allows 100)")
        for f in files:
            rel = f.relative_to(skill).as_posix()
            if f.suffix not in ALLOWED_EXT:
                problems.append(f"{skill.name}/{rel}: file type Gemini may refuse")
            text, u = _apply_exact(rel, f.read_text())
            used |= u
            for pat, rep in REGEX:
                text = re.sub(pat, rep, text)
            for m in LEFTOVER.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{skill.name}/{rel}:{line}: still says {m.group(0)!r}")
            dest = out / skill.name / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
        fm = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", (out / skill.name / "SKILL.md").read_text())
        if not fm:
            problems.append(f"{skill.name}: SKILL.md front matter not name + description")
            continue
        name, desc = fm.groups()
        if name != skill.name or not NAME_RE.match(name) or len(name) > 64:
            problems.append(f"{skill.name}: bad name {name!r}")
        if len(desc) > 1024:
            problems.append(f"{skill.name}: description {len(desc)} chars (Gemini allows 1,024)")
    for i in set(range(len(EXACT))) - used:
        problems.append(f"patch {i} ({EXACT[i][0]}) matched nothing")
    if problems:
        sys.exit("\n".join(problems))


def tree(d: Path) -> dict[str, bytes]:
    return {f.relative_to(d).as_posix(): f.read_bytes() for f in d.rglob("*") if f.is_file()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--zip", type=Path)
    a = ap.parse_args()
    if a.check:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp) / "skills")
            if tree(Path(tmp) / "skills") != tree(OUT):
                sys.exit("gemini/skills/ is out of date: run python3 gemini/build.py")
        print("gemini/skills/ is up to date")
        return
    build(OUT)
    if a.zip:
        a.zip.mkdir(parents=True, exist_ok=True)
        for skill in sorted(p for p in OUT.iterdir() if p.is_dir()):
            with zipfile.ZipFile(a.zip / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
                for f in sorted(skill.rglob("*")):
                    if f.is_file():
                        z.write(f, f.relative_to(skill).as_posix())
    print(f"built {len(list(OUT.iterdir()))} skills in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
