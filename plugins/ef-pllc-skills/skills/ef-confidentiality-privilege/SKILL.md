---
name: ef-confidentiality-privilege
description: Use when client information may leave a matter or the firm (produce, file, share, send to an expert, vendor or lienholder), or when asked about privilege, work product, redaction or a privilege log.
metadata:
  version: "0.3.0"
  updated: "2026-12-20"
---

# Confidentiality and privilege check

> Changelog: 2026-12-20 v0.3.0 - The firm's clients agreed in writing to the use of their data with AI, so the firm's own use of client content in its approved tools and models, training included, is not a release and has no limit; sending anything to a recipient outside the firm is still a release, sends only what the recipient needs, and nothing from another matter comes in; privilege and work product are classed by what an item is and contains, not by its type, with work product first meeting the TRCP 192.5(a) litigation threshold, and an interpreter or other necessary intermediary does not end confidentiality; the ten-day snap-back yields to a shorter court-ordered time and applies only to discovery.

## What this does

This skill is a gate. Run it before any client information moves: produced in discovery, filed with a court, sent to an expert, vendor or lienholder, or copied anywhere outside its own matter. The firm's own use of client content needs no check: its people, and the tools and models it has approved for client data under its own accounts (training included), may use it without limit, because the firm's clients agreed in writing to the use of their data with AI. Anything that reaches a recipient outside the firm is a release, whatever carries it, including a tool's share link, export or upload to a service the firm has not approved. It decides, item by item, what may go, what must be redacted, what must be withheld and logged, and what never leaves the firm. It also sets the rules every agent follows when it handles client data.

It does not decide whether to produce a category in discovery at all (`ef-discovery-responses`). It does not replace the attorney's judgement on privilege; it prepares that decision.

## Before you start

- What is moving, to whom, and why (production, filing, expert, vendor, lienholder, insurer, client).
- The matter it belongs to. One matter at a time.
- Any protective order, confidentiality agreement, Rule 11 agreement or sealing order in the case.
- Whether the recipient is on the client's side (the client, the firm's experts, co-counsel) or not.

If you cannot tell which matter a document belongs to, or whether a protective order applies, stop and ask.

## Steps

1. **List each item** that would move, with its source and Bates number if it has one.
2. **Classify each item** by what it is and what it contains (`references/playbook.md`): lawyer-client communication (privileged only if confidential and made to facilitate legal services); work product (core, other, or within a TRCP 192.5(c) exception); a document covered by a protective order; a document with sensitive data; settlement communications; or ordinary evidence.
3. **Decide each item:** send as is, send redacted, withhold and log, or do not send. Use the rules below. Anything uncertain goes to the attorney as an open item, never out the door.
4. **Redact** sensitive data before any filing (TRCP 21c). Redact privileged passages where only part of a document is privileged. Record every redaction in the redaction log (the Redaction Log column of the Production Index, in the main workbook's `MTD-` copy).
5. **Log what is withheld.** Write the withholding statement for the discovery response (TRCP 193.3(a)). If a request to identify withheld material arrives, prepare the privilege log within the rule's 15 days (`templates/privilege-log.md`).
6. **Stage for production** the firm's way: items go to "Attn Review" for the attorney, and approved items to "NTP" (need to produce). Never produce from Attn Review. Bates-label everything that goes out.
7. **Record the release.** Fill `templates/release-check.md` and attach it to the draft for attorney approval.
8. **If something went out by mistake,** tell the attorney at once. If it was privileged material produced in discovery, amend the response under TRCP 193.3(d) within ten days after the firm actually discovers it, or within any shorter time a court order sets (check the protective order and any other order in the case). If it went anywhere else, 193.3(d) does not apply; the attorney decides what to do.

## Playbook

The full rules are in `references/playbook.md`. These are the ones never to miss:

- **Nothing leaves without a person.** No email, letter, production or filing goes out until an attorney has checked and approved it.
- **One matter at a time.** Never carry a name, fact, document or number from one client's matter into another, into a template, into this pack, or into a shared example. Templates use placeholders.
- **The firm's own use has no limit; outside the firm, send only what the recipient needs.** The firm's people and its approved tools and models may read and use the matter's own documents without limit. A recipient outside the firm (the other side, a court, an expert, a vendor, a lienholder, an insurer) gets only the client documents it needs, after the attorney approves. Counts and the matter's own ids in reports, never names or document text.
- **Tools and models.** Client content goes only to tools and models the firm has approved for client data, under the firm's own accounts. That is the firm's own use, not a release. Never paste client content into a public tool, a personal account or a metered service the firm has not approved. The client's consent to AI use is not by itself a privilege ruling; whether a tool's terms keep content confidential is settled when the firm approves the tool, not by this skill.
- **Lawyer-client privilege covers confidential communications made to facilitate legal services** (TRE 503(b)): with the client, among the firm, and with a lawyer for another party on a matter of common interest in the pending action. A communication stays confidential when it is also shared with someone to whom disclosure furthers the legal services or who is reasonably necessary to transmit it, such as an interpreter (TRE 503(a)(5) [UNVERIFIED]). When it was shared with anyone else, or may not have been made for legal services, send it to the attorney to decide; never class it as unprivileged yourself. Not privileged are the underlying facts or a document that existed before and was only sent to the firm (a record, a photo), which is classed on its own. A privileged communication to or from the firm, or a privileged document of the firm, needs no withholding statement or log only when it was made from the client's first consultation about the claim in this litigation and concerns this litigation (TRCP 193.3(c)). Anything uncertain goes to the attorney.
- **Work product is classed by what it contains.** First the threshold: only material prepared or mental impressions developed in anticipation of litigation or for trial, by or for the client or the client's representatives (the firm included), or a communication made in anticipation of litigation or for trial between the client and its representatives or among them, is work product (TRCP 192.5(a)). Work done for another purpose, such as ordinary post-settlement accounting, is not work product, whoever wrote it. Only then: core work product is the part of the attorney's or the attorney's representatives' work that holds their mental impressions, opinions, conclusions or legal theories; it is not discoverable (TRCP 192.5(b)(1)). Other work product yields to substantial need and undue hardship (192.5(b)(2)). Neither protects what 192.5(c) excepts. Separately, the firm's default is that the Med Chron's rationale column, the workbook's analysis and "Hot" columns, attorney notes and memos, and prep agendas never go out with a production; if one is responsive, it goes to the attorney, who decides whether each part passes the 192.5(a) threshold and which parts are core work product, other work product, within a 192.5(c) exception or not work product, and each part is produced or withheld by its class (withheld parts with a statement unless 193.3(c) applies).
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
