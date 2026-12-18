---
name: ef-mediation
description: "Use when preparing a case for mediation: net-to-client scenarios, the confidential mediation statement, client prep, tracking the moves, or drafting the mediated settlement or Rule 11 agreement."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Mediation preparation and agreement

> Changelog: 2026-12-18 v0.2.0 - The mediation spreadsheet is drafted in an `MTD-` copy and the damages and reduction sheets are updated by their own skills; the statement cites the records, never the Med Chron or a workbook; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; sending, serving, filing and signing wait for the attorney's approval; only the parties and their attorneys sign the agreement; payer payments in the scenarios come from documented reimbursement claims; Paid/Incurred is the 41.0105 ceiling; the scenarios deduct only bills the settlement will pay, never Patient Paid or an unprotected bill, and use the reconciled Paid/Incurred whenever the damages note marks the sheet's not to be relied on; Chapter 140 is recorded as verified in its authorities; the mediation spreadsheet is its own `MTD-` file, never the Economic Damages copy that `ef-economic-damages` owns, and carries that copy's reconciled figures and warnings.

## What this does

Gets a case ready for mediation the firm's way: the mediation spreadsheet with net-to-client scenarios, the confidential mediation statement to the mediator, the client's letter and prep meeting, the negotiation tracker for the day, and the mediated settlement (Rule 11) agreement signed before anyone leaves. Everything is a draft for the attorney, who alone decides numbers, authority and what the mediator may share.

It does not resolve liens or send reduction requests (`ef-liens-and-reductions`), does not disburse a settlement (`ef-settlement-distribution`), and does not write a Stowers demand (`ef-stowers-demand`).

## Before you start

Gather these. Ask for anything missing; stop if the mediation date or the mediator is unknown.

- The order or agreement setting mediation: date, time, place or Zoom link, mediator, deadline for submissions, fee per party (`ef-deadlines-dco` has the DCO dates).
- The Economic Damages workbook (medical by provider, paid and incurred, liens, wage loss, property damage) and the Med Chron.
- The case workbook sheets: Chronology, Defense Arguments, Anchors, Principles & Themes, Rules, Language of Case (`ef-case-workbook`).
- The fee contract and any fee sharing agreement; the case expense total; funding payoffs and child support.
- Lien and subrogation amounts, final or estimated (Medicare conditional payments, Medicaid, health plan, hospital liens).
- The settlement history: every demand (including any Stowers demand and its deadline) and offer, with dates; the insurance tower (every policy and limit, including UM/UIM).
- Who attends for each side (adjuster or corporate representative with authority).

Never assume a limit, an offer, a lien or the client's authority. Missing items go to Open items.

## Steps

1. **Calendar.** Enter the mediation and the reminders (60 and 30 days) the firm's DCO calculator uses, the submission deadline and the client prep meeting.
2. **Update the numbers.** Have `ef-economic-damages` and `ef-liens-and-reductions` bring the `MTD-` copies of the Economic Damages and Reduction Requests sheets current; ask for Medicare conditional payment and plan itemizations now if not yet done (`ef-liens-and-reductions`).
3. **Build the mediation spreadsheet** in its own `MTD-` file (`templates/mediation-spreadsheet.md`), never in the Economic Damages copy, which `ef-economic-damages` owns: `MTD-` plus the exact name of the firm's separate mediation spreadsheet if it has one (one that is not the Economic Damages workbook), otherwise `MTD-YY.MM.DD Mediation Spreadsheet; <Last>, <First>`. Take the economic damages from the Economic Damages copy step 2 brought current, with its review note's reconciled figures and not-to-be-relied-on marks, then the net to the client at several gross numbers (the demand, a likely middle, the walk-away floor), with the fee at the contract's rate.
4. **Draft the confidential mediation statement** (`templates/mediation-statement.md`) using the workbook and Med Chron to find the facts, each fact cited to its original record (document and page, Bates or page:line), never to a workbook or the Med Chron, marked for what the mediator may share.
5. **Prepare the presentation** if the attorney wants one (PowerPoint, per the General SOP): the rules, the story, the damage model, the anchors.
6. **Once the attorney approves the client letter, send it and hold the prep meeting** (`templates/client-mediation-letter.md`). Get the client's settlement authority in writing.
7. **On the day**, keep the tracker (`templates/mediation-notes.md`): every move in the Plaintiffs | Mid-Point | Defendants table, the defense arguments as relayed, any mediator's proposal and its deadline.
8. **If it settles**, fill in the agreement for the attorney's review (`templates/mediated-settlement-agreement.md`); the parties and their attorneys sign it before leaving, never you; then hand off to `ef-settlement-distribution`. **If not**, record the impasse, any mediator's proposal, and the follow-up plan (updated demand, Stowers timing, depositions).

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **Net to client decides, not gross.** The client sees what they take home at each number, after fees, expenses, liens, loans and child support, from the mediation spreadsheet.
- **Liens are known before the mediation.** Medicare, Medicaid, plan and hospital-lien numbers set the floor; an unknown lien is an open item, not a zero.
- **The fee comes from the contract.** The firm's mediation sheets use 33% (40% in some matters); use the contract's rate for the stage reached.
- **The damage model.** Documents, losses, witnesses, story (General SOP): every number in the statement traces to a record, and the non-economic number is tied to anchors from the evidence.
- **Know their arguments.** Answer each item on the Defense Arguments sheet, with the record that answers it.
- **Confidential means confidential.** Communications in the mediation are confidential and not admissible (CPRC 154.073); the mediator shares only what we authorize (154.053). Mark every document.
- **Sign before you leave.** A settlement is written and signed at the table by the parties and their attorneys, with every essential term (TRCP 11; CPRC 154.071).
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Work in a copy beside the firm's separate mediation spreadsheet, named `MTD-` plus its exact file name, or with none, in `MTD-YY.MM.DD Mediation Spreadsheet; <Last>, <First>`; if that file exists, ask before replacing it. Never write in the Economic Damages or Reduction Requests copies: they belong to their own skills. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill the templates the step calls for. Every draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-mediation v0.2.0`

The mediation statement also carries `CONFIDENTIAL MEDIATION COMMUNICATION - CPRC 154.073 - FOR THE MEDIATOR ONLY` unless the attorney marks parts shareable. Name files the firm's way (`ef-house-style`), for example `MTD-YY.MM.DD Ltr to Mediator; Confidential Mediation Statement` and `MTD-YY.MM.DD Ltr to Client; Mediation`.

## Verify before you hand it over

- The date, time, place or link, and the deadlines match the order or the mediator's notice exactly.
- Every fact in the statement cites its source (document and page, Bates number, or deposition page:line). Every number cites its bill, EOB, payoff letter, invoice or exhibit by document and page or Bates; the Economic Damages and mediation spreadsheets are calculation aids, never the source.
- The net-to-client arithmetic is recomputed at each scenario, with the fee rate and expense order from the contract.
- Nothing in a client letter or a shareable section states a fact or number the attorney has not approved; nothing from another matter, and no other case's verdict or settlement named.
- Every authority is verified in `references/authorities.md` or marked `[UNVERIFIED]`.

## Open items for attorney review

End every output with this list:

- Settlement authority and the walk-away number (client's written authority pending?).
- Liens or payoffs still estimated, and how they move the floor.
- What the mediator may share with the other side.
- Insurance tower gaps, UM/UIM consent, and any Stowers deadline running.
- Agreement terms still open (payment deadline, release terms, confidentiality, court approval for a minor).
- Citations still `[UNVERIFIED]`, and dates to calendar.
