# Semantic Afterlife

*When Repetition Outlasts the Prompt in Blockwise Text Generation*

Editorial revision of 26 December 2026

The canonical manuscript is [`main.tex`](main.tex), with bibliography
[`refs.bib`](refs.bib). [`main.ru.tex`](main.ru.tex) is its complete Russian
mirror with the same sections, equations, tables, figures, claims and sources.
The [publication assembly](../docs/decisions/ADR-0031-publication-assembly.md)
and [statistical correction](../docs/decisions/ADR-0034-descriptive-publication-revision.md)
use the closed computational record. There are no new generations or estimates.

The paper separates textual repetition, reaching the planned horizon,
and initial-text dependence. Families remain separate. The separately generated
occupancy replication is the primary occupancy evidence; the earlier
panel is explicitly archival because its source vectors are not recoverable.
The selected long continuations remain a separate censored observation.

## Build

Use TeX Live with `texlive-latex-extra`, `texlive-fonts-recommended`,
`texlive-lang-cyrillic`, `cm-super`, `lmodern`, and `librsvg2-bin`. On Windows, the same
commands can run in WSL from this checkout.

```bash
bash paper/compile.sh all        # identified English and Russian
bash paper/compile.sh anonymous  # anonymous English
python scripts/package_paper_evidence.py --output paper/releases/semantic-afterlife-evidence.zip
```

Individual builds use `en` or `ru`. Auxiliary files go to the ignored
`paper/build/` directory. Rebuild after changing a source or bibliography.

## Files

- [`English`](releases/semantic-afterlife-en.pdf)
- [`Russian`](releases/semantic-afterlife-ru.pdf)
- [`Anonymous English`](releases/semantic-afterlife-anonymous.pdf)
- [`Supporting tables and provenance`](releases/semantic-afterlife-evidence.zip)
- [Author checklist and submission text](SUBMISSION.md)

Identified versions use the TMLR `preprint` option. The anonymous version
uses the official submission option and contains no author identity in
its visible text or PDF author metadata. Preparing it is not a submission
to a venue.

## Style provenance

The unmodified `tmlr.sty`, `tmlr.bst`, and `fancyhdr.sty` come from
[JmlrOrg/tmlr-style-file](https://github.com/JmlrOrg/tmlr-style-file/tree/7bf90efe3a0debbba703c05c43f3ff7e4d4a2992),
revision `7bf90efe3a0debbba703c05c43f3ff7e4d4a2992`.
The upstream licence is retained as [`tmlr-LICENSE`](tmlr-LICENSE).
Do not modify the venue style to force a layout.

## Evidence and verification

Figure 1 uses the existing hosted replication plot. Figure 2 uses the
S12 follow-up SVG composed into a vector PDF under `paper/build/figures/`.
[`figure-layout.sed`](figure-layout.sed) translates the complete legend group into empty space so that it does
not cover markers. No plotted values, paths, labels, or experimental
artifacts are changed. `compile.sh` reproduces this display-only copy.
Quantitative findings retain artifact paths and run
identifiers in their LaTeX source comments. Experiment configurations
supply protocol settings. Cite verified primary sources from
[`related-work.md`](../docs/literature/related-work.md).

Table 3 replaces the previous local interval plot. Its rows keep the original
point estimates and the numbers of admissible comparisons. The archived
interval columns are included for audit only. Read the README in the ZIP
before using the original tables. Its checksums and run identifiers allow
comparison to the archived estimates. The archive excludes full generations,
provider logs and model weights. Existing public records can be linked by ID.

```bash
python -m pytest -q tests/test_paper_manuscript.py
afterlife review --stage s13
```

The final publication reading and build checks are recorded in
[`PUBLICATION_REVIEW.md`](PUBLICATION_REVIEW.md). The existing
`afterlife review --stage s13` gate checks the synthesis record; it
does not certify scientific validity or recover the archival vectors.
