# Sidebar skills for Gemini

The same nine Sidebar skills as the Claude plugin, for the Gemini app
(gemini.google.com, the Gemini mobile app, and Gemini on Mac). They are
generated from `plugins/sidebar/skills/`: don't edit `gemini/skills/` by hand.

## Install

1. **Connect Sidebar.** On a computer, open gemini.google.com → **Settings** →
   **Connected Apps** (under **Personal Intelligence** on some accounts) →
   **Add a custom app**, enter the server URL from `plugins/sidebar/.mcp.json`,
   and sign in to your Sidebar account. Custom apps need a personal Google
   account, Gemini history turned on, and (for now) the US and English.
2. **Add the skills.** Download this repository (**Code → Download ZIP**) and
   unzip it. In Gemini, open **Skills** and upload each folder under
   `gemini/skills/` (one skill per upload: a folder, or a zip of it). Turn on
   the ones you want.
3. **Use them** by asking for the task in plain words, or type `/` (or `@`) and
   pick the skill.

To update a skill, upload its folder again: Gemini replaces the whole skill.

## How it differs from Claude

- **The matter folder.** Gemini has no Project, so you keep one folder per
  matter (on your computer or in Google Drive) with `matter.md`, `facts.md`
  and the work folders. Attach the files for the matter at the start of each
  chat. Gemini can't write files: when a skill saves, it gives the whole file
  in the chat with `Save as:` or `Replace:` and its path, and lists every file
  to save at the end. Copy each one into the folder.
- **Lien statements.** Gemini can't hand back your edited Word form, so the
  mechanics-lien skill gives the statement's full text and a change list
  (your form's words, then the new words) to make in your copy of the form.
- **No case viewer.** The side panel with clickable citations is a Claude
  feature. The tools themselves (search, reading cases, citation checks,
  `verify_memo`) work the same.

## Rebuilding after a skill edit

```sh
python3 gemini/build.py            # rewrite gemini/skills/
python3 gemini/build.py --check    # fails if gemini/skills/ is out of date
python3 gemini/build.py --zip DIR  # also write one <skill>.zip per skill
```

The build fails if a patch no longer matches the Claude text, if any output
still mentions Claude or a Project, or if a skill breaks Gemini's limits
(name, 1,024-character description, 100 files, file types).
