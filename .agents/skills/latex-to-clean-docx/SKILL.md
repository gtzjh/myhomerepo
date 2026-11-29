---
name: latex-to-clean-docx
description: Convert LaTeX documents into clean, editable Word (.docx) review documents with Python and Pandoc, covering internal cross-references, figures, tables, equations, and page breaks. Bibliography support is optional and detected automatically: documents with citations gain APA 7 references and linked citations, while documents without a bibliography convert without a .bib file. Use for LaTeX-to-Word conversion, journal submission DOCX preparation, reviewer-friendly manuscripts, patent or report documents that cite nothing, or regenerating a DOCX from a .tex source while preserving links to labeled content.
---

# LaTeX to Clean Word

## Requirements

- Python 3.
- Install Pandoc and expose it on `PATH`. If Pandoc is absent, download or install it before conversion; do not replace or upgrade an existing Pandoc installation without explicit approval.
- Provide one main `.tex` file. Supply a BibTeX `.bib` file only when the document has a bibliography; by default, use a `.bib` file with the same basename as the `.tex` file.
- Keep figures reachable through paths relative to the main `.tex` directory.

## Bibliography Detection

The converter decides whether to process a bibliography by inspecting the source before conversion, after expanding `\input` and `\include` and discarding `%` comments. It recognizes the natbib and biblatex citation families, including starred and capitalized variants such as `\citep`, `\parencite`, `\textcite`, and `\nocite`.

| Citations | `\printbibliography` | Behavior |
| --- | --- | --- |
| present | present | Process the bibliography; require the `.bib` and CSL files |
| absent | absent | Skip bibliography processing; no `.bib` file is needed |
| present | absent | Fail and report the missing `\printbibliography` |
| absent | present | Fail and report the missing citations |

When both are present, expect exactly one `\printbibliography[heading=none]` command and no other `\printbibliography` command.

Passing `--bib-path` for a document that needs no bibliography is an error, because the argument contradicts the detected mode. Omit it instead.

## Convert

1. Inspect the LaTeX source, referenced figures, and intended output path. Inspect the bibliography path only when the document cites sources.
2. Obtain approval before replacing an existing output document.
3. Run the bundled converter from the project root. The converter treats the current working directory as the project root and uses only `<project-root>/.latex-to-clean-docx/` for temporary files. It deletes any existing directory at that exact path before conversion. On Windows, use:

```bash
python <skill-directory>\scripts\main.py --tex-path <manuscript.tex> --bib-path <references.bib> --output-path <manuscript.docx>
```

   On macOS or Linux, use:

```bash
python3 <skill-directory>/scripts/main.py \
    --tex-path <manuscript.tex> \
    --bib-path <references.bib> \
    --output-path <manuscript.docx>
```

   Use the Python executable from the intended environment.

   For a document with no bibliography, drop `--bib-path` entirely:

```bash
python <skill-directory>\scripts\main.py --tex-path <document.tex> --output-path <document.docx>
```

4. Omit `--bib-path` for documents without a bibliography, or to use the `.bib` file beside the `.tex` file with the same basename.
5. Omit `--output-path` to write a `.docx` beside the `.tex` file with the same basename.
6. Use the reference DOCX, CSL, citation-filter, or Pandoc override parameters only when the user explicitly requests replacement resources or the executable cannot be resolved from `PATH`.
7. Confirm that the command exits successfully and the requested output exists. After successful conversion and replacement, the converter deletes `<project-root>/.latex-to-clean-docx/`. If conversion or replacement fails, it retains that directory for diagnosis.

## Bundled Resources

- Run `scripts/main.py` directly with Python for the standard-library-only export and replacement pipeline. It resolves bundled resources relative to its own location and accepts conversion arguments directly.
- Use `scripts/citation_links.lua` through the converter to link author-date citations and comma-delimited parenthesized numeric citation clusters to bibliography entries. The converter applies it only when the document has a bibliography.
- Use `scripts/layout_markers.lua` through the converter to restore `\clearpage` page breaks and `\noindent` paragraphs, which Pandoc's LaTeX reader discards. The converter always applies it, including for documents without a bibliography. It takes no command-line or configuration override.
- Use `references/template/pnas.docx` as the default Pandoc Word style template.
- Use `references/csl/apa.csl` as the offline APA 7 citation style. Preserve its embedded CC BY-SA 3.0 rights metadata.

## Default Output

Preserve Pandoc bookmarks and internal links for labeled sections, figures, tables, and equations, plus bibliography entries when the document has a bibliography. Allow Pandoc to replace labels that exceed Word bookmark limits with generated bookmark names; the links remain valid. Pandoc and `references/template/pnas.docx` determine the output formatting; the converters do not modify DOCX formatting after Pandoc completes.

When a LaTeX `\includegraphics` command references a PDF, use an existing sibling image with the same basename in this order: `.png`, then `.tif`. Keep the original PDF reference if neither file exists. Do not convert image files or modify the source `.tex` or `.bib`; prepare a temporary export copy and replace the requested DOCX after Pandoc completes successfully.

Keep every workflow-owned intermediate file in the fixed `.latex-to-clean-docx` directory under the current working directory. Do not create randomly named temporary directories or staging files elsewhere. Remove the fixed temporary directory only after Pandoc succeeds, the requested DOCX exists, and final replacement succeeds.

## Boundaries

- The bundled Lua citation filter supports APA-style author-date citations and comma-delimited parenthesized numeric clusters whose visible numbers map to citeproc bibliography entries. It does not expand numeric ranges or support arbitrary CSL citation layouts.
- Bibliography detection reads `\printbibliography`, which biblatex provides. It does not recognize a `thebibliography` environment or a `\bibliography` command from plain BibTeX.
- Pass one main LaTeX file. The converter expands simple `\input` and `\include` trees itself, for both bibliography detection and the export copy.
- Do not compile LaTeX as part of this workflow.
- Do not copy manuscript-specific sources, generated export files, figures, or submission documents into this skill.
