# Standard blocks

Placeholders only. The firm's letterhead, address, telephone, fax, email and bar numbers are filled in from the firm's own Forms, never typed from memory.

## Draft label (first line of every agent draft)

```
DRAFT - FOR ATTORNEY REVIEW - {{SKILL_NAME}} v{{SKILL_VERSION}}
```

## Letter

```
{{FIRM_LETTERHEAD}}

{{CONFIDENTIALITY_HEADER_IF_SETTLEMENT}}      e.g. "CONFIDENTIAL - FOR SETTLEMENT PURPOSES ONLY" (TRE 408)

{{LETTER_DATE}}

Via {{E-mail | E-Service | Facsimile | Certified Mail, Return Receipt Requested | First-Class Mail}}

{{RECIPIENT_NAME}}
{{RECIPIENT_FIRM_OR_COMPANY}}
{{RECIPIENT_ADDRESS}}

Re:   {{SUBJECT}}
      Our Client:        {{CLIENT_NAME}}
      Your Insured:      {{INSURED_NAME}}            (insurer letters)
      Claim No.:         {{CLAIM_NUMBER}}            (insurer letters)
      Date of Loss:      {{DATE_OF_INCIDENT}}
      Cause No.:         {{CAUSE_NUMBER}}; {{STYLE}}; in the {{COURT}}   (once suit is filed)

Dear Counsel—                        (to opposing counsel; otherwise "Dear {{NAME}}:")

{{BODY}}

Sincerely,

{{ATTORNEY_SIGNATURE_BLOCK}}

cc: {{COPIES}}
```

## Pleading caption

```
                              CAUSE NO. {{CAUSE_NUMBER}}

{{PLAINTIFF}},                      §      IN THE {{DISTRICT | COUNTY}} COURT OF
     Plaintiff,                     §
                                    §
vs.                                 §      {{COUNTY}} COUNTY, TEXAS
                                    §
{{DEFENDANT}},                      §
     Defendant.                     §      {{NUMBER}} JUDICIAL DISTRICT

                    {{DOCUMENT TITLE IN CAPITALS}}
```

## Signature block (pleadings and discovery)

```
Dated: {{DATE}}

                                    Respectfully submitted,

                                    {{FIRM_NAME}}
                                    {{FIRM_ADDRESS}}
                                    Telephone: {{PHONE}}
                                    Facsimile: {{FAX}}

                                    By: /s/ {{ATTORNEY_NAME}}
                                    {{ATTORNEY_NAME}}
                                    Texas Bar No. {{BAR_NUMBER}}
                                    {{ATTORNEY_EMAIL}}

                                    ATTORNEYS FOR PLAINTIFF
```

## Certificate of service

```
                              CERTIFICATE OF SERVICE

I hereby certify that on {{DATE}} a true and correct copy of the above and foregoing
instrument has been served on all counsel of record via E-Service, in accordance with the
Texas Rules of Civil Procedure.

                                    /s/ {{ATTORNEY_NAME}}
                                    {{ATTORNEY_NAME}}
```

## Certificate of conference (motions)

```
                              CERTIFICATE OF CONFERENCE

I certify that on {{DATE}} I conferred with {{OPPOSING_COUNSEL}}, counsel for {{PARTY}},
by {{METHOD}} regarding the relief requested in this motion. {{RESULT: Counsel opposes
the motion | agrees | did not respond}}.

                                    /s/ {{ATTORNEY_NAME}}
```

## Email to opposing counsel

```
Subject: {{CASE_SHORT_STYLE}} - {{TOPIC}}

Counsel,

{{ONE-PARAGRAPH PURPOSE}}

{{REQUEST AND DEADLINE}}

Thank you,
{{SIGNATURE}}
```

Save the sent email as `YY.MM.DD HHMM EF to {{RECIPIENT}} ({{PARTY}}) - {{topic}}` in the subject's folder and the main Correspondence folder.
