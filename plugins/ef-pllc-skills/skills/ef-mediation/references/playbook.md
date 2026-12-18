# Playbook: mediation

The firm's positions, written as rules. Built from the firm's mediation spreadsheets (189 sheets across 170 matters, all on the Economic Damages layout; the fee line reads 33% in 150 and 40% in 19), its mediation letters, notes and negotiation trackers (86 firm drafts across 37 matters; 28 trackers with a mid-point column across 26 matters), the mediators' notices, rules and invoices it received (697 PDFs across 60 matters), the DCO calculator, the main case workbook (Anchors, Defense Arguments, Principles & Themes, Language of Case), the General SOP (principles; PowerPoint for mediations), and the release-term counts in `ef-settlement-distribution`. Counts only; no client content. The firm's Mediation SOP workbook is a blank skeleton, so these rules come from what the firm actually does.

## 1. Calendar and logistics

- The DCO calculator carries mediation as its own block: `{{CLIENT}} - [Deadline] Mediation`, with reminders `{{CLIENT}} - [Reminder; 60 Days] Mediation (See Notes)` and a 30-day reminder. Add the submission deadline and the prep meeting.
- The mediator's notice gives the date, time, place or Zoom details, the fee schedule (full or half day, per party) and the mediator's rules; save it to Correspondence. The fee is a case expense: put the invoice in the Case Expenses folder and on the case expense spreadsheet's `MTD-` copy (`ef-settlement-distribution`). Mediators usually ask for a W-9 exchange and a signed agreement to mediate; read the rules for confidentiality, cancellation and fee terms.
- Confirm who attends for the defense (adjuster or corporate representative with authority) and for each carrier in the tower.

## 2. The numbers

- **The mediation spreadsheet uses the Economic Damages workbook's layout**, saved as its own file (`MTD-` plus the firm's separate mediation spreadsheet's exact name, or `MTD-YY.MM.DD Mediation Spreadsheet; <Last>, <First>`), never in the Economic Damages copy, which `ef-economic-damages` owns and brings current first. HCP | Treatment Dates | Original Price | Patient Paid | Amount Owed | Reduction | Proposed Amount | Insurance/Lien | Lien Reduction | Proposed Amount | Medicare/Medicaid | Reduction | Proposed Amount | Notes/EOB Variance; then Paid/Incurred; Child Support; Loan; Property Damage; Wage Loss/Business Interruption; Miscellaneous; Total Economic Damages; then the settlement roll-up (Gross Settlement, Fees, Referring Attorney, Balance After Attorneys Fees, Case Expenses, Balance after Case Expenses, Child Support, Loan, Medical Bills, Client Share; Case Expenses Law Firm and from Referring Attorney).
- **The template's assumptions:** providers reduced 70% (paid at 30%); liens and Medicare/Medicaid at the full amount the payer documents as its reimbursement claim (the template's `x 1` formula copies the payment instead; replace it with the claim, `ef-economic-damages` template check 5); child support and loans modelled at a 20% reduction (paid at 80%). They are scenario defaults, not promises; label each row "assumed" or "agreed".
- **Paid/Incurred** = Patient Paid + Amount Owed + Insurance/Lien + Medicare/Medicaid. It is the most CPRC 41.0105 allows for past medical expenses, not proof that any amount is recoverable; the statement uses it, with the bills and EOBs as the evidence.
- **Scenarios.** Compute Client Share at: the current demand; the expected middle; the attorney's recommended floor; and any number the client names. Show each line so the client can follow it.
- **Check the template's roll-up**: its Medical Bills line adds the sum of the column headed Patient Paid to the proposed payments, which would take the client's own out-of-pocket payments off the client's share again. Use only the amounts the settlement will pay: protected (lien or letter of protection) and firm-guaranteed bills and documented payer claims, never Patient Paid, and an unprotected bill only when the client directs the firm to pay it. Mark the sheet's own Client Share not to be relied on, and confirm with the attorney.
- **Fee:** the contract's percentage for the stage reached; the firm's sheets use 33% or 40%. Referring-attorney share per the FSA.

## 3. Valuation: the damage model and anchors

- The firm's damage model: documents, losses, witnesses, story. Every element of damages has a document behind it, a witness who can tell it, and a place in the story.
- **Anchors** (main workbook): "opportunities to put big numbers in front of the jurors to tie our non-economic damages numbers to". Columns: Legal Issues & Elements & Fact Issues | Note | Evidence | Evidence in Case | Case Law. At mediation, use the same anchors to explain why the non-economic number is what it is. Anchors come from this case's evidence (for example a figure the defendant itself used or valued); never another client's case or another case's verdict.
- Use the case's **Language of Case** terms consistently in the statement and the presentation, as at trial.
- **Defense Arguments** sheet (Argument [general area: liability, damages, causation] | Document Reference (Bates) | Notes): every argument gets a written answer with its record cite. The mediator will carry these arguments back to us; we answer them before he does.
- The **insurance tower** (General SOP): know every layer (primary, excess, umbrella, UM/UIM) and its limits; it tells us the money available, how to send demands, and how to play one layer against another.

## 4. The confidential mediation statement

- Written for the mediator, marked confidential under CPRC 154.073, with a separate, clearly marked section the mediator may share (if any).
- Order: parties and attendees; the story in a few paragraphs (with the rules the defendant broke, from `ef-rules-and-themes`); liability evidence; injuries and treatment (found through the Med Chron, cited to the records); economic damages table (paid or incurred); future care and lost earning capacity if supported; non-economic damages with anchors; defense arguments and our answers; liens and subrogation; the insurance tower; settlement history (demands, offers, Stowers status); what we need from the mediator.
- Every fact cites its source. No speculation, no number without a source, no other case's verdict or settlement.
- Keep it short enough to be read: the mediator reads several of these a week.

## 5. Client preparation

- **Letter** ("Re: Your Lawsuit"): the case is set for mediation on {{DATE}} at {{TIME}}; attendance is mandatory; the place or Zoom link; arrive 15 minutes early (in person) or log in 5 minutes early (Zoom); bring something to occupy your time while negotiations take place; call with questions.
- **Prep meeting** (attorney): what mediation is (a neutral who helps the parties talk and cannot decide the case or force a settlement: CPRC 154.023, 154.053(a)); confidentiality; the day's shape (joint session if any, private caucuses, moves, possibly a mediator's proposal); the net-to-client sheet at each scenario; the liens and why they matter; the risks and timeline of trial; the client's written settlement authority; what happens after a settlement (release, liens, distribution, timing).
- Speak plainly; use the client's language (interpreter or translated letter if needed, approved by the attorney).

## 6. On the day

- Keep the tracker: Plaintiffs | Mid-Point | Defendants for each round, with the time; compute the mid-point after each move.
- Record the defense arguments as the mediator relays them, and our responses (they feed the Defense Arguments sheet).
- Note any bracket proposal and any **mediator's proposal**: the amount, how long it stays open, and how acceptance is communicated.
- Keep the client informed after every move; re-run the net-to-client sheet when the numbers move.
- Offers and statements in the negotiation are not admissible to prove or disprove the claim or its amount (TRE 408), and mediation communications are confidential (CPRC 154.073).

## 7. The agreement

- If the case settles, the essential terms go into a written mediated settlement agreement, signed by the parties and counsel before leaving. A written settlement agreement from mediation is enforceable like any written contract (CPRC 154.071), and an agreement about a pending suit must be written, signed and filed (or made in open court) to be enforced under TRCP 11; file it or keep it ready to file.
- Essential terms: parties; amount and payer(s); payment deadline; release (parties, claims, form attached or to be agreed); dismissal with prejudice; costs and the mediator's fee; who handles liens and subrogation and any indemnity limit; Medicare representation; confidentiality (only if agreed); court approval for a minor or incapacitated client; UM/UIM consent where needed; W-9s; signatures.
- Then hand off to `ef-settlement-distribution`.

## 8. If it does not settle

- Record the last numbers, any mediator's proposal and its deadline, and the mediator's report of impasse.
- Plan the follow-up with the attorney: an updated demand with new evidence (deposition testimony, records); whether and when to make a Stowers demand after the proposal lapses (`ef-stowers-demand`); notice to UM/UIM carriers where the tower is short; further discovery.
