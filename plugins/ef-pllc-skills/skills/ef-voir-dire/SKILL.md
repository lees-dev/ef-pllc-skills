---
name: ef-voir-dire
description: "Use when preparing jury selection for a Texas personal-injury trial: the voir dire outline, panel questions, scaled questions, juror questionnaire, or challenge-for-cause lock-ins."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Voir Dire Outline

> Changelog: 2026-12-18 v0.2.0 - Voir Dire rows go in `MTD-` copies of the main workbook and Trial Outline; defense arguments cite their original source; an `MTD-` file is never cited; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; the outline template names the `MTD-` copies its parts go in.

## What this does

Prepares the firm's voir dire for one trial: the issues to cover (main workbook Voir Dire sheet), the timed outline in the Trial Outline's voir dire format (topic, question, follow-up, slide, note, case law), the cause-challenge lock-ins, and, when the court allows one, a supplemental juror questionnaire. It is written for the trial attorney to deliver and to edit.

It does not build the rest of the Trial Outline or the limine motion (`ef-trial-outline`), and it does not build the case's themes, rules and language (`ef-rules-and-themes`); it uses them.

## Before you start

Gather these. If one is missing, ask; if the court's time limit or limine rulings are unknown, draft to the firm's default and list it under Open items.

- Court, judge, number of jurors (12 in district court, 6 in county court), number of peremptory strikes per side, and the court's time limit for voir dire.
- The court's standing order in limine and any limine rulings (they decide what may be said about insurance, prior claims and other topics).
- The claim type and who the parties are: an individual or a company, and whether an insurer is a party (first-party claim) or not (third-party claim). This decides the insurance block.
- The case's theme, rules, language and damages elements (`ef-rules-and-themes`; main workbook Rules, Principles & Themes, Language of Case, Concepts, Defense Arguments).
- The treatment types in the case (chiropractic, orthopedic, injections, surgery) and any pre-existing condition, from the Med Chron.
- Def's expected defenses (Defense Arguments sheet) and the damages elements to be submitted (Jury Charge sheet).
- Juror information cards or questionnaires, once the court releases them.

Never put a fact into a question unless it has a source in the matter file and is admissible. Never preview evidence the court has excluded.

## Steps

1. **List the issues** on the main workbook's Voir Dire sheet (Issue, Fact, Theme | Questions to Ask | Who to Teach | How to Teach | Admissibility Issue Case Cite | Notes): the critical facts, concepts, defenses and damages elements the panel must be asked about, and for each a strategy (theme, visual, question, scaled question).
2. **Set the time budget.** Use the court's limit; if unknown, the firm's default is 45 minutes. Allocate minutes per block, mark each topic must-ask or optional, and keep the catch-all.
3. **Write the header block** of the outline: time, question phrasing, standard phrases, burden-of-proof phrases, follow-ups, challenge-for-cause sequence, rehabilitation answer, retiree and vague-card questions, transitional phrases, presupposition phrasing (`templates/voir-dire-outline.md`).
4. **Write the topics in the firm's sequence** (`references/playbook.md`, section 3), choosing the insurance branch that fits the case and dropping topics that do not apply. Draw questions from `references/question-bank.md` and rewrite them in the case's language.
5. **Add the scaled questions** (1 to 10, ends described) where people may not say something outright: feelings about a party type, damage caps, big numbers.
6. **Write the cause lock-ins** for each bias the case is likely to meet (burden, money damages, non-economic damages, treatment type, lawsuits).
7. **Check every question** against the limine rulings, TRCP 230, and the commitment-question rule (`references/authorities.md`).
8. **Questionnaire.** If the court allows a supplemental questionnaire, draft it from `templates/juror-questionnaire.md` for the attorney to propose to the court and OC.
9. **Verify** and hand over with Open items.

## Playbook

Full method in `references/playbook.md`; questions in `references/question-bank.md`. Never miss these:

- **Jury selection is about life experiences and perceptions.** The firm tells the panel that the court calls them bias and prejudice, everyone has them, and the only question is whether this case is the right fit for each person.
- **Ask the whole panel, then follow up.** "Who here...?" first; then "Tell me more about that", "Who else feels that way?", "Who feels differently?". Use the juror's own words when you return to them.
- **Brutal honesty first.** Ask for it early, with a neutral loyalty analogy (a team or brand you love or hate) that shows bias cuts both ways.
- **Teach the burden early and tie every damages topic back to it.** More likely than not, on each question, for fault and for each element of damages. Plf carries that burden on every element of the claim, including when Def simply denies fault, causation or damages; Def carries the same burden only on an affirmative defense it pleads and must prove (for example, Plf's own negligence or failure to mitigate). The exception: when exemplary damages are pleaded, gross negligence (or malice or fraud) and the exemplary award must be proved by clear and convincing evidence, and the jury must be unanimous on liability for and the amount of exemplary damages (CPRC 41.003). Teach both standards then, and never tell the panel that preponderance governs every question.
- **Each element of damages is asked separately**: physical pain, mental anguish, time, and big numbers each get their own question and their own standard-of-proof follow-up.
- **Lock in a bias before anyone can rehabilitate it.** Commit the juror to the bias, then to "more than more likely than not", then to "nothing anyone says will change that", then make the challenge.
- **No commitment to a verdict on the case's facts.** Ask about attitudes and kinds of evidence, not "if the evidence shows X, would you find Y?".
- **Insurance follows the case type and the limine order.** Never suggest a defendant is insured in a third-party case.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`, `MTD-0 - Trial Outline; <Plaintiff> v. <Defendant>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

Fill `templates/voir-dire-outline.md` (Voir Dire sheet rows and the Trial Outline voir dire sheet, each for the firm file's `MTD-` copy, and the cause-challenge log), and `templates/juror-questionnaire.md` when the court allows one. The header reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-voir-dire v0.2.0`

Name files the firm's way (`ef-house-style`), for example `MTD-YY.MM.DD Plf's Voir Dire Outline` and `MTD-YY.MM.DD Plf's Proposed Supplemental Juror Questionnaire`.

## Verify before you hand it over

- The outline fits the time budget, with minutes per block, and the catch-all is last.
- No question mentions a matter excluded in limine, a party's liability insurance (third-party case), or a fact without a source.
- No question asks a juror to commit to a verdict on a hypothetical set of the case's facts; no question asks about a disqualifying conviction or a pending theft or felony charge (TRCP 230); nothing tells the panel about the statutory limit on exemplary damages (CPRC 41.008(e)).
- Each damages element has its own question and its own standard-of-proof follow-up.
- Every statute, rule and case is listed as verified in `references/authorities.md` or marked `[UNVERIFIED]`. No invented citation or quotation.
- No name, fact or example from another matter. Analogies are generic.

## Open items for attorney review

End every output with this list: the court's time limit and voir dire procedures if unconfirmed; limine rulings still pending that affect questions; whether an insurer is a party and what insurance questions the court will allow; big-number and damage-cap questions the attorney must approve; any question that comes close to a commitment question; the questionnaire's approval status; every `[UNVERIFIED]` citation.
