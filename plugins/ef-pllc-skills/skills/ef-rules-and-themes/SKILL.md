---
name: ef-rules-and-themes
description: Use when building a case's rules of the road (safety rules and principles), themes, anchors or case language for a demand, depositions or trial in a Texas personal-injury matter.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Rules, Principles and Themes

> Changelog: 2026-12-18 v0.2.0 - Sheets are drafted in the main workbook's `MTD-` copy, never the firm's file; the harms cite the records; an `MTD-` file is never cited; every file it creates starts with `MTD-`, which only a person removes; the rules templates give their stand-alone `MTD-` file names.

## What this does

Builds the firm's persuasion layer for one matter: the annotated rules-of-the-road list (rules, principles, harm, public), the themes, the case's language list, the anchors, the concepts to teach, the theory and law, and the answers to Def's arguments. The same list then feeds the demand's liability section, the deposition outlines and the trial outlines, so the case says the same thing in the same words from the first letter to closing.

It does not write the demand (`ef-stowers-demand`), the deposition outline (`ef-client-deposition-prep` for the client), or the trial and voir dire outlines (`ef-trial-outline`, `ef-voir-dire`); it gives them their rules, themes and words.

## Before you start

Gather these. If one is missing, ask; a rule without a source is not a rule yet.

- The liability facts, each with its source: crash or incident report, photographs and video, depositions (page:line), Def's discovery responses and admissions, expert reports (main workbook Chronology, Evidence Index, Production Index, Deposition Index).
- Who Def is (driver, employer, motor carrier, property owner, product maker) and the activity (driving, commercial driving, premises, maintenance). This decides which rule sources apply.
- Def's own rules: policies, manuals, training materials, job descriptions, safety programs, produced in discovery (Bates).
- The governing law and the charge the case will go to (main workbook Theory & Law and Jury Charge sheets; `ef-trial-outline`).
- The injuries, treatment and losses (Med Chron, Economic Damages workbook, life care plan) for the harm, concepts and anchors.
- Def's defenses (answer, discovery responses, expert reports) for the Defense Arguments sheet.

Never assume a fact, a rule's wording or a section number. Quote a source only from the copy in the matter file or the official text, and give its page or section.

## Steps

1. **Theory & Law first.** Fill the Theory & Law sheet (Legal Issues & Elements & Fact Issues | Note (CF) | Evidence | Evidence in Case | Case Law): each claim's elements, the fact issues under each, and the evidence for each.
2. **Write the undisputed facts.** A short list of fact statements Def cannot dispute, each with its source. Rules are applied to these.
3. **Find the rules.** Search the thirteen sources in the firm's order (`references/playbook.md`, section 4; starter list by case type in `references/rule-sources.md`). Copy each rule's exact words and source into the annotation.
4. **Write each rule statement with the four steps**: Rule (what Def must or must not do), Principle (why the rule exists), Harm (the worst that happens if it is broken), Public (how it protects everyone). Test each rule against the five attributes; rewrite or drop any that fails.
5. **Order the list**: important principles at the top, then the rules Def broke, strongest first, each annotated.
6. **Themes.** Draw one to three short themes from the rules and the harms; record them on the sheet with the rules.
7. **Language of Case.** Fix the words the firm will use for every person, thing, event and injury, and the words it will not use.
8. **Concepts.** List the scientific, medical and human-harm concepts the jury must understand, who teaches each and how.
9. **Anchors.** List the evidence-based numbers that can anchor the non-economic damages, with their source and the legal limits on using them.
10. **Defense Arguments and Credibility Issues.** Log each defense argument with the document that raises it and the answer; log credibility issues for both sides.
11. **Deploy.** Fill `templates/rules-deployment.md`: the demand's liability block, the rule questions for each deposition, and the trial uses (voir dire topics, opening rules slide, cross sheets, closing).
12. **Verify** and hand over with Open items.

## Playbook

Full method in `references/playbook.md`. Never miss these:

- **A rule says what Def must or must not do.** Use the firm's rule words: should (not), must (not), has to, can't (can never), is responsible for. Name the actor and use the active voice ("a driver must keep a safe distance", not "a safe distance must be kept").
- **Five attributes or it is not a rule**: it prescribes conduct; the jury understands it at once; Def cannot credibly dispute it; Def broke it; and proving the breach meaningfully improves the chance of a verdict. Plf must be able to prove whether Def did or did not follow it.
- **Every rule is annotated with its source**, and the strongest sources are Def's own words: its manuals, its training, its witnesses' admissions.
- **Principles explain, rules sting.** A principle is a basic truth about the activity and the reason for the rule; it opens cross-examination but does not prescribe conduct. Rules always go on screen; principles do not have to.
- **Harm and public give the rule its force.** Paint the backdrop in discovery and at trial so the jury knows why the rule exists and whom it protects. At trial, tie that backdrop to the standard of care in the charge, and stay inside the limine rulings.
- **Simple, repeated, reinforced.** One name for each thing, used by everyone on the team, in every document, from the demand to closing.
- **Anchors come from the evidence of this plaintiff's harm.** A number from outside the case is an attorney decision, checked against the damages-argument case in `references/authorities.md`.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

Fill `templates/rules-of-the-road.md` (the annotated rules list and the Rules, Principles & Themes sheet), `templates/case-language-and-anchors.md` (Language of Case, Anchors, Concepts, Theory & Law, Defense Arguments, Credibility Issues) and `templates/rules-deployment.md`. The header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-rules-and-themes v0.2.0`

These go in the main workbook's `MTD-` copy (`MTD-0 - <Last>, <First>`), never the firm's own; a stand-alone copy is named the firm's way (`ef-house-style`), for example `MTD-YY.MM.DD Rules of the Road; <Defendant>`.

## Verify before you hand it over

- Every rule has an annotation: the source's name, section or page, and how it gets into evidence (statute or regulation, Def's own statement or document, expert, learned treatise read to the jury).
- Every rule passes the five attributes, is in the active voice, and names the actor.
- Every fact Def is said to have violated a rule with cites a page, page:line or Bates number.
- Statute, regulation and handbook wording is checked against the official current text; anything not checked is marked `[UNVERIFIED]`, and so is every case not listed as verified in `references/authorities.md`. No invented citation, section number or quotation.
- Anchors and harm statements stay within the evidence and the limine rulings.
- Nothing from another matter; examples are placeholders.

## Open items for attorney review

End every output with this list: rules whose source is not yet in the file (what to request in discovery or ask in deposition); rules Def may credibly dispute; sources still `[UNVERIFIED]` (statute or handbook edition, section numbers); anchors that need the attorney's approval; defense arguments without an answer; themes to choose between.
