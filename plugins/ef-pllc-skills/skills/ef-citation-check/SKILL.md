---
name: ef-citation-check
description: Use when a draft cites statutes, rules or cases and must be checked before an attorney relies on it, e.g. "cite-check this motion" or "verify the authorities in the demand".
metadata:
  version: "0.1.0"
  updated: "2026-12-04"
---

# Citation check

> Changelog: 2026-12-04 v0.1.0 - First version, built from the citation habits in the firm's own drafts (case law in 378 of 4,729 demand, pleading, discovery and trial drafts across 160 matters; rules in 2,009; statutes in 760; subsequent history in 644) and the pack's rule that every citation stays UNVERIFIED until checked.

## What this does

This skill checks every legal authority in a draft. For each one it confirms that the authority exists, that the citation is right (volume, reporter, page, court, year, and the petition or writ history), that it says what the draft says it says, and that it is still good law. It then returns the draft with each citation marked verified or `[UNVERIFIED]`, plus a citation table.

It does not check fact citations to the record (document, page, Bates number). Each drafting skill does that. It also does not write the legal argument.

## Before you start

- The draft (the whole document, not an excerpt).
- The court and the case's posture, if the draft is a filing. A trial court in Harris County and a court of appeals expect the same citation form, but the controlling authority differs by appellate district.
- Copies of any authority the attorney already pulled. Check them; do not trust them.

If a citation is incomplete (no reporter, no year), do not complete it from memory. Find it, or mark it `[UNVERIFIED - incomplete]`.

## Steps

1. **Extract every authority**: statutes and codes, rules (TRCP, TRE, TRAP, local rules), regulations, cases, secondary sources. Also every quotation from an authority and every pin cite. Number them in order of appearance.
2. **Find each one in a primary or reliable public source** (`references/sources.md`). Statutes from the Texas Legislature's statutes site; rules from the Texas Judicial Branch's current PDFs; cases from the court's own site, CourtListener, the Caselaw Access Project or Google Scholar. Record the URL and the date you checked.
3. **Check the citation form** against the Texas forms in `references/texas-citation-forms.md`: the reporter and page, the court and year, the petition or writ history for court of appeals cases, and subsequent history.
4. **Check the proposition.** Read the cited passage. Does it hold what the sentence says? Is a quotation word for word, with alterations bracketed and omissions shown? Is the pin cite the page where it appears?
5. **Check that it is still good law.** For a statute: the current text and any amendment since the case or the form was written (note effective dates). For a rule: the current version on the Judicial Branch's site. For a case: later history (petition granted, reversed, disapproved). If you have no citator, say so and mark the item `[UNVERIFIED - treatment not checked]`.
6. **Mark the draft** in a copy beside it, named `MTD-` plus its exact file name (if the draft's name already starts with `MTD-`, mark it there). Leave verified citations as they are. Add `[UNVERIFIED]` (with the reason) after each one you could not confirm. Never "fix" a citation by guessing.
7. **Fill `templates/citation-table.md`** and attach it to the draft.

## Playbook

The full rules are in `references/playbook.md`. These are the ones never to miss:

- **Never invent.** No citation, pin cite, quotation, parenthetical or subsequent history from memory. If it cannot be found, it is `[UNVERIFIED]` and goes under Open items.
- **Statutes change.** Texas amends key personal-injury statutes often (CPRC §18.001 in 2019, TRCP 47 and the expedited-action rules in 2021, among others). Check the version in effect for the case: the filing date, or the date the statute's transition clause names.
- **Forms carry old law.** Language in the firm's forms and older demands may cite superseded rules (for example, requests for disclosure before required disclosures replaced them in 2021). Check every citation in text that came from a form.
- **Court of appeals cases need their history.** "(Tex. App.—Houston [14th Dist.] 20YY, pet. denied)". "Pet. filed" goes stale: check whether the petition was decided since.
- **Controlling authority first.** Prefer Texas Supreme Court cases, then the court of appeals for the district where the case would be appealed (Houston's 1st and 14th for Harris County), then others.
- **Quote exactly.** Copy quotations from the source, not from another brief or a form.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Mark a firm document in a copy beside it, named `MTD-` plus its exact file name; if that copy exists, ask before replacing it. Never cite an `MTD-` file.

## Output

1. The draft with citations marked (verified ones unchanged; the rest with `[UNVERIFIED - <reason>]`).
2. `templates/citation-table.md`, filled, saved as `MTD-YY.MM.DD Memo; Citation Check - <Document>` (`ef-house-style`).

Header: `DRAFT - FOR ATTORNEY REVIEW - ef-citation-check v0.1.0`.

## Verify before you hand it over

- Every authority in the draft appears in the table, in order.
- Every "Verified" row has a URL and the date checked.
- Every quotation was compared word for word with the source.
- No citation was changed without a source for the change.

## Open items for attorney review

End with: each `[UNVERIFIED]` authority and why; any proposition the source does not support; any authority with negative or pending history; any statute or rule amended since the form or draft was written; and any controlling authority the draft is missing that you noticed.
