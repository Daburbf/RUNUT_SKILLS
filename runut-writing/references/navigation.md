# Automatic navigation and numbering

Use this module for long reports and any request for automatic contents, lists, captions, references or pagination. Default to formal black text on white, including headings, links, captions, page numbers and generated lists. Follow an explicit template when it differs. Keep links clickable and recognizable, even in monochrome.

## Plan the numbering

Read the brief and template first. Record the language, heading depth, chapter and appendix conventions, caption placement, list order and page-number sequence. Distinguish a page with a hidden number from an uncounted page. Use the document's English or Indonesian labels consistently. For parallel editions, keep stable target identifiers and localize displayed labels, list headings and reference wording. In a bilingual document, give each object one number and one primary caption, with its translation outside the list entry unless required.

## Editable Word deliverables

Use native Word fields if the user expects numbering and lists to update after editing the DOCX. Work on a copy. Reuse existing fields, styles, bookmarks and section breaks. Avoid duplicating generated lists on subsequent runs. When inserting fields through Word automation, use collapsed insertion ranges to protect surrounding text.

1. **Headings and contents.** Apply Word's built-in heading styles by level or map the template's styles explicitly. Link a multilevel list to headings if chapter numbers are required. Keep cover text and list titles out of the contents unless requested. Create a [table of contents](https://learn.microsoft.com/en-us/office/vba/api/word.tablesofcontents.add) with the requested levels, links, right-aligned page numbers and tab leaders. Format the generated TOC styles so refreshing preserves typography.
2. **Captions and equations.** Use [InsertCaption](https://learn.microsoft.com/en-us/office/vba/api/word.range.insertcaption) or equivalent native sequence fields. Use distinct labels for figures, tables and equations. Register any custom labels in the target language. Keep the caption in the main text flow and on the same page as its object. For [chapter-based captions](https://support.microsoft.com/en-us/word/add-chapter-numbers-to-captions-in-word), use a consistently numbered chapter style. Keep equations editable. If only a parenthesized equation number is required, use a sequence field with a bookmarked number and align it with a right tab stop.
3. **Separate lists.** Create a [table of figures](https://learn.microsoft.com/en-us/office/vba/api/word.tablesoffigures.add) for each requested label, including a separate table list and an equation list when applicable. Match the exact caption sequence name. For number-only equations, supply meaningful entry text through a mapped style or dedicated entry fields if a descriptive list is required. Exclude source notes, translations and repeated table headers from the lists.
4. **In-text references.** Use [InsertCrossReference](https://learn.microsoft.com/en-us/office/vba/api/word.range.insertcrossreference) or bookmarked REF and PAGEREF fields. Choose the label and number, number alone or target page according to the sentence. Avoid duplicate prefixes. Do not type field braces, object numbers or page numbers as static text.
5. **Pagination.** Use [section breaks and page-number formatting](https://support.microsoft.com/en-us/word/customize-page-numbers-and-their-formats-in-different-word-document-sections) at numbering transitions. Unlink the affected header or footer when its contents change. Use PAGE fields. Apply lowercase Roman numerals to preliminary pages and restart the main text at Arabic 1 only if specified. Check first-page, odd-page, even-page and landscape variants separately.

## Optional helper for new Word documents

[word_report.py](../scripts/word_report.py) uses python-docx. Run from the skill directory with the scripts directory on the Python import path. The following fragment assumes a new Document called doc, checked data and a supplied image. Replace all displayed headings and sequence labels with the requested language. Reuse the exact same sequence ID for each matching index and caption.

```python
from docx.shared import Mm
import word_report as report

report.set_formal_styles(doc)
report.add_index(doc, "Contents", levels=3)
report.add_index(doc, "List of figures", sequence="Figure")
report.add_index(doc, "List of tables", sequence="Table")
doc.add_heading("Results", level=1)
report.add_table(doc, headers, checked_rows, table_title, "costs", numeric=(1,))
report.add_figure(doc, image_path, Mm(130), alt_text, figure_title, "workflow")
paragraph = doc.add_paragraph("See ")
report.add_reference(paragraph, "workflow")
paragraph.add_run(".")
report.add_page_number(doc.sections[-1].footer.paragraphs[0])
missing = report.check_targets(doc)
if missing:
    raise ValueError(f"Resolve these cross-references or lists before export: {missing}")
```

Use a unique bookmark for every target. Table column indexes are zero-based. Supply verified display strings with units in the heading or cell. The helper assumes a single-word sequence ID, continuous numbering and default placement above tables and below figures. For custom layouts use the lower-level add_caption function, or the template's own field configuration. Never reapply the default styles over a prescribed template. The helper writes field instructions with empty cached results. Refresh all fields before reading, printing or exporting. Review the [python-docx quickstart](https://python-docx.readthedocs.io/en/latest/user/quickstart.html) and [Word caption guidance](https://support.microsoft.com/en-us/word/add-format-or-delete-captions-in-word) when adapting these steps.

The target check only recognizes this helper's unsplit fields in the document body. It detects missing caption sequences and bookmark targets. It cannot verify page numbers, external fields or the meaning of a reference.

## Appendices and terminology

Use a dedicated heading style for each appendix and include it at the correct contents level. If a separate appendix list is required, generate it from that style or its own sequence. Collect abbreviations from the actual text. Expand each at first use unless the guide specifies otherwise. For a list of symbols, record symbol, meaning, units and applicable conditions. Preserve case and subscripts. Check for symbols with conflicting definitions. Omit empty lists unless a template explicitly requires them.

## Quarto source deliverables

Use [cross-reference IDs](https://quarto.org/docs/authoring/cross-references.html) such as `fig-flow`, `tbl-costs`, `eq-rate` and `sec-methods`. Assign each ID once, put the equation label immediately after the display equation, and refer to targets with syntax such as `@fig-flow`. Supply real figure and table captions. Set `toc: true`, the required `toc-depth` and, where appropriate, `number-sections: true`. Set [document language](https://quarto.org/docs/authoring/language.html) to `en` or `id`. Verify translated headings and [caption titles and prefixes](https://quarto.org/docs/authoring/cross-reference-options.html) in the output.

- For [LaTeX PDF](https://quarto.org/docs/reference/formats/pdf.html) or [Typst](https://quarto.org/docs/output-formats/typst.html), enable `lof: true` and `lot: true` for the requested lists. Use the destination template for front matter, special equation lists and page resets. Resolve all undefined references before delivery.
- For [DOCX](https://quarto.org/docs/output-formats/ms-word.html), inspect the rendered Word file. A source that regenerates references on render may still produce static caption text. If live Word editing is required, create or repair native fields and bookmarks before finalizing. Preserve the source and document any postprocessing needed after a new render.

## Refresh and verify

1. In a trusted layout engine, update internal numbering and reference fields. Preserve citation-manager fields, locked fields and external links. In Word, [Fields.Update](https://learn.microsoft.com/en-us/office/vba/api/word.fields.update) on the document covers the main story. Inspect relevant [other stories](https://learn.microsoft.com/en-us/office/vba/api/word.document.storyranges) such as headers and footers separately.
2. [Repaginate](https://learn.microsoft.com/en-us/office/vba/api/word.document.repaginate), update the [entire contents](https://learn.microsoft.com/en-us/office/vba/api/word.tableofcontents.update) and [each caption list](https://learn.microsoft.com/en-us/office/vba/api/word.tableoffigures.update), refresh page references and repeat until entries and page numbers stabilize. Investigate persistent movement. Save, reopen and export the final PDF from that same file when pagination must match.
3. Compare list counts and entries with the expected headings and captions. Verify target links and printed page labels, including numbering restarts. Check for missing or duplicate targets, unresolved references, stale results, field codes displayed as text, clipped leaders and stranded captions. Inspect each delivered format separately.
4. If only the XML or source is available, report which fields were inserted and which checks remain unverified. An update-on-open setting alone cannot establish accurate pagination. Distinguish live Word fields, references regenerated from source and fixed PDF navigation in the handoff.
