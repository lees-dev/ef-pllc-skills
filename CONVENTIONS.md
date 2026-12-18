# How the EF PLLC skills are written

Every skill in this pack follows these rules. Change a rule here first, then bring the skills in line.

## Folder

```
plugins/ef-pllc-skills/skills/<name>/
  SKILL.md                 instructions: steps, missing-information rules, verification, tone
  references/playbook.md   the firm's positions, written as rules (where the value is)
  references/*.md          authorities, glossaries, checklists the skill reads
  templates/*.md           the shape of the output, with {{PLACEHOLDERS}}
  tests/activation.md      3-4 real requests that should fire the skill, and 1-2 that should not
```

One workflow per skill. Markdown and templates first; a script only where it earns its place.

## SKILL.md

Frontmatter carries only the fields both Claude Code and claude.ai accept:

```yaml
---
name: ef-<kebab-name>          # lowercase letters, digits, hyphens; equal to the folder; at most 64 characters
description: Use when ...      # a trigger condition, at most 200 characters (the claude.ai limit)
metadata:
  version: "0.1.0"
  updated: "2026-12-04"
---
```

The body opens with one dated changelog line, then these sections in order:

1. `# <Title>` and a changelog line: `> Changelog: 2026-12-04 v0.1.0 - <what changed>.`
2. **What this does**: two or three sentences, and what it does not do.
3. **Before you start**: the inputs it needs. When one is missing, ask; when the task cannot be done safely without it, stop and say why. Never assume a fact.
4. **Steps**: numbered, in the order the firm does them.
5. **Playbook**: the rules that matter most, inline, with a pointer to `references/playbook.md` for the rest.
6. **Output**: which template to fill, and the header label.
7. **Verify before you hand it over**: the checks the skill always runs.
8. **Open items for attorney review**: every output ends with this list.

## Rules every skill keeps

- **Draft for attorney review.** Every output's header says `DRAFT - FOR ATTORNEY REVIEW - <skill name> v<version>`. Nothing is sent, filed or served without an attorney's approval.
- **Every fact cites its source.** Document name and page (or Bates number, or deposition page:line). A fact with no source goes under Open items, never into the body.
- **Citations stay UNVERIFIED until checked.** A statute, rule or case is marked `[UNVERIFIED]` unless the skill's `references/authorities.md` records the official source URL and the date it was checked, or the user's matter file holds a verified copy. Never invent a citation, a pin cite or a quotation.
- **No client content outside the matter.** A skill works inside one matter. It never carries names, facts or documents from one matter into another, into this pack, or into anything shared outside the firm.
- **Ask, don't assume.** Missing dates, amounts, policy limits, parties and deadlines are asked for or listed as open items.
- **Every file Claude creates starts with `MTD-`.** Every file a skill writes in the firm's folders, whether a workbook copy, an updated document or a new draft (petition, demand, discovery set, letter, memo), is named `MTD-` followed by the house-style name the file would otherwise have (`MTD-YY.MM.DD Plf's Original Petition`, `MTD-0 - Med Chron; {{LAST}}, {{FIRST}}`). A person removes the prefix when they approve, file or send it; Claude never removes it. Matilda reads every file in the firm's folders as evidence unless its name starts with `MTD-`, so an unprefixed draft would later be read as the firm's own work. Because `scripts/package.sh` ships each skill on its own, every skill that writes a file states this in one short Playbook line, and every template that saves a draft gives its file name with the prefix. A file someone else made or a person approved keeps the firm's name; the sentence that names it says so (received, served, sent, signed, file-stamped, or saved by staff), and `scripts/validate.py` fails any other sentence in a SKILL.md or template that introduces a file name without `MTD-` using one of the phrases it recognizes (`named`, `file name`, `File:`, `save ... as`, `the file is`, `copy is`, `draft is`, `otherwise`; regression examples in its `MUST_FAIL`). Introduce an output file name with one of those phrases.
- **Never write over the firm's file.** A skill that updates one of the firm's workbooks or documents copies it to a new file beside it, named `MTD-` followed by the firm's exact file name, and works there. If that copy already exists, ask before replacing it. The firm's own file changes only when a person moves the approved work into it.
- **An `MTD-` file is a draft, not a source.** A file whose name starts with `MTD-` is Matilda's or Claude's work. Never cite it, count it as evidence, or treat it as the firm's work; cite the original record instead.
- **The firm's words.** Use the firm's terms and abbreviations (`ef-house-style`), its file names (`YY.MM.DD Type; Detail`, with `MTD-` in front while the file is Claude's draft) and its workbook columns exactly as the templates spell them.

## What the pack is built from

The firm's own work, read on the firm's server and never copied: its Standard Operating Procedure workbooks, its blank workbook templates (the main case workbook, Med Chron, Economic Damages, Reduction Requests, Final Accounting, Case Expenses, the DCO date calculator, Pretrial and Trial Outlines), its Forms, its Preferred Exemplars, and the documents it produced across its matters. A skill records what it was built from as counts only. No name, fact, amount, date, file name or quotation from a client matter is in this repository. Templates use placeholders.

## Changing a skill

Bump `metadata.version` and `metadata.updated`, replace the changelog line with the new one (keep older lines in `CHANGELOG.md`), and re-run `scripts/validate.py`.
