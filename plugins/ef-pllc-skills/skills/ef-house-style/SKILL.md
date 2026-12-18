---
name: ef-house-style
description: Use when writing, naming, filing or formatting any EF PLLC document, letter, pleading, email or file, or when asked how the firm names, folders, abbreviates or formats things.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# EF PLLC house style

> Changelog: 2026-12-18 v0.2.0 - Names a Matilda or Claude draft of a firm workbook `MTD-` followed by the firm's exact file name, and the naming check accepts it and the firm's `0 - ` workbook names; every file Claude creates starts with `MTD-` plus its house-style name, and the naming check requires it.

## What this does

This skill sets how the firm's work looks and is named, wherever it is produced: its voice, file names, folders, abbreviations, letter and pleading blocks, and the draft label. Other EF skills follow it. Use it on its own to name or file a document, to clean up a draft into house style, or to answer "how does the firm do X?".

It does not decide legal substance. The workflow skills (ef-stowers-demand, ef-original-petition, and the rest) do that.

## Before you start

- Know what the document is (type), who it is from and to, and its date. Each of those is part of the file name.
- Know which matter folder it belongs in (`references/folders.md`). If it fits no folder, ask; do not invent one.
- If the document leaves the firm, it is a draft until an attorney approves it.

## Steps

1. **Label drafts.** Put `DRAFT - FOR ATTORNEY REVIEW - <skill> v<version>` at the top of anything an agent produced. An attorney removes it after approval.
2. **Name the file** with the firm's convention (`references/naming.md`); firm workbooks follow its "Workbooks" section instead. The general form is `YY.MM.DD <Type>; <Detail>`: a two-digit year first, then month, then day, separated by dots. A file you create is saved as `MTD-` followed by that name (naming.md, "Claude's drafts"); a person removes the prefix when they approve, file or send it.
3. **File it** in the matter's template folder (`references/folders.md`). File-stamped copies of pleadings are the only ones kept in the main Pleadings folder. Correspondence also goes to the main Correspondence folder.
4. **Apply the blocks.** Use the letter and pleading blocks in `templates/blocks.md`: delivery line, Re: block, salutation, signature, certificate of service.
5. **Use the firm's words.** Abbreviations from `references/glossary.md` in file names and workbooks; plain words in anything a client or a jury reads.
6. **Check the voice** against the Playbook below.

## Playbook

The firm's principles (General SOP), applied to writing:

- **Simplicity and clarity.** Short sentences, plain words, one idea per paragraph. The firm's work product must be easy to understand at a glance. A client letter is written for the client, not for lawyers.
- **How you do anything is how you do everything.** Names, dates, Bates numbers and citations are exact every time. A wrong date in a file name is an error, not a style choice.
- **Capture, dominate and move information.** Every fact sits where it belongs (the right workbook column, the right folder, the right name), so anyone can find it.
- **Limit what can hurt us.** Nothing goes into a document, a file name or an email that the firm would not want the other side to read, unless it is marked work product and kept internal.
- **Get to zero. Clean station.** Finish what you open. Do not leave half-named files, untracked requests or loose ends. When you see a mistake, fix it: "If you see it and don't correct it, you coach it."
- **Every task has six parts:** What (the task), Who (the responsible person), How (tools and method), Communication (shared language, inside and outside the firm), Style (the firm's output conventions) and Why (the rationale). Plus When (the deadline and logistics). Write instructions and checklists that way.
- **Demonstratives:** show, don't tell; simple and clear; one consistent colour scheme; and one consistent identifier for each defendant in a multi-defendant case.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** A draft of a firm workbook or document goes in a copy beside it, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`). Never cite an `MTD-` file.
- **Words to use consistently:** in each case, pick the case's own names for people, events and things (its "language of the case", see `ef-rules-and-themes`) and never vary them.

## Output

The document itself, in house style, plus its file name and folder. When asked only to name or file something, return just the name and folder. The header for a draft is `DRAFT - FOR ATTORNEY REVIEW - ef-house-style v0.2.0`.

## Verify before you hand it over

- Every file you created starts with `MTD-`, and the rest of its name follows `references/naming.md`: the date is the document's date, `YY.MM.DD`, and the type and detail are separated by `; `. A firm workbook keeps its `0 - ` name (naming.md, "Workbooks"), and a draft of one is `MTD-` plus the firm's exact file name, even when that name is nonstandard. You never removed `MTD-` from a name.
- The folder is one of the matter template folders.
- The blocks match `templates/blocks.md`. The signature block holds placeholders until an attorney signs.
- Abbreviations are the firm's own (`references/glossary.md`).
- Settlement communications carry the confidentiality header and TRE 408 reference (see ef-stowers-demand).
- Nothing from another client's matter.

## Open items for attorney review

End every draft with the list: anything not yet confirmed (dates, recipients, cause numbers), any block left as a placeholder, and any departure from house style the attorney should approve.
