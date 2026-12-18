# 18.001 affidavits playbook

How the firm proves medical charges and records by affidavit, from its own forms, notices and motions across its matters, updated to the current statute and the Texas Supreme Court's cases. Written as rules. Law and its verification status: `authorities.md`. Deadlines: `deadlines.md`.

## What each affidavit does

| Affidavit | Proves | Law |
|---|---|---|
| Billing records affidavit (custodian of billing records) | The charges were reasonable at the time and place and the services were necessary; attaches the itemized statement; states what was paid, written off and still owed | CPRC 18.001, 18.002(b) or (b-1); TRE 803(6), 902(10) |
| Medical records affidavit (custodian of records) | The records are business records: made at or near the time by or from someone with knowledge, kept in the regular course, originals or exact duplicates | TRE 803(6), 902(10) |
| Radiology records affidavit | The same for images (films, CD, flash drive or share link), plus that the method of preparing the images was trustworthy | TRE 803(6), 902(10) |

An 18.001 affidavit is sufficient evidence of reasonableness and necessity unless controverted. It is not evidence of causation (18.001(b)). Causation still needs the medical witnesses.

## How the firm gets them signed

- **With the first records request.** Every records request goes out with the HIPAA authorization and three unsigned affidavits (medical, billing, radiology) for the custodian to sign as the records are produced (ef-records-request). A request is named `YY.MM.DD Records Request w Affidavit (M, B, R); {{PROVIDER}}`, with `MTD-` in front while it is Claude's draft.
- **Received records say whether an affidavit came with them.** The firm names received records `DOS {{FIRST}}-{{LAST}} M. {{PROVIDER}}. Aff ({{YY.MM.DD signed}}) ({{N}} pg)` and, for bills, `... B. {{PROVIDER}}. Aff ({{YY.MM.DD}}) ({{N}} pg). ${{AMOUNT}}`. Without one: `... No Aff.` Every `No Aff.` is an open task: re-send the form.
- **Signed affidavits are saved** as `YY.MM.DD Medical Records Affidavit; {{PROVIDER}}`, `YY.MM.DD Billing Records Affidavit; {{PROVIDER}}`, `YY.MM.DD Radiology Records Affidavit; {{PROVIDER}}` in `M, B, & R Records`.
- **A new or updated bill means a new billing affidavit.** Continuing treatment after the first affidavit needs a supplemental one before the 60-day supplement deadline.

## Checklist for every returned affidavit

1. Affiant: the person who provided the service, or the person in charge of the records (18.001(c)(2)); name and employer filled in.
2. Oath: taken before an officer authorized to administer oaths: notary signature, printed name, commission expiry and seal (18.001(c)(1)). An unsworn declaration under CPRC 132.001 must carry the statutory jurat; whether to rely on one for 18.001 is the attorney's call.
3. Itemized statement of the services and charges attached and referred to (18.001(c)(3)); the page count filled in and matching what is attached.
4. Patient name, dates of service covered, and provider name match the bill.
5. Billing breakdown completed (the firm's form): (a) total charged; (b) paid by private insurer; (c) paid by Medicare/Medicaid; (d) paid by the client or on the client's behalf, not counting the payments in (b) and (c); (e) written off; (f) presently outstanding that the provider is entitled to collect; (g) total paid plus outstanding. (g) must equal (b)+(c)+(d)+(f), and (a) must equal (g)+(e).
6. The reasonableness and necessity sentence is intact and not altered.
7. Any charge on the attached bill that is not recoverable (written off, adjusted) is not presented as a charge; references to non-recoverable charges are not admissible (18.002(b-2)). Redact or explain before service.
8. Radiology: the number of images or media stated, and the trustworthiness sentence present.

A failed check means a fresh form to the custodian, not a correction by the firm on the signed page.

## Service and notice

- Serve each affidavit with its records on every party (e-service through the filing manager when the party's email is on file, TRCP 21a), by the deadline in `deadlines.md`.
- File a notice of service with the clerk when serving (18.001(d-2)). The firm's notice lists, for each provider: the provider, the affiant's name and employer, each affidavit's type (Billing, Medical, Radiology), the billing amount, the date signed and the dates of service. It ends by advising the court and parties that the affidavits are offered for admission at trial under CPRC 18.001 and 18.002 and TRE 803(6) and 902(10).
- The firm's older notices are titled "Notice of Filing" and say the affidavits are "filed with the Court". Since the 2013 and 2019 amendments neither the statute nor TRE 902(10) requires filing the affidavits; filing them puts medical records and sensitive data in the public file (TRCP 21c). File only the notice unless the attorney decides otherwise.
- Record service, in the `MTD-` copies of the firm's files: Provider List `Aff. Filed`, Client Evidence Checklist `18.001 Filed Date`, Production Index `18.001Filed (Y/N)`.

## Counteraffidavits: the current framework

The firm's existing motion to strike (seen in its matters) opens with background, then "Affidavits and Counter-Affidavits", argues that 18.001 places an "exceedingly high burden" on counteraffidavits (Turner v. Peril, 2001), then expert qualification and reliability (Robinson, Gammill, Kumho, Daubert, K-Mart), then argument and objections, with certificates of conference and service. Keep that structure, but write the argument to the law as it now stands:

1. **Timeliness.** Was it served by the 18.001(e), (e-1) or (h)(2) deadline, or under an agreement or leave (18.001(i))? Was the notice of service filed (18.001(g))?
2. **Oath.** Taken before a person authorized to administer oaths (18.001(f)).
3. **Qualification.** Is the counteraffiant qualified by knowledge, skill, experience, training, education or other expertise to testify against the matters in the affidavit? In re Allstate held that a registered nurse with years of medical-billing review was qualified to controvert reasonableness; the field need not match the provider's. Attack qualification on the specific matters controverted (for example, a billing reviewer opining on medical necessity).
4. **Reasonable notice.** Does it tell the plaintiff the nature and basic issues in controversy and what testimony will be relevant, enough to prepare a response (Allstate, as restated in Chefs' Produce)? Notice does not depend on whether the opinions would be admissible.
5. **Not grounds to strike:** that the opinions are unreliable (bring a Robinson motion or cross-examine); that it includes a causation opinion (Chefs' Produce: that part is simply not admissible through the counteraffidavit).
6. **Partial counteraffidavits.** If it controverts only some charges, the uncontroverted charges remain sufficient evidence and the affidavit should be admitted for them, with the controverted items redacted item by item (the Nelapatla decision, No. 23-0953, Tex. 2026). Prepare the redacted itemized statement.
7. **Consequence of a compliant counteraffidavit.** The plaintiff needs expert testimony on reasonableness and necessity for the controverted charges (Allstate). Designate the treating providers or a billing expert by the plaintiff's designation deadline. Designate the treating providers (and, where useful, a billing expert) on the reasonableness and necessity of their charges in every plaintiff's designation as a matter of course, because counteraffidavits to (d-1) affidavits and supplemental counteraffidavits under (h)(2) can arrive after the plaintiff's designation deadline has passed (CPRC 18.001(e-1), (h)(2)). For one that arrives late, calendar an immediate amended or supplemental designation and, where needed, a motion for leave (TRCP 193.5, 193.6, 195.6).
8. **Consequence of striking it.** The defendant can still challenge reasonableness and necessity at trial through other admissible evidence and argument (Allstate). Striking a compliant counteraffidavit is reviewable by mandamus (Allstate; Chefs' Produce). Weigh that before moving to strike.

Turner v. Peril's "greater burden" language predates both the 2019 amendments and Allstate. Use it, if at all, only after the attorney reads it against Allstate.

## Discovery tied to reasonableness

The defense may discover a provider's negotiated rates and costs to test the reasonableness of the charges, especially for letter-of-protection providers (In re K & L Auto Crushers; In re North Cypress). Expect it when a counteraffidavit attacks LOP charges, and tell the provider early.
