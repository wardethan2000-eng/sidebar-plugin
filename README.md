# Sidebar plugin

Multi-platform plugin and skill bundle for **Sidebar**: the Sidebar case-law MCP connector
(`https://caselaw.tail2644a1.ts.net/mcp`) plus nine skills for litigation work (potential claims,
motion to dismiss, summary judgment, checking the other side's brief, a pre-filing check of our own
draft, an on-demand recheck of the matter's authorities, Kansas mechanic's liens, open-ended
research kept as a compounding folder of memos, and applying new facts to that research).

Supported clients:
- **Claude (web, desktop, Claude Code):** [`plugins/sidebar/`](plugins/sidebar/README.md)
- **Antigravity:** [`antigravity/sidebar/`](antigravity/sidebar/README.md)
- **Gemini (web app Custom App & Gems):** [`gemini/`](gemini/README.md)

## Install in Claude

1. In Claude (web or desktop), open **Plugins** in the sidebar (called **Customize** on some accounts).
2. Click **Add → Add marketplace → Add from a repository** and enter `wardethan2000-eng/sidebar-plugin`.
3. Open **Discover**, choose **Sidebar**, and click **Add**.
4. On the plugin's **Connectors** tab, connect Sidebar and sign in (or create an account).

In Claude Code: `/plugin install sidebar --marketplace wardethan2000-eng/sidebar-plugin`

## Install in Antigravity

Copy the Antigravity plugin bundle into your local Antigravity plugins directory:

```sh
cp -r antigravity/sidebar ~/.gemini/config/plugins/sidebar
```

Enable **Sidebar** in Antigravity Customizations and sign in when prompted. See
[antigravity/sidebar/README.md](antigravity/sidebar/README.md).

## Install in Gemini (Custom App & Gems)

1. Connect `https://caselaw.tail2644a1.ts.net/mcp` as a Custom App in Gemini and sign in.
2. Run `./scripts/build-gemini-zips.sh` to build the uploadable skill archives in `gemini/dist/`.
3. Upload the skill zips (or attach them to Gems). See [gemini/README.md](gemini/README.md).

## Releasing a change

Edit the plugin under `plugins/sidebar/` (Claude), `antigravity/sidebar/` (Antigravity), and/or
`gemini/skills/` (Gemini web), bump `version` in `plugins/sidebar/.claude-plugin/plugin.json` and
`antigravity/sidebar/plugin.json`, and push to `main`.

`references/matter-files.md` is copied into every skill folder within each platform directory. After
editing it, copy it to the other skills in that directory and check that they match:

```sh
cd plugins/sidebar/skills   # or antigravity/sidebar/skills, or gemini/skills
for d in */; do [ "$d" = potential-claims/ ] || cp potential-claims/references/matter-files.md "$d/references/"; done
md5sum */references/matter-files.md
```

The workflows are skills, not commands: in Claude chat a plugin's `commands/` load as skills anyway, with no
slash command, so skills behave the same everywhere.
