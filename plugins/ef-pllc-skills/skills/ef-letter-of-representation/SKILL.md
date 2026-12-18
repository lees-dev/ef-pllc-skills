---
name: ef-letter-of-representation
description: "Use when a new injury case needs its opening letters: representation (LOR) to carriers, PIP/UM claim, preservation (spoliation), notice to possible defendants, or a declarations-page request."
metadata:
  version: "0.3.0"
  updated: "2026-12-18"
---

# Letters of representation, notice and preservation

> Changelog: 2026-12-18 v0.3.0 - The governmental notice is exempt from the no-injury-detail rule: it must reasonably describe the damage or injury claimed, the time and place, and the incident (CPRC 101.101(a)), and verification checks that its description is sufficient, with each injury taken from a cited record.

## What this does

Drafts the letters the firm sends in the first days of a case, so the carriers and defendants know the firm represents the client, deal only with the firm, keep the evidence, and disclose their coverage:

1. **LOR** to the liability carrier (often combined with preservation: `LOR & POE`).
2. **Notice of claim** to the client's own carrier: PIP, UM/UIM, declarations page, rejection forms, permission to settle and sue.
3. **Preservation of evidence (POE)** letters to every party, carrier, business or agency holding evidence, with the commercial-vehicle list for trucking cases.
4. **Notice letters** to possible defendants, including the six-month notice to a governmental unit.
5. **Declarations-page and policy-limits requests**, and the asset-preservation notice to an underinsured defendant.
6. **Property-damage coordination**.

It does not open the case or check conflicts (`ef-case-intake`), and it does not make a settlement demand (`ef-stowers-demand`).

## Before you start

Get these from the intake memo, the questionnaire and the crash report. Ask for anything missing.

- The signed fee contract or consent to associate (no letter goes out before the firm is retained).
- Client's name, and the date, time and place of the incident.
- For each recipient: who they are (liability carrier, client's carrier, defendant, employer, motor carrier, business with video, agency), the insured or party, the claim number if known, and the delivery address, fax or e-mail.
- Vehicles: year, make, model, VIN or plate, and where each vehicle is now (tow yard, body shop, carrier's salvage).
- Whether a commercial vehicle, a governmental unit, a premises or a product is involved.
- Whether the client wants the firm to handle property damage, or will handle it directly.

Stop and ask the attorney before sending a governmental notice when the incident is close to six months old, or a city's charter may set a shorter period; and before naming any potential defendant the evidence does not yet support.

## Steps

1. **List the recipients** from the crash report, questionnaire and intake memo: every driver, owner, employer and motor carrier; every carrier on both sides; anyone holding video or physical evidence; any governmental unit. Fill the recipient table in the open items.
2. **Draft the evidence letters first**, for the attorney's approval the same day; once approved, they are sent. Preservation goes the same day the firm is retained for anything that can be lost: vehicles before salvage, event-data recorders, business video (often overwritten in days or weeks), trucking logs (a motor carrier must keep records of duty status for only six months).
3. **LOR to each liability carrier** (`templates/lor-liability-carrier.md`), with preservation included when the carrier's insured holds the evidence.
4. **Notice of claim to the client's own carrier** (`templates/notice-own-carrier.md`) for PIP and UM/UIM, asking for the policy, declarations page, claim forms and any signed rejection.
5. **Preservation letters** to everyone else (`templates/preservation-letter.md`), using `references/preservation-lists.md` for the list that fits.
6. **Notice letters to possible defendants** (`templates/notice-to-defendant.md`), and the governmental notice within the statutory and charter period.
7. **Property damage**: tell the carrier who handles it; keep the vehicle from salvage until it is inspected and its data downloaded.
8. **Calendar the follow-ups** (`ef-deadlines-dco`): confirmation of preservation, declarations pages, PIP payment (30 days after proof), the governmental notice deadline. Name each sent letter the firm's way and record it in the Case Checklist rows.

## Playbook

The full rules are in `references/playbook.md`. Never miss these:

- **No recorded statements.** The firm does not let clients give recorded statements before suit. Every LOR says so.
- **All contact through the firm,** except property-damage questions when the client handles property damage.
- **Revoke HIPAA authorizations** the carrier may hold, in writing, and tell it not to contact the client's providers or health insurers.
- **No direct payments to providers or lienholders.** Medical bills are negotiated only through the firm; a payment to anyone else is at the payer's risk.
- **Ask for every policy**: primary, excess, umbrella, supplemental and secondary, with declarations pages. Texas has no statute found that forces a liability carrier to disclose limits before suit, so the letter asks, and the limits come in the initial disclosures once suit is filed.
- **Preserve first, inspect later.** Ask the holder to confirm in writing, to forward the letter to anyone else holding the evidence, and to set up an inspection; any destruction will be treated as intentional.
- **Client's own carrier:** PIP and UM/UIM apply unless the named insured rejected them in writing, so ask for the signed rejection; ask for written permission to settle with the at-fault carrier for its limits and to sue, or a written reason for withholding it.
- **Governmental unit: six months.** Notice must reach the unit within six months of the incident (a city charter may set less), reasonably describing the damage or injury claimed, the time and place, and the incident (CPRC 101.101(a)).
- **No admissions, and no medical detail except in the governmental notice.** The other letters announce representation and demand preservation; injuries and treatment wait for the demand. The governmental notice must describe the injury and damage claimed, so it names each injury known now, taken from a record in the file.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill the template for each recipient. The draft's first line is:

`DRAFT - FOR ATTORNEY REVIEW - ef-letter-of-representation v0.3.0`

File names, the firm's way (`ef-house-style`): `MTD-YY.MM.DD LOR; <Recipient>`, `MTD-YY.MM.DD LOR & POE; <Recipient>`, and `MTD-YY.MM.DD Ltr; <Recipient> (<subject>)` for other letters.

## Verify before you hand it over

- The fee contract or consent to associate is signed before any letter is dated.
- Every recipient, address, claim number and vehicle identifier comes from a document in the file (cite it in the open items), not from memory.
- The right list is used: the commercial-vehicle list for any truck, bus or company vehicle; video requests to every business near the scene.
- Each letter names the incident date and place, the client, and the insured or party. Every letter except the governmental notice says nothing about injuries or treatment.
- The governmental notice reasonably describes the damage or injury claimed, the time and place, and the incident (CPRC 101.101(a)). Each injury it names comes from a record in the file (cite it in the open items), any property damage is included, and nothing the records do not support is added. The attorney confirms the description is sufficient.
- The governmental notice deadline is computed from the incident date (six months, or the charter period if shorter) and stated with its rule.
- Every authority is verified in `references/authorities.md` or marked `[UNVERIFIED]`.
- Nothing from another matter.

## Open items for attorney review

End every set of letters with: the recipient table (who, why, delivery method, sent date); recipients still unknown; any governmental or charter deadline and its computation, and whether the governmental notice's injury and damage description is sufficient; whether the firm or the client handles property damage; letters that need the attorney's signature; and the follow-up dates to calendar.
