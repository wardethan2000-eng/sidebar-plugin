# Sidebar plugin marketplace

This repository is a Claude plugin marketplace with one plugin, **Sidebar**: the Sidebar case-law
connector plus skills for litigation work (potential claims, motion to dismiss, summary judgment,
checking the other side's brief, a pre-filing check of our own draft, an on-demand recheck of
the matter's authorities, open-ended research kept as a compounding folder of memos, and applying
new facts to that research). See [plugins/sidebar/README.md](plugins/sidebar/README.md).

## Install in Claude

1. In Claude (web or desktop), open **Plugins** in the sidebar (called **Customize** on some accounts).
2. Click **Add → Add marketplace → Add from a repository** and enter `wardethan2000-eng/sidebar-plugin`.
3. Open **Discover**, choose **Sidebar**, and click **Add**.
4. On the plugin's **Connectors** tab, connect Sidebar and sign in (or create an account).

In Claude Code: `/plugin install sidebar --marketplace wardethan2000-eng/sidebar-plugin`

## Install in Gemini

The same skills, generated for the Gemini app, are in `gemini/skills/`. See [gemini/README.md](gemini/README.md).

## Releasing a change

Edit the plugin under `plugins/sidebar/`, bump `version` in `plugins/sidebar/.claude-plugin/plugin.json`,
and push to `main`. Then run `python3 gemini/build.py` and commit `gemini/skills/` with it, so the Gemini
copies match (`python3 gemini/build.py --check` fails when they don't).

`references/matter-files.md` is copied into every skill folder. After editing it, copy it to the others and
check that they match:

```sh
cd plugins/sidebar/skills
for d in */; do [ "$d" = potential-claims/ ] || cp potential-claims/references/matter-files.md "$d/references/"; done
md5sum */references/matter-files.md
```

The workflows are skills, not commands: in Claude chat a plugin's `commands/` load as skills anyway, with no
slash command, so skills behave the same everywhere.
