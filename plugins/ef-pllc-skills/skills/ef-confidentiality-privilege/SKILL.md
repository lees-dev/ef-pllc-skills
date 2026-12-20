---
name: ef-confidentiality-privilege
description: Use when client information may leave a matter or the firm (produce, file, share, send to an expert, vendor or lienholder), or when asked about privilege, work product, redaction or a privilege log.
metadata:
  version: "0.3.0"
  updated: "2026-12-20"
---

# Confidentiality and privilege check

> Changelog: 2026-12-20 v0.3.0 - The firm's clients agreed in writing to the use of their data with AI, so putting client content into an approved tool or model is no longer a release this skill gates, and reading a matter's own documents has no limit; sending outside the firm still sends only what the task requires, and nothing from another matter comes in.

## What this does

This skill is a gate. Run it before any client information moves: produced in discovery, filed with a court, sent to an expert, vendor or lienholder, or copied anywhere outside its own matter. Putting it into a tool or model the firm has approved needs no check: the firm's clients agreed in writing to the use of their data with AI. It decides, item by item, what may go, what must be redacted, what must be withheld and logged, and what never leaves the firm. It also sets the rules every agent follows when it handles client data.

It does not decide whether to produce a category in discovery at all (`ef-discovery-responses`). It does not replace the attorney's judgement on privilege; it prepares that decision.

## Before you start

- What is moving, to whom, and why (production, filing, expert, vendor, lienholder, insurer, client).
- The matter it belongs to. One matter at a time.
- Any protective order, confidentiality agreement, Rule 11 agreement or sealing order in the case.
- Whether the recipient is on the client's side (the client, the firm's experts, co-counsel) or not.

If you cannot tell which matter a document belongs to, or whether a protective order applies, stop and ask.

## Steps

1. **List each item** that would move, with its source and Bates number if it has one.
2. **Classify each item** (`references/playbook.md`): client communication (privileged); attorney work product (core or other); a document covered by a protective order; a document with sensitive data; settlement communications; or ordinary evidence.
3. **Decide each item:** send as is, send redacted, withhold and log, or do not send. Use the rules below. Anything uncertain goes to the attorney as an open item, never out the door.
4. **Redact** sensitive data before any filing (TRCP 21c). Redact privileged passages where only part of a document is privileged. Record every redaction in the redaction log (the Redaction Log column of the Production Index, in the main workbook's `MTD-` copy).
5. **Log what is withheld.** Write the withholding statement for the discovery response (TRCP 193.3(a)). If a request to identify withheld material arrives, prepare the privilege log within the rule's 15 days (`templates/privilege-log.md`).
6. **Stage for production** the firm's way: items go to "Attn Review" for the attorney, and approved items to "NTP" (need to produce). Never produce from Attn Review. Bates-label everything that goes out.
7. **Record the release.** Fill `templates/release-check.md` and attach it to the draft for attorney approval.
8. **If something went out by mistake,** tell the attorney at once. The ten-day clock under TRCP 193.3(d) runs from when the firm actually discovers it.

## Playbook

The full rules are in `references/playbook.md`. These are the ones never to miss:

- **Nothing leaves without a person.** No email, letter, production or filing goes out until an attorney has checked and approved it.
- **One matter at a time.** Never carry a name, fact, document or number from one client's matter into another, into a template, into this pack, or into a shared example. Templates use placeholders.
- **Send only what the task needs.** Outside the firm, send only the client documents the task requires. Reading the matter's own documents, and working on them with AI, has no limit. Counts and the matter's own ids in reports, never names or document text.
- **Tools and models.** Client content goes only to tools and models the firm has approved for client data, under the firm's own accounts. Never paste client content into a public tool, a personal account or a metered service the firm has not approved.
- **Attorney-client communications are privileged** (TRE 503). Communications with the client, among the firm, and with co-counsel on a common interest stay inside. Privileged communications made after the client first consulted the firm about this claim need not be logged (TRCP 193.3(c)).
- **Work product.** Core work product (the attorney's mental impressions, opinions, conclusions, legal theories) is never discoverable. The Med Chron's rationale column, the workbook's analysis and "Hot" columns, attorney notes and memos, and prep agendas are work product and never go out with a production.
- **Sensitive data is redacted before filing** (TRCP 21c): ID and account numbers, birth dates, home addresses, and the names of anyone who was a minor when suit was filed. Keep the unredacted copy.
- **Settlement communications** are marked confidential and made under TRE 408.
- **Waiver is easy and partial waiver spreads** (TRE 511). Disclosing a significant part of a privileged communication can waive it. Send nothing "just for context".
- **Every file you create starts with `MTD-`**, followed by the name it would otherwise have (`MTD-YY.MM.DD <Type>; <Detail>`, or `MTD-` plus the exact name of the firm file you copy). A person removes the prefix when they approve, file or send it; you never do.
- **Never write in the firm's files.** Workbook rows go in a copy beside the firm's file, named `MTD-` plus its exact file name (`MTD-0 - <Last>, <First>`); if that copy exists, add to it. Never cite an `MTD-` file.

## Output

1. `templates/release-check.md`, filled: one row per item with its decision and reason.
2. Where needed, the withholding statement and `templates/privilege-log.md`.
3. A redaction log entry for each redaction.

Header: `DRAFT - FOR ATTORNEY REVIEW - ef-confidentiality-privilege v0.3.0`.

## Verify before you hand it over

- Every item has a decision and a reason. No "probably fine".
- Every redaction is listed in the redaction log, and the unredacted copy is kept.
- The withholding statement names the request, states that material was withheld, and names the privilege.
- Nothing in the release, the log or the cover email reveals the privileged content itself.
- The citations match `references/authorities.md`; anything else is `[UNVERIFIED]`.

## Open items for attorney review

End with: items the skill could not classify, any protective-order question, every withheld item, every partial redaction, and anything already sent that should not have been.
