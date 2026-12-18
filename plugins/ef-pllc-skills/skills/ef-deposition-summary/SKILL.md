---
name: ef-deposition-summary
description: Use when asked to summarize or digest a deposition transcript for an EF PLLC matter, or to pull its admissions, inconsistencies or trial cuts into the case workbook.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Deposition Summary

> Changelog: 2026-12-18 v0.2.0 - Workbook pieces go in `MTD-` copies of the main workbook and Pretrial Outline, never the firm's files; prior statements cite the provider's record, not the Med Chron; an `MTD-` file is never cited, so the Witness Index's `References` cite the transcript and exhibits, never the summary; every file it creates starts with `MTD-`, which only a person removes.

## What this does

Reads one whole deposition transcript and writes the firm's deposition summary for the file: a header, topical sections by case element, Notable Admissions, Inconsistencies With Prior Statements, Instructions Not to Answer, an exhibit index, a chronological Pg : Line table and Open items. It also drafts three workbook pieces, in `MTD-` copies of the firm's workbooks: the Deposition Index row, the Witness Index "Potential Admissions" entry and, when trial is set or the attorney asks, designation candidates in the Pretrial Outline columns.

It does not judge credibility, prepare a witness (`ef-client-deposition-prep`), or file designations and answer the other side's (`ef-trial-outline`).

## Before you start

Gather these. If one is missing, ask for it. Stop when the transcript is incomplete.

- **The complete transcript**: every volume, from the cover and appearances to the reporter's certificate, plus the errata/signature page if one exists (depositions folder). If any page, volume or the certificate is missing, stop and list what is missing; a summary of a partial transcript is not done.
- **The exhibits** marked at the deposition (usually annexed or in an `Ex. #` set). Exhibits referred to but not supplied become Open items.
- **Who the deponent is**: party, corporate representative (and the noticed topics), treating provider, retained expert, fact witness; which side noticed the deposition; date; in person, remote or video.
- **The live pleadings** (pleaded claims, defenses and damages elements) so sections follow the case's elements.
- **Prior statements to compare**, if any: the deponent's verified interrogatory answers, recorded or written statements, crash-report statements, prior testimony, histories given to providers (the provider's record, not the Med Chron). If none are supplied, say so; the Inconsistencies section stays empty with that note.
- **The purpose**: file summary only, or also trial designations (then the trial setting and the court's pretrial order).

Never assume a date, a name's spelling, a role or what an exhibit says. Put anything you could not confirm under Open items.

## Steps

1. **Check completeness.** Page numbers run without a gap from the first page to the certificate; every volume is present; note the signature and errata status from the certificate (TRCP 203.1, 203.2). Missing pages: stop.
2. **Read the whole transcript before writing anything.** No running summary; topics and admissions only make sense once the whole testimony is known.
3. **Fill the header**: caption, cause number, court, date of incident (DOI), deponent and role, date, place or mode, noticing party, who examined and at which pages, time used by each side (from the certificate), read-and-sign status.
4. **Build the Pg : Line table** in transcript order: one row per substantive answer or tight run of answers, cited `page:line-page:line`.
5. **Write the topical sections** from the table: Background; Liability; Causation; Damages (one sub-heading per pleaded element); Credibility facts. Every sentence carries its cite.
6. **List Notable Admissions** and **Inconsistencies With Prior Statements** (both versions cited, the prior statement by document and page).
7. **List every instruction not to answer** with the question, the stated ground, the cite, and whether the question was later answered.
8. **Index the exhibits**: number, description, page first marked or discussed, offered by, supplied or not, Bates range.
9. **Fill the workbook pieces** in the `MTD-` copies: Deposition Index row, Witness Index entry (Deposed, Potential Admissions), and designation candidates if asked.
10. **Write Open items**, run the checks below, and save as a draft for attorney review.

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **Whole transcript or nothing.** Read it all first; stop and report when pages, volumes or the certificate are missing.
- **Every statement cited page:line** in the form `45:12-46:3` (no "p.", no ranges by page only). A statement without a cite goes to Open items, never into the body.
- **Topical by default**, organised by the case's elements (Liability, Causation, Damages by element, Credibility facts). The Pg : Line table is always attached in transcript order; the firm wants it workbook-ready, with links to exhibits and transcript pages where the file allows.
- **No credibility judgements.** Report what was said, not whether it was believed: no "evasive", "lied", "admitted reluctantly". "Did not recall" is a fact and is reported as such, with its cite.
- **Skip objections and colloquy** (form, leading, non-responsive, speaking, scheduling, breaks) except instructions not to answer, which get their own cited list.
- **Quote only verbatim**, inside quotation marks, and only short passages that carry weight; paraphrase everything else.
- **Admissions are labelled, not concluded.** "Notable Admissions" lists testimony that helps prove an element or defeats a defense; whether it is usable at trial is the attorney's call (TRE 801(e)(2), 801(e)(3)).
- **Inconsistencies are compared only against prior statements supplied.** Give both versions with cites; never characterise them.
- **Our own client's transcript** gets the same neutrality. Testimony that conflicts with records or earlier answers is flagged for the attorney, with the 20-day errata window computed (TRCP 203.1(b)); the skill never drafts changes to testimony.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`, `MTD-0 - Pretrial Outline; <Plaintiff> v. <Defendant>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

Fill `templates/deposition-summary.md`. For the workbook, fill `templates/workbook-rows.md` (Deposition Index row, Witness Index entry, designation candidates in the Pretrial Outline columns). The header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-deposition-summary v0.2.0`

Name the file the firm's way (`ef-house-style`): `MTD-YY.MM.DD Deposition Summary; <Deponent> (Depo <date>)`, where the date is the summary's own, and save it in the deposition's folder beside the transcript.

## Verify before you hand it over

- Page continuity checked; every volume and the certificate present.
- Every sentence in the body has a `page:line` cite, and ten cites picked at random were re-read against the transcript and match.
- Each quotation matches the transcript word for word.
- No adjective about truthfulness, demeanour or credibility anywhere.
- Every exhibit mentioned is in the exhibit index; unsupplied ones are in Open items.
- Inconsistencies cite both the transcript and the prior statement (document and page).
- Witness Index `References` cite the transcript by page:line and exhibits by Bates, never the summary; the Deposition Index names the summary only as a labelled locator, under its current `MTD-` name.
- Every rule cited is in `references/authorities.md` as verified, or marked `[UNVERIFIED]`.
- Nothing from another matter.

## Open items for attorney review

End every summary with this list: ambiguous or non-responsive testimony that needs clarifying; exhibits mentioned but not supplied; cites not confirmed against the transcript; read-and-sign and errata status, with the errata deadline when the deponent is our client; instructions not to answer that may need a hearing (TRCP 199.6); documents, witnesses or providers named for the first time (follow-up discovery, Witness Index); inconsistencies the attorney may want for the Credibility Issues sheet or impeachment; and any rule still `[UNVERIFIED]`.
