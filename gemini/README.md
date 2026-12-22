# Sidebar for Gemini (Custom App & Gems)

Use the **Sidebar** case-law connector and all nine litigation skills in the Gemini web app (`gemini.google.com`) or Gems.

## 1. Connect Sidebar as a Custom App

1. In Gemini, open **Settings → Apps** (or **Extensions / Custom Apps**) and add a new MCP Custom App.
2. Enter the Sidebar MCP endpoint:
   ```text
   https://caselaw.tail2644a1.ts.net/mcp
   ```
3. Complete OAuth sign-in (or create a Sidebar account) when prompted.

## 2. Build and upload the skill archives

Each skill under `gemini/skills/<skill>/` is adapted for Gemini's matter-folder workflow (reading attached/Drive files and outputting whole files with `Save as:` / `Replace:` headers).

Build uploadable `.zip` archives for all nine skills:

```bash
./scripts/build-gemini-zips.sh
```

This creates `gemini/dist/<skill>.zip` for each skill (`apply-new-facts`, `brief-teardown`, `mechanics-lien`, `motion-to-dismiss`, `open-research`, `potential-claims`, `prefiling-check`, `recheck-matter`, `summary-judgment`). Upload them to Gemini Skills or attach the relevant `SKILL.md` and `references/` files to a Gem.

## 3. How the matter folder works in Gemini

Because Gemini web chat does not write directly to a shared project folder, keep one **matter folder** per case (locally or in Google Drive) containing:

- `matter.md` — case hub (court, parties, deadlines, file index, change log)
- `facts.md` — fact ledger (`F-001`, `F-002`, ...)
- Work subfolders: `claims/`, `motions/`, `briefs/`, `rechecks/`, `research/`, `liens/`

Attach the matter folder's files (or connect Google Drive) at the start of a chat. At the end of a run, each skill prints the exact full files to save under `Save as: <path>` or `Replace: <path>`.

## Keeping `references/matter-files.md` in sync

`references/matter-files.md` is identical across all nine Gemini skill folders. After editing one copy, sync the rest and rebuild the zips:

```bash
cd gemini/skills
for d in */; do [ "$d" = potential-claims/ ] || cp potential-claims/references/matter-files.md "$d/references/"; done
md5sum */references/matter-files.md
cd ../.. && ./scripts/build-gemini-zips.sh
```
