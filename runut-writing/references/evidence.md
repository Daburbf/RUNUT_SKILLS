# Research and citation workflow

Choose the smallest check that answers the request. For an audit, leave the original intact and provide corrections separately. For a language-only edit, preserve references, flag visible issues and distinguish this from a fact check.

## Conditions for including a reference

Keep candidate records separate from accepted references. Start from the user's actual references and research question. Where searches are authorized and useful, search for the title or identifier, then the relevant technical terms, quantity, unit and population. Inspect the source itself. Never choose a paper just because it contains the desired number. Check [the numerical protocol](numbers.md) whenever a statement includes quantities, formulas or computed results.

For **every** item, including references the user supplied, do the following before releasing a verified bibliography.

1. Open the publisher, issuing body, library record or original file. Verify title, full creator list and order, year, venue, publication type, edition, pages or article number, and the actual DOI, ISBN or stable identifier where applicable. Compare metadata with the original title page and another authoritative record when available. Resolve a DOI to its actual destination. An unrelated work behind a working link fails. Cross-check preprints, translations, correction notices and duplicate records. Preserve missing fields honestly under the chosen style.
2. Point each supported statement to the exact passage, figure, row, data cell or equation in that version. Open the full relevant content for quotations, quantities, methods and formulas. A paywall, abstract, search result or metadata record cannot establish these details. Use an official open copy or user-provided original when available. A general claim present explicitly in an abstract may be described as abstract-only in working notes. Reserve final verified references for material actually examined in context.
3. If support is partial, narrow the claim and check the revised wording again. If only a secondary work can be read, cite it transparently for its own account, following the required style. Never imply the original was inspected. Check updated editions and retractions again before submission. Use a retraction notice as the source for discussing a retraction.
4. Generate references from the checked fields. Verify the rendered entry against the source after applying CSL or a local style. For each unresolved record report its original wording, exact problem, checks attempted and missing evidence separately. Do not silently remove user material from the original. When no references qualify, return the supported work with an explicit gap. If a user requests ten papers and six qualify, report six and the shortfall.

Search tools, generative summaries, citation counts, bibliography managers and skill catalogs are leads. None can issue an automatic verdict. Do not reuse bibliographic examples from a template or this skill as factual sources.

## Build the working record

1. Record the actual query, database, filters and date when doing research. Search relevant Indonesian and English terms. Start with primary sources, original studies, official data or standards. Use reviews for synthesis. Follow Wikipedia, search snippets and AI summaries to the originals.
2. Create a row for each material claim and source pair. Copy the supplied [ledger header](../assets/evidence.csv) when useful. Keep source keys stable through editing. Record origin, version, access, check date and precise locator. For user data give file, sheet, cells, denominator and computation. For a quotation preserve exact wording, speaker, edition and page or paragraph. Label translations.
3. Locate the work. Compare title, creators, year, venue, edition and persistent identifier with a publisher, repository or registry. Consult [service choices](catalog.md) only when necessary. Check online-first and issue dates. For books verify ISBN and edition. For a thesis verify institution and repository. For web pages verify issuing body, update date and URL. Do not supply a missing identifier from memory.
4. Check version, corrections, retractions and publisher notices. Use Crossmark or Crossref Retraction Watch where applicable. A failed lookup means unresolved. A correction requires reassessment. Do not use retracted research as affirmative evidence. If discussing the retraction, label it and cite the notice.
5. Inspect the original passage, table or figure. Compare population, location, period, comparator, units, uncertainty, magnitude and direction. Limit an abstract-only check to its actual text. When an original is inaccessible, label secondary sourcing according to the style and list the material actually read.
6. Assign independent statuses. For identity use matched, mismatch or unresolved. For publication use checked with no notice found, corrected, retracted or unchecked. For access use full text, abstract, metadata or unavailable. For claim support use supported, partial, contradicted or unassessable. Keep the scope of each check explicit.

| Observation | Editorial action |
|---|---|
| Passage supports all material details | Put citation beside the relevant clause |
| Partial support | Narrow the claim or find further evidence |
| Conflict | Explain material differences, present credible counterevidence, or remove unsupported interpretation |
| Metadata only | Confirm identity at most. Request the relevant passage if needed |
| Number lacks a source | Trace to original data or mark the missing input in the draft |

A before–after observation alone cannot establish cause. An article can be authentic and contradict the cited sentence. Treat any mismatch as an issue to resolve. Never silently change an author's claim, replace a citation or label an unlocated work fictional.

## Reconcile and format

Follow the campus or journal instructions. Preserve an established style. If a new academic draft has no specified style, use APA 7 provisionally and say so. Use a matching CSL style or the target's guide. Verify local variations in the rendered output.

- Author–date styles require disambiguation, consistent group names and year suffixes. Preserve single-name Indonesian authors. Check genuine undated works against the chosen style.
- In numbered styles verify order, reuse of a number, grouped references and ranges after moving text. In note styles check shortened notes and repeat references.
- Review captions, appendices, footnotes, tables and supplements. Separate reading lists, personal communications and other explicit exceptions. Check both missing bibliography entries and uncited works. Recheck identifiers, links, italics, hanging indents and alphabetical or numerical order.
- If the user requests an audit, show location, source, evidence, status and proposed fix. State how many references had identity checks and how many claims had passage checks with denominators. Do not mix these counts.

### Local audit of structured inputs

Run from the skill directory with Python 3.9+.

```text
py scripts/audit.py cited.txt library.json --evidence evidence.csv
```

Use python3 where appropriate. Supply one exact key per line including citations from notes and figures. Use a CSL-JSON array of records with id, scoped to the document. Preserve repeated citations. Extract real keys from the structured manuscript or map plain Word citations manually, checking author ambiguity. Do not guess keys from surnames. Review duplicate DOI matches before merging versions.

Use a copy of [evidence.csv](../assets/evidence.csv). Fill one row per claim and source, preserving repeated uses where the claim or location differs. For a DOI record use the actual DOI or resolver URL as identifier_or_url. For other records supply the stable URL, catalog ID or original file ID and verify it independently. Give the actual edition, release, issue or document revision in version. Use the true inspection date in YYYY-MM-DD format. Leave missing evidence unresolved. Never fill fields just to silence an error.

The CLI requires identity_status = matched, publication_status = checked (status inspected, no relevant notice found) or corrected-reviewed (corrected content rechecked), access = full-text or original-data and support = supported. Other states trigger review. Check unresolved claims in a separate working ledger and run again on the actual final text, its scoped references and remaining evidence rows. Omit --evidence for a preliminary key and duplicate check only.

The audit normalizes DOI labels and resolver URLs for comparison. It flags placeholder values and unusual identifier formats under doi_format_review. Inspect flagged records individually. A missing DOI is acceptable when the source has none. Even a well-formed DOI must still be resolved and compared with the source.

Exit 0 means no discrepancy detected in supplied fields, 1 means findings, 2 means invalid input. The offline check cannot read Word prose, resolve identifiers, verify authors, authenticate evidence or find omitted claims. Independently compare all actual manuscript claims and references with the evidence. Never label the sources verified from an exit code alone.
