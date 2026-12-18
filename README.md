# EF PLLC skills

Claude skills that teach an agent how EF PLLC works a Texas personal-injury case, from the first call to the last check. Each skill is the firm's own playbook, written as rules: its positions, sheets, columns, file names, deadlines and standard language. They were read from the firm's own work, not taken from a generic legal guide.

- **For review.** This pack is for the owner to review and adjust. It is **not installed** anywhere.
- **Draft for attorney review.** Every output is labelled `DRAFT - FOR ATTORNEY REVIEW`, cites its sources, keeps legal citations `[UNVERIFIED]` until checked, and ends with "Open items for attorney review".
- **No client content.** No client, party, provider, witness, expert or staff name; no case fact, amount, date or file name; no quotation from a client document. Templates use `{{PLACEHOLDERS}}`. The "built from" counts below are counts only.

## The skills

| Stage | Skill | What it does | Fires when someone asks to... | Built from (counts only) |
|---|---|---|---|---|
| Intake | `ef-case-intake` | Takes a case from first call to an opened file: questionnaire, conflict check, sign-up package, referring-attorney papers, limitations date, insurance tower, first tasks, go/no-go memo | open or evaluate a new case | Client Questionnaire (151 matters), letter agreement and POA (28), consents to associate (107 in 41), conflict waiver, welcome letter, Insurance sheet (159), main workbook, General and Settlement SOPs |
| Intake | `ef-letter-of-representation` | The opening letters: LOR to carriers, PIP/UM claim, preservation letters, notices to possible defendants, declarations-page requests | send the LOR, preservation or notice letters | 344 LORs across 92 matters (+167 in completed cases, 111 Forms), 153 preservation letters (35), 66 PIP/limits letters (20) |
| Records | `ef-records-request` | Orders and tracks medical, billing and radiology records: requests, HIPAA authorizations, the provider list and status chart, re-orders | order or chase records | 810 request letters and authorizations (90 matters), 964 requests and 4,410 received records by file name, the Provider List & Status chart (197 sheets in 157 matters) |
| Records | `ef-medical-chronology` | Builds the firm's Med Chron in its exact layout: the header block (MOI, diagnoses, symptomology, issues...) and the 11 grid columns (`Treatment \| Treatment Notes` is one), with the SOP's fidelity and annotation rules | start or update the Med Chron | Blank Med Chron template, Med Chron SOP, 110 filled Med Chron sheets across 72 matters |
| Damages | `ef-economic-damages` | Builds the Economic Damages spreadsheet (paid or incurred, reductions, liens, Medicare/Medicaid, wages, property) and its settlement roll-up | build the damages sheet or run the numbers | Blank template, Client Evidence and Case Checklists, 769 damages sheets across 163 matters (327 filled, 121 matters) |
| Damages | `ef-18001-affidavits` | Prepares and serves CPRC 18.001 billing and records affidavits, calendars their deadlines, answers counteraffidavits | prepare 18.001 affidavits or respond to a counteraffidavit | 95 notices (32 matters), custodian affidavits in 99 matters, 2,491 affidavit files in 65 matters, the counteraffidavit motions |
| Demand | `ef-rules-and-themes` | The firm's persuasion method: rules of the road with sources, principles, themes, case language, concepts, anchors, defense arguments | build rules, themes or anchors | Seven sheets of the main workbook and the liability sections of 461 demand documents across 65 matters |
| Demand | `ef-stowers-demand` | Drafts the firm's Stowers demand in its own section order, with a terms sheet and the five Stowers checks | draft a Stowers or limits demand | 378 firm demand drafts across 60 matters, 277 in 19 completed cases |
| Litigation | `ef-original-petition` | Drafts the Original and amended petitions in the firm's current section order, with claim modules by case type | draft or amend a petition | 260 petition drafts across 88 matters (131 from 2024-2026 set the current form), 51 amended petitions |
| Litigation | `ef-discovery-requests` | Drafts the firm's combined interrogatories, requests for production and admissions by defendant type, and logs the responses | send written discovery | 643 discovery drafts across 80 matters; set sizes measured |
| Litigation | `ef-discovery-responses` | Answers the defendant's written discovery for our client in the firm's form (reservations, objections, answers, verification, withholding statement, Bates-labelled production through NTP and Attn Review) and runs supplementation | answer the defense's discovery | 320 firm response drafts across 62 matters, 620 supplemental disclosures and responses, 290 defense response sets read for contrast, the firm's discovery folders |
| Litigation | `ef-motion-to-compel` | Reviews deficient responses on the "Strike and Compel" sheet, then the deficiency email and conference log, the motion to compel and strike objections, the proposed order and the notice | compel or strike objections | 125 firm drafts across 21 matters, 30 motions to compel required disclosures, 41 proposed orders, 183 deficiency letters across 42 matters, two Preferred Exemplars |
| Litigation | `ef-deadlines-dco` | Computes and calendars limitations, the DCO, rule deadlines and the firm's reminder schedule, in its calendar naming | calendar deadlines | The DCO calculator, Case Checklist, 1,342 DCO PDFs and 156 firm drafts across 90 matters |
| Depositions | `ef-client-deposition-prep` | Handles the defense's notice of our client's deposition, drafts the firm's client deposition letter and the prep-meeting agenda | prepare the client to testify | The firm's client deposition letter (30 matters), Depos, Med Chron and DME SOPs |
| Depositions | `ef-deposition-summary` | Summarizes a transcript with page:line cites, admissions, inconsistencies, and the workbook and designation entries | summarize a deposition | 13 summary drafts (11 matters), 113 designation drafts (11), Depos SOP, workbook and pretrial sheets |
| Subpoenas | `ef-dwq-subpoenas` | DWQs and subpoenas both ways: quash or limit the defense's, TRCP 203/205 requests, the firm's own DWQs, the Subpoena Index | handle a DWQ notice, a delivery certificate or a subpoena | DWQ SOP, 138 firm drafts (25 matters), 1,887 notices, DWQs and certificates (65) |
| Experts | `ef-expert-designation` | Drafts designations of expert witnesses and supplements under TRCP 195, and reviews the defense's | designate or review experts | 178 designation drafts (36 matters), 36 Preferred Exemplars, 63 master designations |
| Resolution | `ef-liens-and-reductions` | Finds every claim on the recovery and resolves it: reductions, hospital liens, Medicare, Medicaid, ERISA, workers' comp, child support, funding | reduce bills or resolve liens | Settlement and Liens & Subro SOPs, the Reduction Requests template, about 1,000 firm drafts across 120 matters |
| Resolution | `ef-mediation` | Prepares mediation: net-to-client scenarios, the mediation statement, client prep, the moves tracker, the mediated settlement agreement | prepare for mediation | 189 mediation spreadsheets (170 matters), 86 mediation drafts (37) |
| Resolution | `ef-settlement-distribution` | Runs the Settlement SOP from "case settled" to the last check: release, client packet, IOLTA, final accounting, referring attorney | close out a settlement | Settlement SOP, Final Accounting and Case Expenses templates, 444 settlement drafts (71 matters), releases in 81 matters |
| Trial | `ef-trial-outline` | Builds the Pretrial and Trial Outlines: limine, witness and exhibit lists, designations, order of proof, openings, charge | prepare for trial | Blank Pretrial Outline, Trial Outline structure, 113 limine, 102 charge, 243 witness-list and 117 exhibit-list documents |
| Trial | `ef-voir-dire` | Builds the voir dire outline, scaled questions, juror questionnaire and cause-challenge log | prepare jury selection | The Trial Outline's voir dire method, the workbook's Voir Dire sheet, 320 jury-selection documents (28 matters) |
| Every case | `ef-case-workbook` | Breaks a new case into the main case workbook and keeps its 24 sheets current, in the order the firm actually uses them | break the case or update the workbook | The blank workbook, and the rows filled in 180 main workbooks across 165 matters |
| Every case | `ef-house-style` | The firm's voice, file names (`YY.MM.DD Type; Detail`), folders, abbreviations, letter and pleading blocks | name, file or format anything | General SOP, 9 filled SOPs, 29 template folders, 73,318 dated file names, 584 pleadings, 359 letters |
| Every case | `ef-confidentiality-privilege` | The gate before client information leaves a matter: privilege, work product, redaction, the privilege log, and the rules for agents | produce, file or share client material | The firm's discovery staging and redaction log, TRCP 21c/192.5/193.3, TRE 408/503/511 |
| Every case | `ef-citation-check` | Checks every authority in a draft against official sources and marks it verified or `[UNVERIFIED]` | cite-check a draft | Citation habits in 4,729 firm drafts across 160 matters |

Each skill's folder holds `SKILL.md` (the steps), `references/playbook.md` (the firm's rules), `references/authorities.md` (each authority marked Verified with its official URL and the date checked, or `[UNVERIFIED]`), `templates/` (the output's shape) and `tests/activation.md` (prompts to try after installing).

## What the build found in the firm's own forms

The skills correct these, and each is written into the skill as an item for the attorney:

- The demand forms cite *Werner v. Blake* as "pet. filed". The Supreme Court of Texas reversed and rendered in 2025.
- Several reporter citations in the demand forms are wrong: the Stowers prerequisites case (*American Physicians Insurance Exchange*) is 876 S.W.2d 842, *American Centennial* 843 S.W.2d 480, and *Guin* 723 S.W.2d 656.
- Transportation Code §545.103 is cited as a general control duty; it governs safe turning.
- The petition form cites venue as CPRC §15.002(1) and leaves out the CPRC §30.014 identifiers. It also has recurring typos.
- Older limine forms bar contesting medical charges without a counteraffidavit, which conflicts with the 2021 Texas Supreme Court decision on §18.001.
- TRCP 166a (2026) now lets the nonmovant file a response within 21 days after an MSJ is filed, and bars a hearing within 35 days of filing. The calculator's 21-day reminder is too late.
- The Case Checklist counts the §18.001 deadline from when the answer is due. The statute counts from when it is filed.
- The discovery set cites 49 C.F.R. §391.27, which is now reserved.
- The blank damages and reduction templates subtract the client's own payments twice in the "Medical Bills" line, and the proposed amount ignores the Reduction cell.
- The firm's 18.001 notices say the affidavits are filed with the court. Since 2019 the affidavits are served and only a notice is filed. The counteraffidavit motion-to-strike form rests on superseded case law.
- The firm's discovery objections raise privilege as an objection; TRCP 193.3 calls for a withholding statement instead. Its scope-of-discovery paragraph uses the federal "claim or defense" wording; TRCP 192.3(a) says "relevant to the subject matter".
- The petition and discovery forms cite pre-2026 TRCP 47(c) brackets; the Supreme Court's October 2026 order raised the $250,000 bracket to $325,000.
- The client deposition letter gives the client a set answer to "Is that all?". The skill's letter has the client answer from present memory and tell the attorney about any change from an earlier answer.
- The calculator's limitations date (incident + 730 days) lands a day early across a leap day. That errs safe, and the skill shows both dates.

## Install later (not done)

Nothing here installs itself.

**Claude Code** (plugin marketplace; this repository is private, so the machine needs GitHub access to it):

```sh
claude plugin marketplace add lees-dev/ef-pllc-skills
claude plugin install ef-pllc-skills@ef-pllc-skills
```

The skills then appear as `/ef-pllc-skills:<skill>` and fire on their own when a request matches their description. To try one skill without the marketplace, copy its folder into a project's `.claude/skills/`.

**claude.ai** (Customize > Skills; code execution must be on): run `scripts/package.sh`, which writes one zip per skill to `dist/` with the skill folder at the zip's root, then upload the zips you want. Every description is under the 200-character limit, and the frontmatter uses only fields claude.ai accepts. Pilot a skill in Personal skills before sharing it to the Organization.

## Checking a change

```sh
python3 scripts/validate.py                 # every skill against CONVENTIONS.md
claude plugin validate .                    # the marketplace and plugin manifests
```

Before any push, the repository is also scanned outside the repo against the firm's database of client, party and provider names (counts only), and reviewed by a fresh-context reviewer for client content and legal accuracy.

See `CONVENTIONS.md` for how a skill is written and `CHANGELOG.md` for versions.
