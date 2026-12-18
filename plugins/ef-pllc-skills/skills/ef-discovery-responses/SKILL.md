---
name: ef-discovery-responses
description: Use when answering a defendant's interrogatories, requests for production or requests for admission for the firm's client, or supplementing them (objections, verification, Bates, NTP, privilege).
metadata:
  version: "0.2.0"
  updated: "2026-12-18"
---

# Plaintiff's Discovery Responses

> Changelog: 2026-12-18 v0.2.0 - Index rows go in the main workbook's `MTD-` copy, never the firm's file; answers cite the record, never the Med Chron, a workbook or an `MTD-` file; every file it creates starts with `MTD-`, which only a person removes; supplements are served only after the attorney approves and signs them; the supplemental, withholding and production-log templates give their `MTD-` file names, a verification is saved inside its response, and a designation is `MTD-` while it is Claude's draft.

## What this does

Drafts the client's responses and objections to a defendant's written discovery (ROG, RFP, RFA) in the firm's form: General Reservations, specific objections, answers, the interrogatory verification, a Rule 193.3 withholding statement, the Bates-labelled production staged through NTP and Attn Rev, and the supplemental response or disclosure the Disc'y SOP calls for. It does not move to compel the defendant's answers (`ef-motion-to-compel`), and it does not decide which experts to designate; it only carries a designation through the supplementation routine.

## Before you start

Gather these. If one is missing, ask for it; if the work cannot be done safely without it, stop and say what is missing.

- The requests themselves: which defendant served them, the set and ordinal, the date and method of service (e-service, email, mail). The due date depends on it.
- The cause number, court, discovery level (Rule 190) and any docket control order, Rule 11 extension or protective order.
- What has already gone out: the Discovery Index, the Production Index and Client Evidence Index (Bates ranges), earlier responses and disclosures in `Discovery/z - Plf's Rsp`.
- The client's facts for each answer: intake and questionnaire, the Med Chron and Medical Provider List, the economic damages workbook, prior injuries and claims, employment. Answers about the client come from the client or the file, never from inference; the Med Chron and workbooks help find a fact, and the answer cites the record they point to.
- Whether the client can read and verify the interrogatory answers before the due date.

Stop and tell the attorney at once if the due date has passed or will pass before review: late objections are waived (Rule 193.2(e)) and unanswered RFAs are deemed admitted without a court order (Rule 198.2(c)).

## Steps

1. **Calendar the deadline.** 30 days after service for ROG, RFP and RFA (Rules 196.2(a), 197.2(a), 198.2(a)); add 3 days only for service by mail (Rule 21a(c)); count under Rule 4. Enter the set in the Discovery Index of the main workbook's `MTD-` copy (`Party | Discovery | Date | Notes`) and flag any RFA deadline as a deemed-admission date.
2. **Triage every request** into four piles: answer from the file; ask the client; attorney call (privilege, privacy, scope, anything sensitive); object. Count interrogatories against the level's limit, discrete subparts included (Rule 190).
3. **Draft in the firm's form** (`templates/plaintiff-responses.md`): caption, title, the `To:` paragraph, the opening line, `I. General Reservations`, then each request copied word for word and followed by `Response:` (Rule 193.1).
4. **Object only where the firm has a good-faith basis** (Rule 193.2(c)), using the wording in `references/objection-bank.md`. Each objection names its basis and how far the client is refusing (Rule 193.2(a)); then "Subject to and without waiving..." and the real answer, so the part not objected to is answered (Rule 193.2(b)).
5. **Privilege is withheld, not objected to.** If anything responsive is held back, add the Rule 193.3(a) withholding statement (`templates/withholding-statement.md`). Lawyer-litigation material made after the client consulted the firm needs no statement (Rule 193.3(c)).
6. **Stage the production.** Responsive documents go to `0 - NTP`; anything that needs a judgement call (privilege, privacy, prior or unrelated treatment, social media, tax and Social Security records) goes to `0 - NTP/0 - Attorney Review`; a document held back is marked DNP. Label with the client's initials and a six-digit number, record each item in the Client Evidence Index, and cite Bates ranges in the response (`templates/production-log.md`).
7. **RFAs.** Admit, deny, or explain in detail why the client cannot. "Deny as phrased" only when part of the request is true and part is not, and then say which part. Lack of knowledge needs the reasonable-inquiry statement (Rule 198.2(b)).
8. **Verification.** The client signs the interrogatory answers under oath, by notary jurat or by a CPRC 132.001 unsworn declaration (`templates/verification.md`). Answers about persons with knowledge, trial witnesses and legal contentions need no client signature (Rule 197.2(d)).
9. **Attorney review**, then the attorney signs (Rule 191.3). Serve on all counsel of record (Rule 191.5) by email or e-service; responses are not filed (Rule 191.4(a)). Save the service email to `0 - Proof of Service`, the Word draft to `0 - Word`, and update the Discovery Index and Production Index in the `MTD-` copy.
10. **Supplement on the Disc'y SOP routine** whenever new records, witnesses or expert materials arrive (Rule 193.5): identify what is new, stage it in NTP or Attn Rev, draft the supplemental response or disclosure (or supplemental DEW), and once the attorney approves and signs it, serve by email and save proof of service (`templates/supplemental.md`).

## Playbook

The full list is in `references/playbook.md`; the objection wording is in `references/objection-bank.md`. Never miss these:

- **Calendar before anything else.** A missed RFA deadline admits the case against the client; a missed objection deadline waives every objection.
- **General Reservations are the firm's form, not its objections.** Keep the block, but an objection that matters is stated specifically under the request; a general reservation preserves nothing by itself.
- **Do not bury the answer.** The firm attacks defendants' responses for "numerous unfounded objections" under Rule 193.2(e); its own responses carry only objections it would defend at a Rule 193.4 hearing.
- **Medical history is limited to the injuries claimed.** Object to records and conditions unrelated to the condition the client relies on (TRE 509(e)(4), 510(d)(5)), and offer appropriately tailored authorizations rather than a blanket release.
- **Tax returns and Social Security records are a last resort.** Object, and point to earnings documents that prove the same thing; never produce whole returns without the attorney's decision.
- **No objection to required disclosures.** Rule 194.5 forbids objections and work-product assertions there; the General Reservations block never goes on a disclosure.
- **Bates every outgoing page.** Client initials, a space, six digits; ranges as `{{INITIALS}} 000001 - 000245`; the folders of the labelled records as served named `YY.MM.DD Plf's Initial Prod [1-245]`, then `Plf's Supp Prod [246-...]`.
- **Supplement reasonably promptly.** A supplement served less than 30 days before trial is presumed late (Rule 193.5(b)), and the evidence may be excluded (Rule 193.6).
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.
- **Nothing goes out until the attorney approves it.** You draft; a person sends, serves or files only after the attorney approves. You never sign: the attorney or the firm's authorized signer signs for the firm, and the client or custodian signs their own part.

## Output

Fill `templates/plaintiff-responses.md` (one document per set) and, as needed, `templates/verification.md`, `templates/withholding-statement.md`, `templates/production-log.md` and `templates/supplemental.md`. Every draft is headed:

`DRAFT - FOR ATTORNEY REVIEW - ef-discovery-responses v0.2.0`

Name files the firm's way: `MTD-YY.MM.DD - Plf's Rsp Def {{ORDINAL}} {{ROG|RFP|RFA}}; {{DEF_SHORT}} [{{FIRST_NO}}-{{LAST_NO}}]` and `MTD-YY.MM.DD - Plf's {{ORDINAL}} Supp Disclosures` (see ef-house-style).

## Verify before you hand it over

- Every request is copied word for word, numbered as served, and has a `Response:`; no request is skipped.
- Every objection states its basis and the extent of refusal, and every objection is one the attorney could defend at a hearing (Rule 193.4(a)).
- Every fact in an answer cites its source (document and page, Bates number, or the client interview note), and every Bates range cited exists in the Client Evidence Index.
- Privilege appears only in a withholding statement, never as a bare objection; nothing in NTP/Attn Rev goes out unreviewed.
- RFA responses each admit, deny, or explain; none says only "deny as phrased" without saying which part is denied.
- Due date, service method and the deemed-admission date are computed from the rules and shown at the top.
- Every rule and case is listed in `references/authorities.md` or marked `[UNVERIFIED]`. Nothing from another matter.

## Open items for attorney review

End every output with this list: the due date and how it was computed; requests needing the client; every objection and withholding decision for the attorney to confirm; documents in Attn Rev; unsourced facts; citations still `[UNVERIFIED]`; the verification to be signed; and the next supplementation trigger to calendar.
