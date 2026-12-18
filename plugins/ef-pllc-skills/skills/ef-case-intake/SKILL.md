---
name: ef-case-intake
description: "Use when a new personal-injury case comes in: intake questions, conflict check, sign-up papers, referring-attorney paperwork, limitations date, insurance tower, first tasks and case evaluation."
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# New case intake and evaluation

> Changelog: 2026-12-18 v0.2.0 - The new main workbook is drafted as `MTD-0 - <Last>, <First>` from the blank template and investigation tasks are marked there; an `MTD-` file is never cited; the description is quoted so it parses as YAML; every file it creates starts with `MTD-`, which only a person removes; the intake memo and sign-up checklist templates give their `MTD-` file names.

## What this does

Takes a new injury case from first call to an opened, organised file: the intake interview, the conflict check, the sign-up package, the referring attorney's paperwork, the limitations date, the insurance tower, the first investigation tasks, "breaking the case" into the firm's workbook, and a one-page evaluation (liability, damages, coverage, risks) for the attorney's go / no-go decision.

It does not decide whether the firm takes the case (the attorney does), give the client legal advice, or send anything. The opening letters to carriers and defendants are `ef-letter-of-representation`; building out the workbook is `ef-case-workbook`; calendaring is `ef-deadlines-dco`.

## Before you start

Gather what exists; ask for the rest. Never assume a date, a party, a policy or a limit.

- The caller's account and the completed Client Questionnaire (or its answers so far).
- The crash or incident report, photos, any video, and anything the client brought.
- The client's own insurance card or declarations page, and health insurance, Medicare or Medicaid details.
- Whether a referring attorney is involved, and the fee split they propose.
- Whether the client is a minor, has died (wrongful death or survival), is in bankruptcy, or was working at the time.
- Who else was hurt or involved: passengers, family members, other drivers (for the conflict check).

Stop and ask the attorney at once when: the limitations date (or a governmental notice deadline) is within 90 days; a governmental unit, a health care provider or a product may be a defendant; the client is in bankruptcy (the questionnaire's own rule: stop the interview and talk to the attorney); the firm may represent people adverse to each other (for example a passenger and the driver); or the contact with the client came through a third party paid or promising to refer cases.

## Steps

1. **Interview with the Client Questionnaire** (`references/intake-checklists.md` lists its sections). Record answers in the client's words; mark unknowns as unknown.
2. **Run the conflict check** before the client signs: the client, every adverse person and company, their insurers' insureds, and every other person the firm might represent from the same incident. Note any former client of the firm on the other side. Report results to the attorney; never decide a conflict yourself.
3. **Compute the limitations date and any notice deadline** (playbook section 3), and put the dates and their rules at the top of the memo.
4. **Map the insurance tower** from what is known: the client's own coverages, every possible defendant's coverage, and the questions still open. Use the Insurance and Contractual Issues headings.
5. **Write the evaluation** (`templates/intake-evaluation-memo.md`): liability, damages, coverage, risks, recommendation and open questions. The attorney decides.
6. **On the attorney's yes, assemble the sign-up package** (`templates/sign-up-package.md`): the firm's letter agreement and power of attorney, the authorizations, and the conflict waiver when needed. Check the contract against Rule 1.04(d) before it goes to the client.
7. **Referred case**: prepare the consent to associate (or consent to refer) for the client's signature before the association, and the thank-you letter with the fee arrangement to the referring attorney (`templates/referral-paperwork.md`). Ask the referring attorney for the file and their expenses to date.
8. **Open the case**: the welcome letter with the questionnaire and authorizations, the case-management entry, the main workbook as a draft `MTD-0 - <Last>, <First>` from the blank template (`ef-case-workbook`), the Medical Provider List (`ef-records-request`), and "break the case" (playbook section 7).
9. **Start the investigation**: mark the Investigation sheet's tasks that apply, with Requested and Completed dates, in the `MTD-` copy, and hand the evidence letters to `ef-letter-of-representation` the same day.
10. **Calendar** the limitations deadline and its reminders, and any notice deadline (`ef-deadlines-dco`).

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **Limitations is calendared on day one, conservatively.** Personal injury and wrongful death: two years (CPRC § 16.003). The firm's DCO calculator sets the SOL deadline at the date of the incident plus 730 days, with reminders 180 and 90 days before; when that differs from the two-year anniversary, calendar the earlier date. Never rely on tolling.
- **Governmental and health care claims are different.** A governmental unit needs notice within six months (or a shorter city-charter period); a health care liability claim needs 60 days' certified notice before suit. Flag both on the first day.
- **Conflicts before signatures.** Joint clients from one crash (driver and passengers, family members) sign the firm's Waiver, Consent and Disclosure Agreement after the attorney explains it; a passenger's possible claim against the driver is always disclosed.
- **The contract is the firm's letter agreement, in writing, signed by client and attorney.** It states each fee percentage by stage and how expenses are deducted (Rule 1.04(d)); it includes the power of attorney, the settlement-authority, lien and AI-consent terms. Use the current form from the firm's Forms; never retype it.
- **A referral fee needs the client's written consent first.** Before the association: the identity of every firm sharing the fee, whether the split is by services or joint responsibility, and each firm's share; the client's total fee does not go up (Rule 1.04(f)). The firm's consent to associate does this on a joint-responsibility basis.
- **Know the whole tower.** The money available, how to send demands, and how one layer can be played against another (General SOP).
- **Ask how the client found the firm.** The questionnaire asks who referred the client; a contract procured by barratry is voidable.
- **Nothing from other matters.** Experience may shape the questions; facts, figures and documents from another client never enter this file.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

Fill `templates/intake-evaluation-memo.md` first; then the package (`templates/sign-up-package.md`) and, for a referred case, `templates/referral-paperwork.md`. Each draft's first line is:

`DRAFT - FOR ATTORNEY REVIEW - ef-case-intake v0.2.0`

File names, the firm's way (`ef-house-style`), each starting `MTD-` while it is your draft: `MTD-YY.MM.DD Client Intake Questionnaire`, `MTD-YY.MM.DD CTA; <Referring Attorney>`, `MTD-YY.MM.DD Letter to Client; Welcome Letter`, and the workbook's draft `MTD-0 - <Last>, <First>` (staff save the approved workbook as `0 - <Last>, <First>`).

## Verify before you hand it over

- The limitations date is computed both ways (date + 730 days; two-year anniversary), the earlier is shown, and minority, death, a governmental unit and a health care provider were each checked and noted.
- Every fact in the memo cites its source (questionnaire answer, report page, document); unknowns are listed, not guessed.
- The conflict check lists every name searched and the result for each.
- The contract and any consent to associate were checked against Rule 1.04(d) and (f) item by item.
- The tower shows each policy as known (with source) or unknown (with the request that will find it).
- Every authority is verified in `references/authorities.md` or marked `[UNVERIFIED]`.
- Nothing from another matter.

## Open items for attorney review

End every intake with: the go / no-go decision; conflicts to clear or waive; deadlines to calendar (limitations, notice, PIP proof); unknown parties, policies and limits; signatures still needed (contract, POA, authorizations, waiver, consent to associate); the referring attorney's fee split and expenses; facts without a source; and citations still `[UNVERIFIED]`.
