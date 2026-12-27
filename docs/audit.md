# Coverage and editorial review

## Extraction inventory

All 12 lectures and all 529 pages have a slide-level text/image entry. Native extraction and Tesseract OCR were compared per page. OCR is not a verified transcript. Representative diagrams from every lecture were visually inspected; all pages have not been manually proofread.

| Lecture | Pages | OCR-selected pages | Sparse pages |
|---|---:|---:|---:|
| [1. Technical debt and software maintenance](sources/lecture-01.md) | 40 | 30 | 1 |
| [2. Legacy systems and modernization](sources/lecture-02.md) | 67 | 31 | 3 |
| [3. Software evolution and Lehman’s laws](sources/lecture-03.md) | 44 | 39 | 0 |
| [4. Software quality evaluation and metrics](sources/lecture-04.md) | 33 | 23 | 1 |
| [5. Object- and service-oriented metrics](sources/lecture-05.md) | 40 | 36 | 1 |
| [6. Code smells and refactoring](sources/lecture-06.md) | 37 | 32 | 1 |
| [7. Anti-patterns and structural recovery](sources/lecture-07.md) | 45 | 43 | 0 |
| [8. Maintenance processes and lifecycle models](sources/lecture-08.md) | 50 | 46 | 0 |
| [9. Configuration management and version control](sources/lecture-09.md) | 44 | 33 | 0 |
| [10. Program understanding and software visualization](sources/lecture-10.md) | 42 | 40 | 0 |
| [11. Software reviews and inspections](sources/lecture-11.md) | 37 | 29 | 1 |
| [12. Sustainability in software maintenance](sources/lecture-12.md) | 50 | 34 | 1 |

## Sparse-text review queue

- [Lecture 1, slide 40](sources/lecture-01.md#slide-40) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 2, slide 2](sources/lecture-02.md#slide-2) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 2, slide 7](sources/lecture-02.md#slide-7) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 2, slide 67](sources/lecture-02.md#slide-67) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 4, slide 16](sources/lecture-04.md#slide-16) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 5, slide 23](sources/lecture-05.md#slide-23) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 6, slide 37](sources/lecture-06.md#slide-37) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 11, slide 37](sources/lecture-11.md#slide-37) — inspect the retained visual; the page may be a title, question, or image-only content.
- [Lecture 12, slide 12](sources/lecture-12.md#slide-12) — inspect the retained visual; the page may be a title, question, or image-only content.

## Academic qualifications

- Chapter 1: maintenance purpose and proactive/reactive scheduling are distinct dimensions; autonomous repair claims are capabilities to validate, not guaranteed performance.
- Chapter 3: Lehman’s laws are empirical and scoped; source Linux dates and historical plots should not be treated as a complete modern history or a downloadable numerical dataset.
- Chapters 4–5: thresholds are heuristics; quality-standard editions differ; cyclomatic complexity does not count all feasible executions. WMC convention is a sum, LCOM has variants, and instability is undefined with no dependencies.
- Chapter 5: Nap/Nop usage ratios do not establish semantic cohesion. SQMMA coefficients require the original definitions and calibration; source formulas remain visible in the appendix.
- Chapter 6: behavior preservation is a requirement of refactoring, not an automatic guarantee provided by a tool.
- Chapter 7: some source diagrams contain decorative or corrupted mathematical-looking text. No unverified complexity formula is adopted as a theorem.
- Chapters 8–9: historical vendor examples and standard editions are retained as source material, not verified claims of current compliance or support dates.
- Chapter 10: numerical comprehension-cost claims need the underlying study and population before generalization. Cognitive-model summaries are introductory; the source visuals remain authoritative for what the lecture presented.
- Chapter 11: defect-detection percentages, prescribed preparation schedules, and historical review-tool examples are not universal or current guarantees.
- Chapter 12: system-size/work-hour charts and numerical architecture rules are not validated datasets. SCI is an explicitly added example with a separate external source.

## Scope and limitations

Chapters consolidate repeated slides into explanatory topics. Every original slide remains traceable in the source appendix, but not every slide has a separately authored commentary. All visuals are optimized WebP; consult their retained labels for diagram details. Some OCR equations and reading order need lecturer review. Original PDFs, embedded video files, and music are not included. External video URLs in transcripts are source references only.

Core navigation, search, quizzes, graph, and calculations work without a runtime backend. MathJax and Mermaid load from a CDN when online; the underlying equation notation and diagram source remain readable if they cannot load. Browser examples use JavaScript; Python examples run locally, without a large Pyodide download. No 3D/WebGL demonstration is included because it adds no necessary instructional value for these topics.

The repository is ready to build and deploy; no GitHub repository was created and no public deployment was performed. Rights to source and third-party slide imagery remain with their holders; the code license does not relicense those materials.
