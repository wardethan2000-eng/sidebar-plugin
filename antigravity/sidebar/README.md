# Sidebar plugin for Antigravity

Bundles the **Sidebar** case-law MCP server (`https://caselaw.tail2644a1.ts.net/mcp`) with all nine litigation and legal research skills adapted for Antigravity workspaces:

- **potential-claims**: elements, limitations periods, last day to file, remedies, defenses, and viability per claim.
- **motion-to-dismiss**: claim-by-claim, element-by-element motion to dismiss analysis from either side.
- **summary-judgment**: readiness, exposure, and statement of uncontroverted facts checked against the record.
- **brief-teardown**: checks opposing briefs for misquotes, bad pins, overruled cases, overstated holdings, and omissions.
- **prefiling-check**: pre-filing citation check, good-law verification, red-teaming, and record-cite verification.
- **recheck-matter**: on-demand recheck of every authority relied on across the matter's files.
- **open-research**: compounding `research/` folder of candidate theories, quick kills, and subquestion memos.
- **mechanics-lien**: Kansas mechanic's lien deadlines, notice steps, support ledger, Exhibit A, and verified lien statement.
- **apply-new-facts**: applies new or changed facts to existing research, revives dead theories, and logs what moved.

## How files work in Antigravity

All nine skills share two files at the root of your active workspace (one workspace per matter) and create them when missing:

- **`matter.md`**: case hub (court, case number, judge, parties, posture, deadlines, file index, rechecks, change log).
- **`facts.md`**: fact ledger (`F-001`, `F-002`, ...) with sources, dates, and statuses.

Skills read and write files directly in your workspace (`claims/`, `motions/`, `briefs/`, `rechecks/`, `research/`, `liens/`).

## Install

Copy or symlink this folder into your Antigravity plugins directory:

```bash
cp -r antigravity/sidebar ~/.gemini/config/plugins/sidebar
```

Then open **Customizations** in Antigravity, enable **Sidebar**, and sign in to Sidebar when prompted on first MCP connection.
