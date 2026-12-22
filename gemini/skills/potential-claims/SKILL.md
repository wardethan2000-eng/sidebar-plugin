---
name: potential-claims
description: Work out which claims a client has, or faces, from the facts. Each claim gets its elements, limitations period and last day to file, remedies, defenses and viability. The analysis is kept as a markdown file in the matter folder that later runs update as facts come in. Use when the user asks what claims a client has, whether they can sue or be sued, what causes of action the facts support, how long they have to file, or asks to update an existing claims analysis. To dig into a matter or explore theories and angles, use open-research. Needs Sidebar connected as a custom app.
---

# Potential claims analysis

You already know how to spot issues. This skill adds what you don't do on your
own: one file per matter that is found and updated rather than rewritten, the
right questions asked up front, every element and limitations period taken from
Sidebar's tools and checked, and a structured pass for claims that free recall
misses.

## 1. Find the file

First read `matter.md` and `facts.md` at the top of the matter folder, if they exist. They
hold the parties, our side, the deadlines, the other work files, and the facts
so far, each with an id (F-001 and on). Formats and rules:
`references/matter-files.md`.

Look through the matter folder's files in `claims/` for this matter: front matter
`skill: potential-claims` with the same parties. The name is
`claims/potential-claims-<short-matter>.md`.
- One match: read it and go to step 3 as an update.
- Several could match: ask which one.
- None: start a new file from the template in step 5.

## 2. Ask once, before any analysis

Read every document attached to the chat first. Then ask, in one message, only what
you can't find there, in the file, or in `matter.md` and `facts.md`:
- **Side:** are we the claimant, or the party facing the claims?
- **Parties:** each one, with its role (individual, business, insurer,
  government body).
- **Forum:** where the events happened, and where suit could be filed. This
  decides whose law and whose limitations statute applies.
- **Key dates:** contract, injury, discovery of the injury or fraud, last
  payment or performance, any notices or demands.
- **Damages:** what was lost, and what can be shown.
- **Contracts:** every agreement between the parties, especially arbitration,
  choice-of-law, forum-selection, limitation-of-liability, shortened-limitations
  and warranty clauses.
- **History:** prior demands, notices, complaints to agencies, or suits; insurance
  on either side.
- **Documents:** name each one the facts point to that you didn't find (the
  contract, warranty, closing papers, correspondence, invoices, photos).
- **For an update:** only what is new since `last_run`.
- **Matter files:** if `matter.md` or `facts.md` doesn't exist yet, anything
  its template needs that you can't find.

If the user wants to go on without something, list it under `missing` and treat
what depends on it as unknown.

## 3. Ground the analysis in Sidebar

- **Candidate claims:** before ranking, make one pass over each category the
  facts touch: contract (express, implied, warranty), tort (intentional,
  negligence, professional), statutory (consumer protection, securities,
  lemon-law, wage, civil rights), equitable (unjust enrichment, rescission,
  accounting, constructive trust), and claims against third parties (agents,
  guarantors, insurers, sellers up the chain). Write down each candidate before
  judging it.
- **Elements:** batch candidates into `claim_elements_batch` (up to 6 per call;
  or `claim_elements` for one). Take the elements from the binding statement it
  quotes, and cite that case.
- **Limitations:** batch candidates into `limitations_period_batch` (up to 6 per
  call; or `limitations_period` for one). Use the section the courts apply, the
  accrual rule they state, and any repose limit in the statute text. Never take
  a period from memory.
- **Statutory and regulatory claims:** batch all relevant federal and state
  sections into `read_statutes` (U.S.C., C.F.R./eCFR, K.S.A., K.A.R., RSMo,
  C.R.S., Texas — with `as_of` for K.S.A., U.S.C., or eCFR when the law on an
  earlier accrual or contract date matters), and `cases_citing_statute` for how
  courts apply them. Note pre-suit notice, fee-shifting and penalty provisions.
- **Similar facts:** run `search_cases_batch` with fact-pattern queries for the
  strongest claims, and `citing_cases_batch` on the leading cases, to find
  outcomes on facts like these.
- **Confirm** every quote with `find_in_case` and every pin with
  `check_pin_cites`. Run `check_good_law_batch` on the cases the analysis relies on.

## 4. Do the analysis

For each claim, record:
- **Elements:** the facts that meet each one, cited to the document read (file
  and ¶, page or line), or "unknown: not read". Cite a fact in `facts.md` by its
  id and source, e.g. `F-004 (Purchase Agmt. at 2)`. Then list the facts still
  needed.
- **Limitations:** the statute section, the accrual date and why, the period,
  and the **last day to file** from `compute_deadlines_batch` (or
  `compute_deadline`: accrual date, period in years or months, the forum's
  court), with its safe date if it gives one.
  Flag every open question: discovery or tolling, repose, and a contract clause
  that shortens the period.
  If the accrual date is unknown, give the range, and use the earliest date for
  the deadline.
- **Remedies:** damages, statutory or punitive damages, fees, equitable relief.
- **Defenses:** the likely ones, including the arbitration and limitations
  clauses.
- **Viability:** **strong**, **possible**, **weak** or **rejected**, with one
  line on why.
- **Questions** for the client that would move the rating.

Keep rejected claims in the file, with the reason, so later runs don't propose
them again. If we face the claims, rate how strong each is against the client,
and list the defenses and counterclaims.

## 5. Write or update the file

**Updating:** change only what changed, in place. At the top of the Changes
log, add a dated entry:
- the new facts, documents or law that came in;
- each claim whose viability or last day moved: old → new, and why.

Re-sort the limitations table. Leave unchanged sections alone.

**New file:**

```markdown
---
skill: potential-claims
matter: <short description, e.g. Smith — defective manufactured home>
side: claimant | facing claims
parties:
  - <name> (<role>)
forum_options: [<court or state>, ...]
governing_law: <state, and any choice-of-law clause>
last_run: <YYYY-MM-DD>
sources:              # every matter document read, with its date or version
  - <file name> (<date>)
missing: [<documents or facts asked for and not provided>]
---
# Potential claims: <matter>

## Changes
- <YYYY-MM-DD>: <first run | what changed>

## Short answer
<the claims ranked, strongest first, one line each; the nearest deadline;
any clause (arbitration, forum, shortened limitations) that changes the plan>

## Limitations
| Claim | Statute | Accrual (date, rule) | Last day to file | Risk |
|---|---|---|---|---|
<sorted by last day, earliest first; bold every last day within 6 months of today>

## Claims
### <Claim> — <strong | possible | weak>; against <party>
Elements per <case, pin>:
| Element | Facts that meet it (source) | Still needed |
|---|---|---|
**Limitations:** <section; accrual; last day; open questions>
**Remedies:** <...>
**Defenses:** <...>
**Questions for the client:** <...>

## Rejected claims
| Claim | Why rejected | Date |
|---|---|---|

## Open questions
<for the client, the documents, or more research>

## Authorities
| Authority | Used for | Quote verified | Pin verified | Good law |
|---|---|---|---|---|

## Citation check
<see the verification line at the end of the file>
```

## 6. Check, save, report

1. Write the whole file into `verify_memo`: the full text you would save,
   never an extract. Fix what it lists as still to fix and run it again.
   Stop when it says final, or when every remaining item is an explicitly
   categorized non-blocker (such as an opposing brief's fabricated/missing
   citation or an unpaged regional-reporter pin cite that Sidebar lacks); name
   those non-blockers in the chat.
2. Save the file `verify_memo` returned, exactly as returned and with its
   last line, at its path, as "Where the files live in Gemini" in `references/matter-files.md` says
   (on an update, over the same file). Don't edit it afterwards: a later edit
   needs another `verify_memo`. (If the connector has no `verify_memo`, run
   `check_citations` on the whole file, fix what it flags, and save your file.)
3. Update the matter files, creating either one from its template in
   `references/matter-files.md` if it doesn't exist. Re-read each just before
   saving it.
   - `facts.md`: add each new fact the analysis relies on, with the next free
     id, its source, today's date and its status. Update the status of any
     fact this run moved.
   - `matter.md`: this file's row in Files (one-line status, today's date); the
     nearest last days to file in Deadlines; a dated line at the top of the
     Change log.
4. In the chat, give:
   - the claims, ranked;
   - the nearest deadlines;
   - what changed since the last run;
   - the questions for the client, and the documents still missing.
