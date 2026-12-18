---
name: ef-discovery-requests
description: Use when drafting the firm's written discovery to a defendant in a Texas injury case (interrogatories, requests for production, requests for admission), or logging the responses.
metadata:
  version: "0.3.0"
  updated: "2026-12-18"
---

# Written discovery to defendants

> Changelog: 2026-12-18 v0.3.0 - A Rule 193.3(b) request to identify withheld material is drafted for the attorney and served by a person only after the attorney approves it, like the original set; the Playbook states that nothing goes out until the attorney approves it, and that Claude never signs.

## What this does

Drafts EF PLLC's first set of written discovery to each defendant: one combined document titled "Plaintiff's First Set of Interrogatories, Requests for Production, and Requests for Admission to Defendant ___", with the firm's instructions, ESI protocol, definitions, Rule 193.7 notice, and the standard requests for that defendant type (driver, employer or motor carrier, premises owner or occupier, rideshare driver). Then it logs service in the Discovery Index of the main workbook's `MTD-` copy and, when responses arrive, builds the Written Discovery Review ("Discovery Analysis: Strike and Compel") sheet.

It does not draft the plaintiff's own disclosures or responses, deposition notices, subpoenas or motions to compel. Petitions are `ef-original-petition`; names and folders follow `ef-house-style`.

## Before you start

Gather these. If one is missing, ask; if the set cannot be served safely without it, stop and say why.

- **Live petition** and the **discovery level**: the level pleaded, and whether the court has signed a Level 3 order. Without an order, Level 2 limits apply (TRCP 190.4(b)).
- **Each defendant**: exact name, role (driver, employer, motor carrier, owner, lessor, premises owner or occupier, contractor, rideshare company), counsel of record and service email.
- **Date of the first answer or general appearance** (whichever came first), and the date the defendant's initial disclosures were due and were served (TRCP 194.2(a)). Discovery cannot be served before those disclosures are due unless agreed or ordered (192.2(a)).
- **The defendant's initial disclosures**: read them first (Case Checklist: "Review Defendant's Required Disclosures") for insurance, witness statements, potential parties and responsible third parties.
- **Docket control order**, if any: end of the discovery period and any limits it sets.
- **Incident facts**: date, vehicle(s) or premises, the crash or incident report, so requests name the right vehicle, trailer, area and time window.
- **Prior sets** already served on this defendant and their counts (interrogatories are counted across all sets).

Never assume a date, a name or a level. Put anything unconfirmed under Open items.

## Steps

1. **Check timing.** Confirm initial disclosures are due (192.2(a)) and the set will be served at least 30 days before the discovery period ends (196.1, 197.1, 198.1).
2. **Pick the defendant module** in `references/request-bank.md`: driver; commercial driver; employer or motor carrier; premises; rideshare add-on. One set per defendant.
3. **Count the interrogatories.** Keep the total across all sets within the limit (Level 2: 25 including discrete subparts; Level 1: 15 each of interrogatories, requests for production and requests for admission). The firm's sets run 20 to 22 interrogatories.
4. **Fill `templates/discovery-set.md`** in the firm's order: caption, title, preamble, signature, certificate of service, Instructions (with the ESI protocol), Rule 193.7 notice, Definitions, Interrogatories, Requests for Production (lettered sections), Requests for Admission, verification page.
5. **Tailor every request** to this case: the vehicle and trailer, the date, the time windows in the bank, the defendant's role. Delete what does not fit (a non-commercial driver gets no hours-of-service or qualification-file requests).
6. **Fix the known errors** in the firm's bank (`references/playbook.md`, section 7), including the removed federal rule the old set still cites.
7. **Verify** (below) and list the Open items.
8. **After the attorney approves and signs the set**, a person serves it on all parties of record by e-service or email (TRCP 191.5, 21a); do not file (191.4); save the served set and proof of service to the Discovery folder; add the Discovery Index row; calendar the response date. Use `templates/tracking-and-review.md`.
9. **When responses arrive**, build the Written Discovery Review block for that party and response (the served request, objections and response word for word in their columns, summaries only in Notes/Analysis), flag objections to compel or strike, deemed admissions and withheld material, and send the list to the attorney. For withheld material, draft the written request to identify it (193.3(b)); a person serves it only after the attorney approves it.

## Playbook

The full rules are in `references/playbook.md`; the instruction and definition blocks in `references/instructions-definitions.md`. Never miss these:

- **One combined set per defendant.** TRCP 192.2(b) lets the forms be combined; the firm always does. Draft file name: `MTD-YY.MM.DD Plf's 1st ROG, RFP, and RFA to <Def>`.
- **Keep the firm's instruction that asks counsel to call instead of objecting** ("If you have any objections such as vague, overbroad, etc., please do not object. Instead, call me ...", in sets from 59 matters). It sets up the conference record a motion to compel needs.
- **Specify the ESI form.** TRCP 196.4 requires the request to name the form; the firm's native-format protocol does that. Keep it in every set.
- **Ten-year default period** for document requests unless a request says otherwise; narrower windows for logs and data (bank). Overbroad periods invite objections (In re CSX Corp. [UNVERIFIED]: the citation is confirmed, the point is not).
- **Interrogatories under oath.** Attach the verification page (197.2(d)); an unsworn declaration under CPRC 132.001 also works.
- **Requests for admission fix facts, not the verdict.** Venue, jurisdiction, correct name, employment, course and scope, equipment present, statements taken, insurance. The firm's "admit you were negligent" requests are served too, but a merits-preclusive deemed admission cannot stand absent flagrant bad faith or callous disregard for the rules (Marino v. King [UNVERIFIED]: the citation is confirmed, the point is not); never build the case on them.
- **No discovery of testifying experts by request.** Rule 195.1 limits that to disclosures, reports and depositions. Ask only about consulting experts whose work a testifying expert reviewed (192.3(e)).
- **Track every set.** Discovery Index row on service; response due 30 days after service (plus 3 days if served by mail); Written Discovery Review on receipt.
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill `templates/discovery-set.md` for each defendant and `templates/tracking-and-review.md` for the log and review. The first line reads:

`DRAFT - FOR ATTORNEY REVIEW - ef-discovery-requests v0.3.0`

## Verify before you hand it over

- The defendant, vehicle, trailer, premises area and dates are this case's, each traced to a source (petition, crash report page, disclosure).
- Interrogatory count (with discrete subparts, across all sets) is within the governing limit, and the count is stated in the Open items.
- Every request with a time window uses the bank's window or one the attorney chose; none is unlimited.
- No request seeks testifying-expert discovery outside Rule 195; no request cites a removed rule (49 C.F.R. § 391.27).
- Each statute, rule and case is listed as verified in `references/authorities.md` or marked `[UNVERIFIED]`. No invented citation, pin cite or quotation.
- Response date computed from the service date and method (TRCP 4, 21a).
- Written Discovery Review rows quote the served request, objections and response word for word; nothing is paraphrased outside Notes/Analysis.
- Nothing from another matter: no other client's names, vehicles, facts or request wording tied to another case.

## Open items for attorney review

End every set with this list: discovery level and limit applied, interrogatory count, defendant role assumptions, time windows chosen, requests removed or added, merits admissions kept or cut, authorizations attached (cell phone, telematics), anything still `[UNVERIFIED]`, and the dates to calendar (service, response due, end of discovery period, the 30-day cutoff for serving further requests).
