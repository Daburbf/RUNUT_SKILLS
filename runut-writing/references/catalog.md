# RUNUT source and capability catalog

A selection for the seven profiles. This index is for tool selection or provenance. Skip it during ordinary drafting. The working rules live in SKILL.md and the task modules. The package includes original instructions and local utilities. It bundles no third-party skill code, MCP servers, copyrighted standards, keys or models.

**How to read the checks.** A source link records a repository or documentation check. A directory listing records advertised capabilities. Neither establishes a successful installation, unrestricted reuse, article quality, security or availability with a particular account. Check the selected version and terms before installing or incorporating source material. The inventory is curated and can change. For the workflows behind the additional skill lists below see [academic research](academic.md) and [editing](voice.md). For [extra design references](design-sources.md) see the publication guide. For server options see [MCP](connectors.md).

## Writing and reporting skills

| Source | Use inside RUNUT | Rights or limit |
|---|---|---|
| [Anti-AI-Slop · dharmawan-id](https://github.com/dharmawan-id/anti-ai-slop) | Edit vague wording across all profiles. Optional CLI or MCP for a second pass. | Code MIT. [Written standard and skill prose](https://github.com/dharmawan-id/anti-ai-slop/blob/main/LICENSE-CONTENT) by Dharmawan under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adapted into a shorter bilingual editing process. |
| [humanize-text · rijans](https://github.com/rijans/agent-skills) | Keep the author's perspective and preserve meaning in minimal edits. | [MIT, © 2026 Jaber Al Nahian](https://raw.githubusercontent.com/rijans/agent-skills/main/LICENSE). |
| [humanizer · blader](https://github.com/blader/humanizer) | Optional check for generic transitions, unsupported importance and repetitive syntax. | MIT. Use editorial judgment. |
| [Plain Writing Skill · docwriter-org](https://github.com/docwriter-org/plain-writing-skill) | Short decisions, workplace reports, transparent revisions. | [MIT, © 2026 Shreya Shankar](https://raw.githubusercontent.com/docwriter-org/plain-writing-skill/main/LICENSE). |
| [Research Skills · drarunmitra](https://github.com/drarunmitra/research-skills) | Academic modules below. Condensed and adapted for bilingual drafting, checks and design. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain credit and describe changes when redistributing adaptations. |

Select modules from the [drarunmitra collection](https://github.com/drarunmitra/research-skills) by task. These are source references, not required dependencies.

| Skill | Applicable task |
|---|---|
| research-writer | Organize thesis, manuscript, grant or academic report |
| academic-writer | Calibrate a claim, review citations or revise academic prose |
| peer-reviewer | Examine method, reporting quality and statistical interpretation |
| zotero-cite | Track sources, stable keys and bibliography export |
| numbers-audit | Trace a reported quantity to its output file |
| reproducible-repo | Plan handoff of code, analysis outputs and paper |
| typst-report-tikz | Consider a Quarto or Typst report with controlled diagram placement |
| report-infographic-plates | Align data-driven plates across report sections |
| slides-creator-skill | Prepare a separate teaching or defense deck when requested |
| content-research-writer | Use only on the nonacademic track, such as public summaries |

## Document and design capabilities

Use whichever local or external document tools are available in the active environment for DOCX, PDF, XLSX, PPTX, layout, or visual review. Inspect rendered pages before delivery and do not assume a specific vendor toolchain.

## Language and reference standards

- [EYD V](https://ejaan.kemendikdasmen.go.id/) for spelling and punctuation. [KBBI VI Online](https://kbbi.kemendikdasmen.go.id/) for headwords and meanings. Check access per entry. Dictionary access does not grant bulk redistribution rights.
- [Microsoft Writing Style Guide](https://github.com/MicrosoftDocs/microsoft-style-guide) by Microsoft contributors, [CC BY 4.0](https://github.com/MicrosoftDocs/microsoft-style-guide/blob/main/LICENSE). Adapted audience and tone checks for professional, marketing and business writing.
- [Google developer documentation style guide](https://developers.google.com/style) by Google, [CC BY 4.0 unless indicated otherwise](https://developers.google.com/terms/site-policies). Adapted technical steps and identifier checks. Preserve the user's technical vocabulary.
- [Federal plain language project](https://github.com/GSA/plainlanguage.gov) by GSA, public domain / CC0 dedication. Use reader-first organization for policy and general information.
- [Report in Indonesian](https://id.wikipedia.org/wiki/Laporan) and [Report](https://en.wikipedia.org/wiki/Report) by Wikipedia contributors give genre background. Read [Verifiability](https://en.wikipedia.org/wiki/Wikipedia:Verifiability) and [Citing sources](https://en.wikipedia.org/wiki/Wikipedia:Citing_sources) as editorial context. [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) is a community essay offering editing prompts. Its patterns cannot establish authorship. Follow the actual rubric and inspect original sources.
- [EQUATOR](https://www.equator-network.org/) helps select a study-specific reporting checklist. [PRISMA](https://www.prisma-statement.org/) concerns systematic reviews. Apply only relevant guidance.

## Ten metadata and discovery services

No endpoint is presumed unlimited, free for every use or available offline. Query only what is needed. Check key, rate, contact, attribution and content terms before automation. Use the publisher record and the work itself to settle a material claim.

| Source | Best use | Constraint |
|---|---|---|
| [Crossref REST](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | Resolve journal or proceedings metadata, search by title | Match creators and version, check the publisher's notice |
| [DataCite REST](https://support.datacite.org/docs/api) | Identify dataset, software or repository DOIs | Distinguish a version DOI from a collection |
| [OpenAlex](https://help.openalex.org/api/authentication/) | Discover related works, authors and citation links | Keys, budgets and paging limits apply |
| [Unpaywall](https://unpaywall.org/products/api) | Find a legal open version for a DOI | Supply a valid contact as required. Verify version |
| [Semantic Scholar Academic Graph](https://api.semanticscholar.org/api-docs/) | Follow related references and citations | Check quota, disambiguate titles and authors |
| [DOAJ](https://doaj.org/docs/faq/) | Find indexed open journals and article metadata | API mentioned in official help. Endpoint behavior untested. Indexing alone cannot validate a claim |
| [PMC ID Converter](https://pmc.ncbi.nlm.nih.gov/tools/id-converter-api/) | Map supported PMID, PMCID and DOI identifiers | Coverage limited to records in PMC |
| [Europe PMC](https://dev.europepmc.org/RestfulWebService) | Search life science records and available text | Documentation located on the development site. Confirm production endpoint before use |
| [arXiv Export](https://info.arxiv.org/help/api/user-manual.html) | Retrieve preprint metadata and version | Look for the peer-reviewed version separately |
| [Open Library Search](https://openlibrary.org/dev/docs/api/search) | Find works and editions | Verify ISBN and pagination against the edition actually read |

Additional checks and formatting: [Crossref Retraction Watch](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/), [Zotero Word integration](https://www.zotero.org/support/word_processor_integration), [Better BibTeX](https://github.com/retorquere/zotero-better-bibtex), [CSL styles](https://github.com/citation-style-language/styles), [Citation.js](https://github.com/citation-js/citation-js), [Quarto citation handling](https://quarto.org/docs/authoring/citations.html) and [Pandoc](https://pandoc.org/MANUAL.html). Formatting a citation cannot verify its content.

## Research skill sources

These are capability references. The academic workflow works without installing them. The links point to upstream instructions and do not certify their execution, accuracy, availability or cost. Check the current revision and any external dependencies before using code or sharing data.

The following 16 skills in [K-Dense Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) each declare MIT in their skill metadata. Linked services, datasets and templates may have separate conditions.

| Skill | When useful | Check before relying on it |
|---|---|---|
| [scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md) | Compare candidate research directions | Test novelty against actual literature. |
| [hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) | Identify rival explanations and observable predictions | Label retrospective hypotheses. |
| [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/research-grants/SKILL.md) | Outline aims and review criteria | Replace foreign funder assumptions with the applicable call. |
| [paper-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/paper-lookup/SKILL.md) | Discover records across research services | Track coverage and failed requests. |
| [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | Organize screening and synthesis | Preserve real selection decisions. |
| [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | Reconcile metadata and prepare bibliography entries | Inspect the cited passages independently. |
| [scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) | Evaluate bias, confounding and inference | Explain how each issue affects the conclusion. |
| [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) | Profile supported data files | Check file support and protect sensitive records. |
| [statistical-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-analysis/SKILL.md) | Review method choice and uncertainty | Verify assumptions against the actual design. |
| [scientific-visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) | Prepare accessible figures from data | Compare plotted values with the source table. |
| [scientific-schematics](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-schematics/SKILL.md) | Draft conceptual illustrations | External image services may be involved. Inspect every element. |
| [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) | Draft or revise a manuscript | Require an accountable author to review evidence and claims. |
| [venue-templates](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/venue-templates/SKILL.md) | Adapt a manuscript to a publication format | Confirm current destination requirements. |
| [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) | Critique methodology and reporting | Respect review confidentiality and permissions. |
| [scholar-evaluation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scholar-evaluation/SKILL.md) | Prepare formative feedback | Keep official grading with the responsible evaluator. |
| [scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-slides/SKILL.md) | Prepare a defense presentation | Check that every slide matches the final manuscript. |

Two additional computing research skills come from [Hugging Face Skills](https://github.com/huggingface/skills) under its [Apache 2.0 repository license](https://github.com/huggingface/skills/blob/main/LICENSE).

| Skill | When useful | Check before relying on it |
|---|---|---|
| [huggingface-papers](https://github.com/huggingface/skills/blob/main/skills/huggingface-papers/SKILL.md) | Follow links from an AI paper to models or datasets | Compare the indexed preprint with the published version. |
| [huggingface-paper-publisher](https://github.com/huggingface/skills/blob/main/skills/huggingface-paper-publisher/SKILL.md) | Plan links between a paper and its public research artifacts | Publishing, linking and claiming authorship require explicit authorization. |

## Editing skill sources

The links below point to upstream documentation inspected for scope. These are optional resources. The editing module contains original guidance. External instructions and code are neither bundled nor required. License labels describe the linked skill or its repository at review time. Check the relevant file before redistributing any material. No installation or performance test is implied.

### Ten skill files

| Source | Relevant use | License source |
|---|---|---|
| [nothinx · naskah-id](https://github.com/nothinx/naskah-id/blob/main/SKILL.md) | Indonesian academic editing, revision boundaries and journal conventions | [MIT](https://github.com/nothinx/naskah-id/blob/main/LICENSE) |
| [msimchowitz · academic-voice](https://github.com/msimchowitz/writing-skills/blob/main/for-agents/academic-voice/SKILL.md) | Explanations and genre fit in research prose | [MIT](https://github.com/msimchowitz/writing-skills) |
| [msimchowitz · writing-cadence](https://github.com/msimchowitz/writing-skills/blob/main/for-agents/writing-cadence/SKILL.md) | Repetitive sentence structures and rhythm | [MIT](https://github.com/msimchowitz/writing-skills) |
| [msimchowitz · better-usage](https://github.com/msimchowitz/writing-skills/blob/main/for-agents/better-usage/SKILL.md) | Verb choice and logical relationships | [MIT](https://github.com/msimchowitz/writing-skills) |
| [msimchowitz · general-writing](https://github.com/msimchowitz/writing-skills/blob/main/for-agents/general-writing/SKILL.md) | Separate checks for body text, headings and captions | [MIT](https://github.com/msimchowitz/writing-skills) |
| [Cloudflare · prose](https://github.com/cloudflare/computer/blob/main/.agents/skills/prose/SKILL.md) | Technical documentation and Markdown conventions | [MIT](https://github.com/cloudflare/computer) |
| [Corey Haines · copy-editing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copy-editing/SKILL.md) | Review marketing clarity and substantiation | [MIT](https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE) |
| [Corey Haines · copywriting](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md) | Audience needs, headlines and web copy | [MIT](https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE) |
| [FonaTech · document-translation](https://github.com/FonaTech/Translation_Skills/blob/main/skills/document-translation/SKILL.md) | Source tracking and complete document translation | [MIT](https://github.com/FonaTech/Translation_Skills) |
| [lovstudio · translation-review](https://github.com/lovstudio/skills/blob/main/skills/translation-review/SKILL.md) | Severity triage as a workflow example only. The upstream language pair is Chinese–English. | [MIT](https://github.com/lovstudio/skills/blob/main/LICENSE) |

### Six tools and guides

- [Indonesian Thematic Thesaurus](https://tesaurus.kemendikdasmen.go.id/tematis/tentang) helps explore related words. Check each candidate in context.
- [Sipebi](https://kbbi.kemendikdasmen.go.id/Aplikasi/) offers Indonesian editing suggestions on Windows. Review each suggestion against the manuscript.
- [Microsoft Localization Style Guides](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides) lists an Indonesian guide for localized software terminology.
- [University of Manchester Academic Phrasebank](https://www.phrasebank.manchester.ac.uk/using-cautious-language/) illustrates degrees of academic caution. Develop wording for the specific evidence.
- [Vale](https://github.com/vale-cli/vale) offers configurable prose checks for markup. Repository license MIT.
- [textlint](https://github.com/textlint/textlint) supports rule-based writing checks. Repository license MIT. Review individual rules for language coverage and license.
