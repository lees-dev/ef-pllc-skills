---
name: ef-client-deposition-prep
description: Use when the defense notices our client's deposition, or when asked to prepare the client to testify, e.g. "send the depo prep letter" or "outline the prep meeting for the client's deposition".
metadata:
  version: "0.3.0"
  updated: "2026-12-18"
---

# Client deposition preparation

> Changelog: 2026-12-18 v0.3.0 - The client testifies from present memory: the rule that the client must not contradict earlier answers and the letter's set answer to "Is that all?" are gone, and any difference from an earlier answer, statement or record goes to the attorney for any correction or supplementation; a person sends the notice to the client only after the attorney approves it, and nothing goes out without that approval; symptom matching is the attorney's check of the records, never a rule that the client's description must match the diagnoses, and the drafts give the client no answer to a question of fact.

## What this does

When the defense notices our client's deposition, this skill does the firm's three jobs: it handles the notice, drafts the firm's standard deposition letter to the client, and builds the agenda for the prep meeting. The goal is a client who testifies truthfully and calmly from their own memory, with any difference from the mechanism of injury, the medical records or their earlier answers known to the attorney before the deposition.

It does not summarize a deposition after it is taken (`ef-deposition-summary`), and it does not prepare a non-party or expert witness.

## Before you start

Gather these. Ask for anything missing; never guess a date, time or place.

- The deposition notice: date, time, place or remote link, the noticing party, and whether it carries a subpoena duces tecum (SDT).
- The client's preferred language and how they want the letter sent (mail, email, text).
- The case basics, found through the main case workbook and Med Chron and cited to the records they point to: date of incident, mechanism of injury (MOI), diagnoses, treatment timeline, pre-existing conditions, prior and later injuries or claims, and the issues list.
- The client's written discovery answers (interrogatories, required disclosures) and any recorded statement. Where the client now remembers something different or more, they testify to what they remember, and the attorney reviews the difference and decides on any correction or supplementation.
- The name of the attorney who will defend the deposition, and the date of the prep meeting.

If the notice is missing, or it gives no date, stop and ask. If the date conflicts with the calendar, or the notice gives less notice than is reasonable, flag it to the attorney before anything goes to the client.

## Steps

1. **Handle the notice (Depositions SOP).** Save the defense correspondence to Correspondence and the notice to the deposition Notices folder. Name the received notice `YY.MM.DD Def (<Party>) NOD; <Deponent> (<date> @ <time>, in person | via Zoom)`, with `NOD & SDT` when a subpoena duces tecum is attached. Calendar the deposition and check for conflicts. If there is an SDT, calendar its response date. Note any logistics (an interpreter, the documents, other depositions to take first). Ask the attorney whether to quash, move or limit it. Only an objection to the deposition's time and place, made by a motion to quash or for protective order filed by the third business day after service of the notice, stays the deposition automatically (TRCP 199.4). A motion on any other ground (scope, the SDT's documents, privilege) does not stay it: the client attends unless the parties agree or the court rules. Once the attorney approves that communication, a person sends the notice to the client.
2. **List the documents.** If the notice has an SDT, list each category it requests. Mark what the firm already holds, what the client must bring, and what the attorney should review for objection or privilege. Produce nothing until the attorney decides.
3. **Draft the client letter** from `templates/client-deposition-letter.md`. Fill in the date, time, place or link, the defending attorney, the prep-meeting date, and the documents section (or delete that section when there is no SDT). Keep the numbered pointers as the template words them, not as an older copy of the firm's letter does: the older letter's pointer 18 gave the client a set answer to "Is that all?", and the template's does not. Use the client's language. A translation is a separate draft for attorney review.
4. **Build the prep-meeting agenda** from `templates/prep-meeting-agenda.md`, filled from the file. Every fact in it cites its source (document and page). Bring the case's weak points to the top (see Playbook).
5. **List what the client must review** before the meeting. Their own discovery answers and recorded statements only. Never send them the attorney's notes, the Med Chron rationale columns or any work product.
6. **Close out.** Add the deposition to the Deposition Index of the main workbook's `MTD-` copy (`ef-case-workbook`): Party Noticing | Deponent | Date | Affiliation | Notes. Add calendar entries for the prep meeting and the deposition.

## Playbook

The full rules are in `references/playbook.md`. These are the ones never to miss:

- **Truth first.** The client answers from what they remember now. The prep compares that with the mechanism of injury, the records and their prior answers. Where it differs, or the client remembers more, the attorney finds out before the defense does and decides whether an earlier answer needs correction or supplementation; the client never changes an answer to match. Never script an answer, never give the client a set answer to a question of fact, and never suggest a fact.
- **Symptom matching is the attorney's check.** The firm wins on credibility: the incident must make sense, the mechanism must be able to cause the injury, and the defense will compare the client's description of their symptoms and daily limits with the diagnoses. The meeting walks the client through their own treatment timeline in order, and the client describes their symptoms and limits as they remember them. Where that differs from the diagnoses or the records, the attorney learns it before the deposition; never ask the client to bring their description into line with the diagnoses.
- **Surface the issues early.** Gaps in treatment, pre-existing conditions, prior or later accidents and claims, social media, and anything the client said in a record that sounds wrong all come up in prep, never for the first time at the deposition.
- **The rules at the table.** Objections are limited to "Objection, form", "Objection, leading" and "Objection, non-responsive". The client keeps answering unless told not to. Private conferences are allowed only to decide whether to assert a privilege, or during agreed breaks. Each side has six hours with the witness. The letter explains all of this because the client cannot ask during the deposition.
- **Privilege.** The client does not discuss conversations with the firm or documents prepared for the case. The prep meeting is where those questions get answered.
- **Plain words.** The letter and the agenda are written for the client, not for lawyers.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

1. The client letter (`templates/client-deposition-letter.md`), headed `DRAFT - FOR ATTORNEY REVIEW - ef-client-deposition-prep v0.3.0` until the attorney approves it. The header is removed only for the final, signed letter.
2. The prep-meeting agenda (`templates/prep-meeting-agenda.md`), an internal work-product document that keeps the draft header.
3. The notice handling: the file name, calendar entries and Deposition Index row.

Name the letter `MTD-YY.MM.DD Ltr to Client; Deposition Preparation` (`ef-house-style`).

## Verify before you hand it over

- The date, time, place or link, and the deposition's format all match the notice exactly.
- The documents section lists the SDT categories as the notice words them, or is deleted when there is no SDT.
- Every fact in the agenda cites its source. Nothing in the client letter states a case fact the attorney has not approved.
- Neither draft gives the client an answer to a question of fact, suggests a fact, or tells them to stay consistent with an earlier answer or the diagnoses. The letter's process pointers (saying they are answering from memory, saying "I don't know" when they do not know, asking for clarification or to see a document) are kept as the template words them; each difference between the client's memory and an earlier answer, statement or record is listed for the attorney.
- The rule statements match `references/authorities.md`. Anything not listed there as verified is marked `[UNVERIFIED]`.
- Nothing from another client's matter.

## Open items for attorney review

End both drafts with this list:

- Whether to quash, move or limit the deposition or the SDT, and the response date.
- SDT documents still to be gathered or reviewed for privilege.
- The weak points the prep must cover (gaps, pre-existing conditions, prior claims, inconsistent statements), each with its source.
- Whether an interpreter is needed, and who books one.
- Anything in the file or the client's memory that differs from the client's discovery answers or recorded statements, and whether to correct or supplement them.
