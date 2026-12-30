# Language standards and discovery services

Reference standards and scholarly metadata services for the seven RUNUT profiles. Skip this index during ordinary drafting; the working rules live in `SKILL.md` and the task modules.

## Language and editorial standards

- [EYD V](https://ejaan.kemendikdasmen.go.id/) for Indonesian spelling and punctuation, and [KBBI VI Online](https://kbbi.kemendikdasmen.go.id/) for headwords and meanings. Check access per entry; dictionary access does not grant bulk redistribution rights.
- [Indonesian Thematic Thesaurus](https://tesaurus.kemendikdasmen.go.id/tematis/tentang) and [Sipebi](https://kbbi.kemendikdasmen.go.id/Aplikasi/) for Indonesian lexical and editing checks. Review every suggestion in context.
- [Wikipedia bahasa Indonesia: Kalimat efektif](https://id.wikipedia.org/wiki/Kalimat_efektif) for Indonesian SPOK completeness, parallelism, conciseness, and coherence.
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) for editorial review of formulaic phrasing, inflated significance, superficial commentary, and vague attribution. Treat entries as observations, not mechanical rules.
- [Microsoft Writing Style Guide](https://github.com/MicrosoftDocs/microsoft-style-guide) (CC BY 4.0) and [Microsoft Localization Style Guides](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides) for professional tone and Indonesian software terminology.
- [Google Developer Documentation Style Guide](https://developers.google.com/style) (CC BY 4.0) for technical procedures and identifier conventions.
- [Federal Plain Language Guidelines](https://github.com/GSA/plainlanguage.gov) (public domain / CC0) for reader-first policy and general writing.
- [University of Manchester Academic Phrasebank](https://www.phrasebank.manchester.ac.uk/using-cautious-language/) for calibrating academic caution to the actual strength of evidence.
- [EQUATOR Network](https://www.equator-network.org/) and [PRISMA](https://www.prisma-statement.org/) for selecting study-specific reporting checklists.

## Metadata and discovery services

No endpoint is presumed unlimited, free for every use, or available offline. Query only what is needed, check rate limits and contact requirements before automation, and settle material claims against the publisher record and full text.

| Source | Best use | Constraint |
|---|---|---|
| [Crossref REST](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | Resolve journal or proceedings metadata, search by title | Match creators and version; check the publisher's notice |
| [DataCite REST](https://support.datacite.org/docs/api) | Identify dataset, software, or repository DOIs | Distinguish a version DOI from a collection |
| [OpenAlex](https://help.openalex.org/api/authentication/) | Discover related works, authors, and citation links | Keys, budgets, and paging limits apply |
| [Unpaywall](https://unpaywall.org/products/api) | Find a legal open version for a DOI | Supply a valid contact as required; verify version |
| [Semantic Scholar Academic Graph](https://api.semanticscholar.org/api-docs/) | Follow related references and citations | Check quota; disambiguate titles and authors |
| [DOAJ](https://doaj.org/docs/faq/) | Find indexed open journals and article metadata | Indexing alone cannot validate a claim |
| [PMC ID Converter](https://pmc.ncbi.nlm.nih.gov/tools/id-converter-api/) | Map supported PMID, PMCID, and DOI identifiers | Coverage limited to records in PMC |
| [Europe PMC](https://dev.europepmc.org/RestfulWebService) | Search life science records and available text | Confirm production endpoint before use |
| [arXiv Export](https://info.arxiv.org/help/api/user-manual.html) | Retrieve preprint metadata and version | Check for the peer-reviewed version separately |
| [Open Library Search](https://openlibrary.org/dev/docs/api/search) | Find books and editions | Verify ISBN and pagination against the edition read |

Additional verification and formatting tools: [Crossref Retraction Watch](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/), [Zotero Word integration](https://www.zotero.org/support/word_processor_integration), [Better BibTeX](https://github.com/retorquere/zotero-better-bibtex), [CSL styles](https://github.com/citation-style-language/styles), [Citation.js](https://github.com/citation-js/citation-js), [Quarto citations](https://quarto.org/docs/authoring/citations.html), and [Pandoc](https://pandoc.org/MANUAL.html). Formatting a citation never verifies its content.
