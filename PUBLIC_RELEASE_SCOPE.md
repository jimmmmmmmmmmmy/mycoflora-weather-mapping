# Public-Release Scope

## Included

- Structured Supplementary Data S1–S16 used to validate the manuscript-level numerical record.
- A standard-library Python validator and release-contract test.
- Data dictionaries, citation metadata, environment declaration, checksums, and a machine-readable manifest.
- A fresh validation record generated from the exact released tree.

## Deliberately excluded

- The restricted raw workbook.
- Source PDFs, source-paper images, and paper-derived working Markdown.
- Manual source-table transcriptions and private e-mail evidence.
- Raw weather-provider downloads and caches.
- Manuscript DOCX/PDF files, APS production files, page renders, prompts, handoffs, and local audit artifacts.

## Reproducibility boundary

The validator recomputes primary Spearman statistics, stored-count permutation *P* values, Benjamini–Hochberg *q* values, selection flags, and the reported primary/sensitivity set comparisons from the supplied structured Data S inputs. It cannot recreate the earlier ingestion, transcription, or weather-acquisition stages without materials deliberately excluded for rights, privacy, and project-governance reasons.
