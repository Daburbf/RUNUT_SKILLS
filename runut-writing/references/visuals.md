# Figures, maps, tables and illustrations

Use this module when readers need to compare values, understand a mechanism, locate a place or inspect evidence. A short sentence can carry a single finding. Add a visual when it answers a specific reader question.

## Plan the evidence and placement

1. Read the report brief, template and available material. Identify the claim, audience, output language, intended page width and any binding figure or table rules.
2. For each proposed visual, record its stable ID, the question it answers, source file or persistent link, exact sheet, range or page, measurements, unit, period, filters, calculations, permission and location in the manuscript. Keep this record with the working files.
3. Build the source table before plotting. Reconcile counts, denominators, missing values, units and totals with the original. If evidence is missing, omit the quantitative visual or supply a clearly marked working specification. Never populate it with estimated or invented observations.
4. Use the requested language for captions, labels, legend, notes and alternative text. For Indonesian and English editions keep identifiers and data aligned. Localize displayed dates and decimal punctuation independently. Keep original file names, code and geographic identifiers intact. Allow different line breaks in each language.
5. Use black text on white by default, including axis labels, table headings and captions. Use white backgrounds, black outlines, direct labels, different marker shapes, line patterns or light hatching. Preserve original evidence. If a color-dependent visual would lose meaning, prepare an accurate monochrome equivalent or flag the need for a specific exception. Describe any transformation.

## Choose the representation

| Reader question | Preferred form | Essential safeguard |
|---|---|---|
| What are the exact amounts, obligations or dates? | Native table | Put units in headers and state what each total includes. |
| How do categories compare? | Sorted bars or a dot plot | Start bars at zero. Keep meaningful natural orders such as workflow stages. |
| How did the measure change over time? | Line chart with dated observations | Represent missing periods as gaps. Distinguish observed, target and forecast values. |
| How variable were the observations? | Dot plot, histogram or box plot | State the sample size and clarify bins, whiskers or intervals. Protect small groups. |
| Are two variables related? | Scatterplot | Explain the unit of observation and the method behind any fitted line. Avoid unsupported causal claims. |
| Where does a pattern occur? | Location or thematic map | Use a consistent geographic unit. Provide a table or description for readers who cannot interpret the map. |
| How does a system work? | Editable process diagram or annotated schematic | Match every arrow, decision and exception to the described process. |
| What was actually observed? | Authorized original photograph, scan or instrument image | Trace it to the source and identify modifications. |
| What does a concept mean? | Explanatory illustration | Label it as conceptual. Exclude unsupported geographic, experimental and historical details. |

## Make editable tables

Build a native Word or spreadsheet table from the verified records. Retain the editable source for PDF delivery. Keep one observation per row and one measure per column where feasible. Align text left and comparable numbers by decimal place or right edge. Put the unit in the heading. Use consistent precision within a measure. Define symbols for missing, withheld and inapplicable values separately from zero.

Use a short header row and repeat it on continuation pages. Avoid merged cells for data. Keep a row together when it fits. For a wide table, shorten headings with explained abbreviations, split related column groups, or use a permitted landscape section. Check the smallest text at actual size. Keep totals and qualifications with their table.

- **Academic example.** For a literature comparison, use columns for study, population, method, outcome definition, result and limitation. Make the reference for each row traceable. Compare only compatible measures.
- **Business example.** For a budget reconciliation, use approved amount, actual amount, variance and explanation. Define the direction of variance, reporting period, currency, tax treatment and source. Verify the grand total from the original values.
- **Institutional example.** For an activity record, use date, planned deliverable, completed work, evidence reference and responsible unit. Mark an unconfirmed activity as pending. Omit personal identifiers unnecessary for the audience.

## Build figures, diagrams and maps

**Statistical figures.** Save plotting code or an editable chart alongside the source data when permitted. Set the figure to its final column or page width before judging fonts. Give comparable panels consistent scales unless clearly explained. Define each uncertainty band and state its basis. Validate the plotted series against every value used, including ordering and exclusions.

**Diagrams.** Start with a short list of entities and directional relationships. Lay out the main sequence first, then add decisions, alternatives and feedback. Distinguish data flow from responsibility. Give each branch an explicit condition. Keep source files such as Mermaid, draw.io or SVG. Reopen the rendering and trace every path. Label a proposed workflow as proposed.

**Maps.** Identify the geographic source, data date, boundary vintage, coordinate reference system and license. Check unmatched and duplicate joins. Choose a suitable projection for distance or area calculations. Shade comparable rates or shares by area. Consider proportional symbols for counts. Distinguish unavailable data from low values. Include interpretable legend breaks and relevant scale or orientation information. Check label overlap and avoid disclosing sensitive locations.

**Photographs and illustrations.** Preserve originals and credit the creator. Record permitted crops or adjustments and keep scale bars valid. Obtain appropriate authorization before sharing identifiable images. For a conceptual illustration, specify the subject, relationships, approved references, aspect ratio, whitespace and exclusions. Typeset labels separately and verify them against the manuscript. If a generator was used, identify the illustration appropriately and follow the destination's disclosure requirements. Never substitute a generated scene for evidence of an event, site visit, result or participant.

## Optional chart helper

For a small, complete series use [plot.py](../scripts/plot.py) with Matplotlib 3.6 or later. Run from the skill directory.

```sh
python scripts/plot.py checked.csv chart.svg --category group --measure count --ylabel "Participants (people)" --kind bar
```

Supply unique categories and verified decimal inputs with a dot and no thousands separators. Adjust the column names and localize the axis label. Use `--decimal ,` to display a decimal comma. Choose PNG for broad Word support or retain SVG for vector use. The program refuses to overwrite an existing file. Keep the CSV, command, and source note together.

The helper preserves row order, uses equally spaced categories, and rejects missing or duplicate observations. Use a line only for ordered, equally spaced intervals. For missing periods, uneven dates, uncertainty bands, multiple series or a specialized graph, use a suitable plotting workflow that preserves the underlying data. Never fill a gap with zero to satisfy the helper. Inspect tick precision, label overlaps, typeface and legibility at the final size.

## Place and proof

1. Introduce each visual near its first reference. Follow the required numbering and caption placement. Use automatic cross-references where supported. Caption patterns below are specifications for working drafts. Replace all fields or remove the incomplete visual before delivery.
   - **Table [number].** [Measure] by [group] during [period], in [unit]. [Definition of denominator and missing values]. Source [record and locator].
   - **Figure [number].** [Observed variable or process] in [setting]. [Meaning of symbols or intervals]. Source [record and locator]. [Relevant transformations].
2. Write a concise text alternative describing the reader's task and supported finding. Provide a nearby data table or longer description for complex graphics. Check the reading order and table headers in the delivered format.
3. Retain editable originals. Prefer a compatible vector export for line art. For raster images, check pixel dimensions at the placed size against the publisher's requirements. Inspect text, axes, legends, labels and source lines in the final PDF and DOCX.
4. Compare all numbers and claims across text, abstract, figures, tables and appendices. Review grayscale contrast, clipping, page breaks, captions separated from objects, repeated numbering and incorrect links. A text-color check cannot inspect text baked into images. Record only the checks performed.

## Additional skill sources

These 13 upstream skill files were checked for scope. They are optional references. No installation or execution is implied. License notes reflect the skill metadata or linked repository. Verify exact terms before redistributing any materials. External services, libraries, data and templates can have separate conditions.

| Skill | Useful application | Limit or license |
|---|---|---|
| [OpenAI · visualization-strategy-and-critique](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/skills/visualization-strategy-and-critique/SKILL.md) | Compare visual choices against reader tasks and critique the result. | Web-oriented. Recheck static export. License unconfirmed. |
| [K-Dense · matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) | Control scientific plot labels, axes and panel spacing. | Skill metadata points to [Matplotlib terms](https://github.com/matplotlib/matplotlib/tree/main/LICENSE). |
| [K-Dense · seaborn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/seaborn/SKILL.md) | Inspect distributions and compare groups. | Check implicit aggregation. Metadata lists BSD-3-Clause. |
| [K-Dense · geopandas](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/geopandas/SKILL.md) | Check vector geography and spatial joins. | Verify boundaries independently. Metadata lists MIT. |
| [Mapbox · mapbox-cartography](https://github.com/mapbox/mapbox-agent-skills/blob/main/skills/mapbox-cartography/SKILL.md) | Establish map hierarchy, labeling and visual emphasis. | [MIT repository](https://github.com/mapbox/mapbox-agent-skills). Check basemap attribution and service terms. |
| [mgifford · maps](https://github.com/mgifford/accessibility-skills/blob/main/skills/maps/SKILL.md) | Plan accessible alternatives to maps. | [AGPL-3.0 repository](https://github.com/mgifford/accessibility-skills). Reference only. |
| [Posit · quarto-authoring](https://github.com/posit-dev/skills/blob/main/quarto/quarto-authoring/SKILL.md) | Structure tables and cross-references in existing Quarto projects. | MIT metadata. Validate each output format. |
| [DELONG-L · paper-figures-tables](https://github.com/DELONG-L/Academic-Paper-Skills/blob/main/paper-figures-tables/SKILL.md) | Review academic comparison tables and figure evidence. | [MIT repository](https://github.com/DELONG-L/Academic-Paper-Skills). Verify every cited row. |
| [Miaopingyi · optimize-latex-tables](https://github.com/Miaopingyi/optimize-latex-tables-skill/blob/main/SKILL.md) | Fit long technical tables into a LaTeX template. | [MIT repository](https://github.com/Miaopingyi/optimize-latex-tables-skill). Compile before checking width. |
| [QIANJINYDX · draw-science](https://github.com/QIANJINYDX/research-drawio-skill/blob/main/skills/draw-science/SKILL.md) | Plan an editable research workflow in draw.io. | License unconfirmed. Reference only. |
| [cathrynlavery · diagram-design](https://github.com/cathrynlavery/diagram-design/blob/main/skills/diagram-design/SKILL.md) | Clarify system boundaries and current versus proposed architecture. | MIT metadata. Validate the actual relationships. |
| [JimLiu · baoyu-article-illustrator](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/SKILL.md) | Choose locations where an explanation benefits from an illustration. | [MIT repository](https://github.com/JimLiu/baoyu-skills). Check illustration rights and generation requirements. |
| [lovstudio · lov-document-illustrator](https://github.com/lovstudio/document-illustrator-skill/blob/main/SKILL.md) | Plan a coordinated set of illustrations across sections. | MIT metadata. Work on a copy and keep confidential material local. |

## Nine implementation and publication references

- The UK Office for National Statistics covers [visualization principles](https://service-manual.ons.gov.uk/data-visualisation/guidance/principles) and [choropleth maps](https://service-manual.ons.gov.uk/data-visualisation/chart-types/choropleth-maps).
- W3C explains [complex image descriptions](https://www.w3.org/WAI/tutorials/images/complex/) and [table relationships](https://www.w3.org/WAI/tutorials/tables/). Apply the concepts through the native accessibility features of each target format.
- [Microsoft Word accessibility](https://support.microsoft.com/en-gb/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities) covers accessible headers and document checks. The [python-docx quickstart](https://python-docx.readthedocs.io/en/latest/user/quickstart.html) shows how to create native tables.
- Quarto documents [table authoring](https://quarto.org/docs/authoring/tables.html) and [cross-references](https://quarto.org/docs/authoring/cross-references.html).
- The [Nature Reviews figure guide](https://www.nature.com/documents/natrev-figure-guidelines-v1.pdf) provides a publisher-specific production example. Follow the requirements of the actual destination.
