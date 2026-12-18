---
name: ef-trial-outline
description: Use when a case is set for trial and the firm needs its Pretrial or Trial Outline, motion in limine, TRCP 194.4 witness or exhibit list, deposition designations, order of proof or jury charge.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Pretrial and Trial Outlines

> Changelog: 2026-12-18 v0.2.0 - Pretrial and Trial Outlines are drafted in `MTD-` copies and main-workbook sheets in its `MTD-` copy; charge evidence is cited by exhibit, Bates or page:line; an `MTD-` file is never cited; every file it creates starts with `MTD-`, which only a person removes; damages proof is the records, never the Med Chron or a workbook; the outline templates give their `MTD-` workbook names.

## What this does

Builds the firm's two trial workbooks for one matter set for trial, and the pretrial filings that come out of them: the Pretrial Outline (designations, pretrial log, both sides' motions in limine, both sides' witness and exhibit lists) and the Trial Outline (timing, order of proof, opening, witness direct and cross sheets, custodian sheet, closing), plus Plf's Motion in Limine, Plf's TRCP 194.4 Witness List and Exhibit List, deposition designations and Plf's Proposed Jury Charge. Everything is a draft for the trial attorney.

It does not write the voir dire outline (`ef-voir-dire`) or build the rules, themes, anchors and case language the outlines reuse (`ef-rules-and-themes`). It does not draft the demand (`ef-stowers-demand`).

## Before you start

Gather these from the matter file. If one is missing, ask; if a deadline or ruling is unknown, stop and list it under Open items rather than guess.

- Trial setting, court, and the court's docket control order (DCO) and any trial preparation order or court procedures (pleadings folder; DCO calendar). These set the exchange dates for limine, lists, designations and charge.
- Live pleadings: Plf's live petition and Def's live answer, including affirmative defenses (they decide what the charge must submit and what Def bears the burden on).
- The main case workbook ("0 - Client, Name"): Witness Index, Production Index, Evidence Index, Deposition Index, Theory & Law, Jury Charge, Rules, Principles & Themes, Language of Case, Defense Arguments, Credibility Issues.
- Discovery: both sides' disclosures and supplements, expert designations (DEW), discovery responses, deposition transcripts with exhibits.
- Damages proof: the medical and billing records, CPRC 18.001 affidavits served and any counteraffidavits, EOBs, the life care plan, each cited by exhibit, Bates or page. The Med Chron and the Economic Damages workbook help find and total them; they are never the proof.
- Def's motion in limine, witness list, exhibit list and designations, once served.
- The assigned court's standing order in limine, if it has one (the court's own published copy).

Never assume a date, amount, ruling, witness's availability or what a witness will say. A fact with no source goes to Open items.

## Steps

1. **Calendar the pretrial deadlines** from the DCO and trial preparation order, and the rule deadlines in `references/playbook.md` (TRCP 194.4 at least 30 days before trial unless the court orders otherwise; TRE 902(10) service at least 14 days before trial; TRCP 193.7 notice; CPRC 18.001 dates). Count with TRCP 4. Write each into the Pretrial log (Date | Note | Update).
2. **Work the Case Checklist's Trial Preparation block** (`references/playbook.md`, section 1): records complete, discovery and DEW supplemented, pleadings reviewed, pretrial documents listed with due dates.
3. **Build the charge first.** Fill the Jury Charge sheet of the main workbook's `MTD-` copy (Charge & Special Instruction | Note (CF) | Evidence | Evidence in Case | Case Law): every question, definition and instruction Plf needs, and the evidence that supports each. Draft Plf's Proposed Jury Charge from `templates/proposed-jury-charge.md`.
4. **Witness lists.** Fill P's Witness List from the Witness Index, disclosures and DEW, then the filed list from `templates/witness-list.md`, separating witnesses Plf expects to present from those it may call if the need arises (TRCP 194.4(a)(1)). Fill D's Witness List from Def's filings with the objection and impeachment analysis.
5. **Exhibit lists.** Number Plf's exhibits by group with reserved number blocks, Bates ranges and an admissibility analysis for each (`templates/exhibit-list.md`). Fill D's Exhibit List with Plf's objections.
6. **Deposition designations.** For each deponent who will not testify live, fill P's Deposition Designations (Section | Page : Line | Cut | Note | Objection | Counter-Cut | Cross Reference); then answer Def's designations with objections and counter-cuts.
7. **Motions in limine.** Fill P's Motion in Limine in the firm's four blocks (general, other general, case specific, affirmative) from `references/limine-topics.md`; draft the motion from `templates/motion-in-limine.md`. Fill D's Motion in Limine with Plf's position and case law for each item.
8. **Trial Outline.** Fill the timing sheet, the Order of Proof (every witness tied to a theme and an element of the charge), opening, one sheet per witness (direct or cross), the custodian sheet if billing proof is contested, and closing (`templates/trial-outline.md`).
9. **Trial notebook.** List the tabs in the firm's order (`templates/trial-outline.md`, last section) and what goes behind each.
10. **Verify** (below), then hand over with Open items.

## Playbook

The full rules are in `references/playbook.md` and the limine topics in `references/limine-topics.md`. Never miss these:

- **The charge drives everything.** Each witness in the Order of Proof names the element of the charge it proves; each exhibit names the question it supports. An element with no witness or exhibit is an Open item, not a gap to fill with argument.
- **Two outlines, fixed columns.** Use the Pretrial and Trial Outline sheets and column orders exactly as `templates/pretrial-outline.md` and `templates/trial-outline.md` set them. Every sheet keeps its Date | Note | Update log.
- **TRCP 194.4 lists split "expects to" from "may if the need arises"**, for witnesses and for exhibits, and are served and filed at least 30 days before trial unless the court orders otherwise.
- **Exhibits are grouped and numbered with reserved blocks**, so a late record slots into its group; medical records and billing records are separate exhibits per provider, with the date range and page count; billing exhibits show whether an 18.001 affidavit is on file.
- **Limine: adopt the court's standing order first, then add the firm's general, case-specific and affirmative items**; each item has its own Agreed / Granted / Denied / Modified line and cites its basis (TRE, TRCP, statute or case).
- **A limine ruling preserves nothing.** Object again at trial (TRE 103(a)); offer excluded evidence by an offer of proof before the charge is read (TRE 103(c)).
- **Opening states what Plf expects to prove and the relief sought** (TRCP 265(a)); it is not argument. Closing opens with the whole case; rebuttal only answers Def (TRCP 269(b)).
- **Charge requests are separate from charge objections** and are tendered in writing in substantially correct wording (TRCP 273, 274, 278).
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - Pretrial Outline; <Plaintiff> v. <Defendant>`, `MTD-0 - Trial Outline; <Plaintiff> v. <Defendant>`); if that copy exists, ask before replacing it. Never cite an `MTD-` file.

## Output

Fill, as the task needs:

- `templates/pretrial-outline.md` (the 9-sheet Pretrial Outline, in `MTD-0 - Pretrial Outline; <Plaintiff> v. <Defendant>`)
- `templates/trial-outline.md` (the Trial Outline, in `MTD-0 - Trial Outline; <Plaintiff> v. <Defendant>`, and the trial notebook tab list)
- `templates/motion-in-limine.md`, `templates/witness-list.md`, `templates/exhibit-list.md`, `templates/proposed-jury-charge.md`

Every output starts with the header `DRAFT - FOR ATTORNEY REVIEW - ef-trial-outline v0.2.0`. Name files the firm's way (`ef-house-style`), for example `MTD-YY.MM.DD Plf's Motion in Limine`, `MTD-YY.MM.DD Plf's TRCP 194.4 Witness List`, `MTD-YY.MM.DD Plf's TRCP 194.4 Exhibit List`, `MTD-YY.MM.DD Plf's Deposition Designations; <Deponent>`, `MTD-YY.MM.DD Plf's Proposed Jury Charge`.

## Verify before you hand it over

- Every witness, exhibit and designation cites its source (Bates range, deposition page:line, DEW, disclosure).
- Every charge element has at least one witness or exhibit in the Order of Proof, and every Order of Proof row names an element.
- Exhibit numbers are unique and continuous within groups; Bates ranges match the Production Index; no exhibit is listed twice.
- Each deadline states its rule and trigger and was counted under TRCP 4; anything set by the DCO quotes the DCO date.
- Limine items do not contradict the court's standing order (an item the standing order already decides is adopted, not re-argued).
- Every statute, rule and case is in `references/authorities.md` as verified or is marked `[UNVERIFIED]`. No invented citation, pin cite or quotation.
- Nothing from another matter; every example name is a placeholder.

## Open items for attorney review

End every output with this list: rulings still needed (limine, objections to exhibits and designations, 18.001 disputes); witnesses whose availability or method (Live, Video, Depo, DWQ) is unconfirmed; charge elements without proof; deadlines to calendar with their source; judgement calls (which limine items to press, which experts to call, what to designate); every `[UNVERIFIED]` citation.
