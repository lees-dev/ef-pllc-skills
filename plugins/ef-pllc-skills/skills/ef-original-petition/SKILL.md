---
name: ef-original-petition
description: Use when drafting, reviewing or amending Plaintiff's Original Petition in a Texas personal-injury suit (car, truck, premises, product, workplace), including adding a defendant.
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Plaintiff's Original Petition

> Changelog: 2026-12-18 v0.2.0 - Pleadings Index and Case Checklist entries go in the main workbook's `MTD-` copy, never the firm's file; an `MTD-` file is never cited; every file it creates starts with `MTD-`, which only a person removes; the filing checklist gives its `MTD-` file name.

## What this does

Drafts Plaintiff's Original Petition (and First, Second ... Amended Petitions) the way EF PLLC files them: the firm's section order, its standard paragraphs, its claim modules for car, commercial-truck and premises cases, its damages list and prayer, then the e-filing and indexing steps from the Pleadings SOP. Every draft is for attorney review and is never filed by the skill.

It does not draft discovery (use `ef-discovery-requests`), the demand letter, or motions. House style (file names, folders, blocks) comes from `ef-house-style`.

## Before you start

Gather these from the matter file. If one is missing, ask. If a fact the petition must plead is missing, stop and list it; never fill it from memory or from another matter.

- **Incident**: date, county, city and road or premises, and the crash report (CR-3) or incident report with its page numbers. The field diagram page is used in the Facts section.
- **Limitations date**: date of incident plus two years (CPRC 16.003), from the Case Checklist ("Statute of Limitations Date / File petition by") or the DCO calculator's SOL line. If it is within 90 days, say so at the top of the draft.
- **Plaintiffs**: full names, county of residence, capacity (individual, next friend of a minor, representative of an estate, wrongful-death beneficiary). The last three digits of each plaintiff's driver's license and social security numbers (CPRC 30.014); full numbers never go in a filing (TRCP 21c).
- **Defendants**: exact legal names (Secretary of State, FMCSA registration, the crash report, the insurer's letters), entity type, assumed names, and the service route for each (individual at home or work, registered agent, Secretary of State, nonresident motorist).
- **Case type and the facts that support each count**: who drove, for whom, in what vehicle; employment or agency; the premises condition; the product.
- **Injuries** in general terms, and any death (beneficiaries under CPRC 71.004, estate representative for survival).
- **Court and venue facts**: where the events happened, each defendant's residence or principal office.
- **Attorney choices**: discovery level (the firm pleads Level 3), Rule 47 bracket, which optional sections to include, and whether to plead gross negligence against each defendant.

## Steps

1. **Confirm the clock.** Compute limitations (16.003, extended by CPRC 16.072 when the last day falls on a weekend or holiday) and put the file-by date in the draft header. Never let a draft sit past it.
2. **Fix the parties.** Exact names, capacities, entity types and service routes. Flag any name you could not confirm from a source.
3. **Choose the modules** in `references/causes-of-action.md`: driver negligence always; respondeat superior and agency when there is an employer; negligence per se only for statutes the facts support; the employer counts (hiring, training, supervision, entrustment, ratification, maintenance) in commercial-vehicle cases; premises, product, nonsubscriber, death and consortium modules as the facts require.
4. **Fill `templates/original-petition.md`** in the firm's order: caption, title, opening, Discovery Control Plan, Rule 47 Statement, Jurisdiction & Venue, Parties, Facts, Causes of Action, Actual Damages, Jury Demand, Prayer, signature, then the optional notices.
5. **Write the Facts** short and plain, from the crash report and client intake only: what happened, where, who, and "Plaintiff did nothing to cause or contribute to the crash." Insert the crash report field diagram and property-damage photos with their source cited underneath.
6. **Correct the known form errors** listed in `references/playbook.md` (venue subsection, "clams", "trail", "future relief", "further of", subject-verb agreement, pronouns).
7. **Verify** (below), then list the Open items.
8. **After attorney approval**, follow `templates/filing-checklist.md`: e-file, save the envelope to `0 - E-File & E-Service`, request citations, calendar, save only the file-stamped copy to the main Pleadings folder, add the Pleadings Index row and tick the Case Checklist in the main workbook's `MTD-` copy.
9. **Amending or adding a defendant**: use `templates/amended-petition.md` and the rules in `references/playbook.md` (amended petitions).

## Playbook

The full list is in `references/playbook.md`. Never miss these:

- **Paragraph 1 is the discovery level.** TRCP 190.1 requires it in the first numbered paragraph. The firm's current form pleads Level 3 (82 of the 131 recent drafts). Level 3 binds only once the court signs a plan (190.4); until then Level 2 limits apply.
- **Paragraph 2 is the Rule 47(c) statement.** The firm pleads 47(c)(4), relief over $1,000,000 (76 of 131 recent drafts). The lower brackets changed on Oct. 2, 2026 ($325,000 replaced $250,000, Misc. Dkt. 26-9079). Never copy a bracket from an old petition. A petition without a compliant 47(c) statement blocks the plaintiff's discovery until amended.
- **Venue cite is CPRC 15.002(a)(1)**, not "15.002(1)" as 57 recent drafts have it; add 15.005 when venue as to one defendant carries the others.
- **No request for disclosure.** Since 2021 disclosures are automatic (TRCP 194). Only one recent draft still carried one; remove it.
- **Plead every element.** Negligent entrustment needs knowledge and the driver's negligence; premises needs knowledge, unreasonable risk, failure to reduce or eliminate it, and cause; gross negligence tracks CPRC 41.001(11).
- **Plead only what the file supports.** Pick the Transportation Code sections and employer counts the facts support; do not paste the whole menu.
- **Firm damages list, in the firm's order** (Actual Damages), and the prayer for judgment jointly and severally.
- **Only file-stamped copies go in the main Pleadings folder**; defendant-proposed drafts are named with `[Def Proposed]` after the date.

Which modules (from `references/causes-of-action.md`) by case type:

| Case | Modules |
|---|---|
| Car crash, individual driver | A Negligence and Gross Negligence; B Negligence Per Se; H Entrustment if the owner is a different defendant |
| Car crash, driver working for someone | A, B, C Respondeat Superior, D Agency; E-I if the facts support them |
| Commercial truck | A (with industry standards), B, C, D, E Hiring, F Training, G Supervision, H Entrustment, I Ratification, J Maintenance and Inspection |
| Premises | K Premises (invitee or licensee); negligent activity only for contemporaneous activity |
| Product / workplace | L Products / M Nonsubscriber, built with the attorney |
| Death or spouse claims | N Wrongful death, survival, consortium |

- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

Fill `templates/original-petition.md` (or `templates/amended-petition.md`), then `templates/filing-checklist.md`. The first line reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-original-petition v0.2.0`

Name the draft the firm's way: `MTD-YY.MM.DD Plf's Original Petition` (two or more plaintiffs: `Plfs' Original Petition`; amended: `Plf's 1st Amd Petition`, `2nd Amd`, `3rd Amd`, always after `MTD-YY.MM.DD`). See `ef-house-style`.

## Verify before you hand it over

- Every fact in Parties and Facts cites its source (crash report page, intake form, Secretary of State or FMCSA record, photo Bates number) in a bracketed note for the attorney; notes are removed before filing.
- Paragraph 1 states the level; paragraph 2 states a current Rule 47(c) bracket; a Rule 47(b) sentence says the damages are within the court's jurisdictional limits.
- Every count pleads each element in `references/causes-of-action.md`; every cited Transportation Code section is one the facts support.
- Names, capacities and service routes match across caption, Parties, counts and prayer; singular and plural agree.
- Each statute, rule and case is listed as verified in `references/authorities.md` or marked `[UNVERIFIED]`. No invented citation, pin cite or quotation.
- The file-by date is computed from its source and shown in the header.
- Nothing from another matter: no names, facts, photos or paragraphs carried from another client's petition.

## Open items for attorney review

End every draft with this list: facts without a source, unconfirmed names or service routes, the discovery level and Rule 47 bracket chosen, optional sections included or left out (193.7 notice, preservation, pre-existing condition, misnomer, conditions precedent, CPRC 30.014 numbers), gross-negligence and per se allegations to confirm, any citation still `[UNVERIFIED]`, and the deadlines to calendar (limitations, answer date, initial disclosures, pleading and joinder deadlines once a docket control order issues).
