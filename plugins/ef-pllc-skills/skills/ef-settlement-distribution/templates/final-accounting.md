DRAFT - FOR ATTORNEY REVIEW - ef-settlement-distribution v0.3.0

# Final Distribution Spreadsheet - {{CLIENT}}

The firm's Final Accounting/Distribution workbook, drafted in a copy beside the firm's file, never in it: `MTD-` plus the firm's exact file name (a new one: `MTD-0 - Final Accounting Spreadsheet; {{LAST}}, {{FIRST}}`). Sheets: Global, Client 1, Client 2 (one per client), Ref Attorney. Columns, in order:

| Entity | Type (Client, Ref Attn, Vendor, Expert, Medical, Lien Holder) | Apprvd Date | $ Amount | $ Refund | Paid Date | Payment Method (Check / Wire / CC) | Payment Details | Tracking | Notes |
|---|---|---|---|---|---|---|---|---|---|
| {{PAYEE}} | {{TYPE}} | {{DATE OF APPROVED RR / PAYOFF / INVOICE}} | {{AMOUNT}} | {{AMOUNT or blank}} | {{DATE}} | {{Check / Wire / CC}} | Check {{NUM}} / wire confirmation {{REF}} | {{TRACKING_NO}} | {{SOURCE; anything unusual}} |

Totals: $ Amount on the Global sheet = the settlement deposit. Every row has an approval, a payment and (for mailed checks) tracking before the matter closes.

---

## Final accounting folders

Make one folder for each vendor, provider, lienholder, expert, the referring attorney, the client and miscellaneous as applicable. Each folder holds only:

1. the settlement correspondence with that payee;
2. the approved reduction request (or payoff letter or invoice);
3. the proof of agent receipt letter, if the check was picked up;
4. the payment (the scanned check or payment details);
5. the tracking information for mailed payments.

---

## Check drafting

| Payee | Account | Category | Description | Memo | Enclose |
|---|---|---|---|---|---|
| Provider or lienholder | IOLTA | Trust Liabilities | `Full & Final Payment - {{CLIENT}}` | `Full & Final Payment - {{CLIENT}}` | approved RR or payoff |
| Provider within a provider group | IOLTA | Trust Liabilities | `Full & Final Payment; {{PROVIDER}} - {{CLIENT}}` | same | approved RR |
| Vendor or expert | IOLTA | Trust Liabilities | `Full & Final Payment; Invoice {{NUM}} - {{CLIENT}}` | same | the invoice |
| Client | IOLTA | Trust Liabilities | `Settlement Disbursement - {{CLIENT}}` | `Settlement Disbursement - {{CLIENT}}` | signed SDS copy |
| Referring attorney | IOLTA | Trust Liabilities | `Referral Fee - {{CLIENT}}` / `Case Expenses - {{CLIENT}}` [confirm wording with the attorney] | same | thank-you letter, SDS with expenses |

Printing: checks face down, header away from you; set to print to page; lowest check number on top so numbers print in sequence.

Signing and scanning: once the attorney approves the accounting, the firm's authorized signer signs each check (you never sign); then scan; split the scan into one file per check; save each to its payee's folder:

- `YY.MM.DD Check {{NUM}}. FA. {{PAYEE}}. {{CLIENT}} - {{AMOUNT}}`
- `YY.MM.DD Check {{NUM}}. Client Disbursement. {{CLIENT}} - {{AMOUNT}}`

Envelope: firm envelope; fold the whole check and stub with the payoff or approved reduction; the check shows in the window.

Sending: mail with tracking (save the tracking to the folder); ACH (executed ACH banking information letter, then executed ACH transfer confirmation letter); wire (save the wire details and the confirmation; use the wire/ABA routing number, not the ACH routing number).

---

## Partial Distribution Confirmation Letter

File name: `MTD-YY.MM.DD Letter; Partial Distribution Confirmation Letter ({{CLIENT}})` (glossary name)

Re: Partial Distribution; Confirmation of Wire Information | {{STYLE}}

This letter confirms a partial distribution of settlement proceeds in the above matter and the wire transfer information for it. Please sign below to confirm the following is true and correct:

| | |
|---|---|
| Partial Distribution Amount | {{AMOUNT}} |
| Bank | {{BANK}} |
| Routing/ABA | {{ROUTING}} |
| Account No. | {{ACCOUNT}} |
| Account holder | {{NAME}} |

_____________________________   Date: __________
{{CLIENT}}

(Confirm the wire instructions by phone with the client at a number already in the file before sending.)

---

## Open items for attorney review

- {{PAYEES WITHOUT AN APPROVAL OR INVOICE}}
- {{REFUNDS EXPECTED}}
- {{UNCLEARED DEPOSITS OR HELD AMOUNTS}}
