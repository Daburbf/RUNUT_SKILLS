<p align="center">
  <img src="assets/runut-skills-logo.svg" alt="RUNUT SKILLS — Bilingual Writing, Citation Audit, and Numerical Verification" width="100%">
</p>

# RUNUT Writing

[![Tests](https://github.com/Daburbf/RUNUT_SKILLS/actions/workflows/tests.yml/badge.svg)](https://github.com/Daburbf/RUNUT_SKILLS/actions/workflows/tests.yml)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-black.svg)](LICENSE)
[![Docs License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey.svg)](LICENSE-CONTENT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](requirements-optional.txt)

RUNUT is a bilingual writing, editing, and verification skill built on the open `SKILL.md` format. It helps authors draft reports, revise theses, remove formulaic phrasing, and trace claims, equations, and numerical results back to their original sources. It works in English and Indonesian.

[Installation](#installation) · [Usage](#usage) · [Evidence review](#evidence-review) · [Local checks](#local-checks) · [Skill instructions](runut-writing/SKILL.md)

## What RUNUT checks

Consider a seminar with a target of 80 attendees, 90 registrations, and 70 people present. A draft reports an attendance rate of 87.5%. The arithmetic is correct for one question. The label suggests another.

| Question | Calculation | Result |
|---|---|---|
| How much of the target did the event reach? | 70 ÷ 80 | 87.5% |
| What share of registrants attended? | 70 ÷ 90 | 77.8%, if all 70 appear on the registration list |

With only the target and headcount confirmed, the report can say that **70 people attended, reaching 87.5% of the target**. The second claim requires a comparison of the registration and attendance records.

This illustrative case shows why RUNUT checks the definition of a measure alongside its formula, input data, and reported value.

## Installation

Copy the entire [`runut-writing`](runut-writing/) directory into one of the following locations. Keep the directory structure intact so the skill can find its guides and scripts.

| Scope | Destination |
|---|---|
| Current project | `.agents/skills/runut-writing/` inside the project |
| All projects for the current user | `$HOME/.agents/skills/runut-writing/` |

### Windows

Run the following in PowerShell from the repository root. It stops if an existing installation is present.

```powershell
$skills = Join-Path $HOME ".agents/skills"
$target = Join-Path $skills "runut-writing"
if (Test-Path -LiteralPath $target) { throw "Review the existing RUNUT installation before updating." }
New-Item -ItemType Directory -Path $skills -Force | Out-Null
Copy-Item -LiteralPath "./runut-writing" -Destination $target -Recurse
```

### macOS and Linux

From the repository root, run the following to install for the current user.

```sh
target="$HOME/.agents/skills/runut-writing"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "Review the existing RUNUT installation before updating."
else
  mkdir -p "$HOME/.agents/skills" && cp -R ./runut-writing "$target"
fi
```

Invoke `runut-writing` from your skills-compatible agent or editor. If the skill does not appear, confirm that `SKILL.md` sits directly inside the installed `runut-writing` directory and reload your workspace.

The writing instructions work standalone without external plugins. Source verification requires access to the underlying records. DOCX and PDF production depends on the document tools available in your environment.

## Usage

Specify the audience, language, scope, and deliverable. Attach the relevant manuscript, source documents, data, or institutional style guide. A short sample of your own writing helps preserve voice during revision.

### Review a thesis chapter

```text
Use runut-writing to review Chapter 2 against the attached papers. For each
quantitative claim, identify the original table, row, unit, and population.
Check the equations and list any unresolved citations separately.
Preserve the university's citation style.
```

### Prepare an Indonesian activity report

```text
Use runut-writing to draft a student activity report (LPJ) in Indonesian using
the approved proposal, attendance records, and cash ledger. Compare targets
with outcomes and reconcile the budget with actual spending. Flag unexplained
differences. Deliver an editable, black-and-white DOCX.
```

### Edit an abstract

```text
Use runut-writing to edit this abstract for clarity. Preserve my voice, sample
sizes, units, citations, and uncertainty. Report any discrepancies with
the results table separately.
```

## Evidence review

**Unverified sources stay out of the final bibliography.** RUNUT keeps disputed entries from the original manuscript in a separate review record. When access is incomplete, the review should state which checks remain open.

| Check | Evidence required |
|---|---|
| Publication identity | Title, author order, publication date, version, venue, identifier, and any relevant corrections or retractions |
| Claim support | The passage, table, figure, or equation that supports the precise wording |
| Bibliography | A match in both directions between citations and references, with any style-specific exceptions documented |
| Reported quantities | Original digits, precision, sign, units, scale, period, population, and denominator |
| Calculations | Source formula, variable definitions, input records, independent calculation, and rounding convention |

A working DOI helps identify a publication. Only the relevant content can establish whether it supports the claim. A result calculated from published inputs must be identified as a calculation by the author.

See the [citation workflow](runut-writing/references/evidence.md) and [numerical verification guide](runut-writing/references/numbers.md) for the full review procedure.

## Document formatting

Formal documents use black text on white pages, including headings, hyperlinks, tables, and references. If the governing instructions do not specify a typeface, RUNUT uses Times New Roman at 12 pt for body text. Custom styling applies only to the parts explicitly requested or required by the selected template.

For a long report, RUNUT can organize the front matter, build editable tables, place figures with source notes, and create a table of contents and separate lists of figures and tables. The optional [Word helper](runut-writing/scripts/word_report.py) uses `python-docx` to insert native fields. The fields need a compatible editor to calculate their values and page numbers. See [navigation and numbering](runut-writing/references/navigation.md) for the refresh procedure.

```text
Use runut-writing to prepare a thesis in Indonesian using the attached handbook
and chapter drafts. Build the contents and separate figure and table lists.
Draw the process diagram from the documented steps and plot the supplied
measurements. Verify captions, source notes, and page numbers after export.
```

## Local checks

Run the checks from the repository root with Python 3.9 or later. On Windows, use `py` in place of `python` if needed. The citation, calculation, and DOCX inspection scripts use only the Python standard library. Optional document and chart utilities use packages listed in [requirements-optional.txt](requirements-optional.txt).

| Command | Purpose |
|---|---|
| `python runut-writing/scripts/audit.py cited.txt library.json --evidence evidence.csv` | Check citation keys, duplicate DOIs, title and DOI consistency, and missing evidence records |
| `python runut-writing/scripts/check_numbers.py ledger.json` | Compare transcriptions and recalculate supported arithmetic using exact fractions |
| `python runut-writing/scripts/profile_docx.py report.docx` | Inspect explicit Word section settings, styles, tables, and fields |
| `python runut-writing/scripts/check_ink.py report.pdf` | List PDF text fonts and flag nonblack text or pages requiring inspection |

To try the scripts immediately with the bundled synthetic records in [`examples/`](examples/):

```sh
python runut-writing/scripts/audit.py examples/cited.txt examples/library.json --evidence examples/evidence.csv
python runut-writing/scripts/check_numbers.py examples/ledger.json
```

Place one citation key per line in `cited.txt`. Export the manuscript's references as a CSL-JSON array in `library.json`. Copy the [evidence ledger header](runut-writing/assets/evidence.csv) before filling in the source checks. The [numerical guide](runut-writing/references/numbers.md) includes the JSON format for calculations.

These scripts check the records you provide. They cannot authenticate a publication, determine whether the correct table row was transcribed, or establish that a formula applies to a study. Review the original sources and inspect the rendered pages before submission.

The optional [chart helper](runut-writing/scripts/plot.py) generates monochrome bar or line charts from checked CSV data. It requires Matplotlib 3.6 or later. See the [visual guide](runut-writing/references/visuals.md) for input requirements and limitations.

To run the local test suite, use `python -m unittest discover -s tests -v`. Tests that require missing optional packages are skipped.

## Guides and attribution

- [Academic writing](runut-writing/references/academic.md), [report structures](runut-writing/references/playbook.md), and [student activity reports](runut-writing/references/lpj.md)
- [Author voice and bilingual editing](runut-writing/references/voice.md)
- [Document production](runut-writing/references/production.md) and [custom cover design](runut-writing/references/design.md)
- [Figures, diagrams and tables](runut-writing/references/visuals.md) and [automatic navigation](runut-writing/references/navigation.md)
- [Source credits and upstream licenses](runut-writing/references/catalog.md), [publication design references](runut-writing/references/design-sources.md), and [MCP integrations](runut-writing/references/connectors.md)

The catalogs describe optional tools. Installing RUNUT does not connect accounts, install servers, or grant access to third-party services. Keep private manuscripts, payment records, and personal data outside public repositories.

## License

- **Code and scripts** (`runut-writing/scripts/`, `tests/`): licensed under the [MIT License](LICENSE).
- **Skill instructions and documentation** (`README.md`, `runut-writing/SKILL.md`, `runut-writing/references/`, `runut-writing/assets/`): licensed under [CC BY 4.0](LICENSE-CONTENT).

See [source credits and upstream licenses](runut-writing/references/catalog.md) for attributions of referenced guides and workflows.
