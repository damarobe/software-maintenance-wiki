# Validation report — 27 December 2026

## Executed successfully

- Strict MkDocs build using the pinned dependency versions.
- 86 built HTML pages checked for local links and fragment destinations: zero errors.
- All 12 lecture inventories contain their expected page sequence: 529 slides total.
- All 529 optimized source visuals exist.
- Knowledge graph: 62 nodes and 178 relationships; destinations and referenced node IDs resolve.
- No PDF files found within the project.
- JavaScript syntax validation and Python compilation checks.
- Python metric examples produce availability 0.99, instability 0.2, and SCI 0.7 gCO2e/transaction.
- 21 DOM-level functional checks passed using jsdom: all 10 lab control sets; selected expected numerical values and invalid inputs; failed-validation release blocking; backward slicing; refactoring threshold behavior; 12 quiz components; numerical, matching and true/false assessment; local completion restoration; graph filtering and project-base URL resolution.

Machine-readable results are in `validation-results.json` and `component-results.json`.

## Not completed in a real browser

The installed Chromium launcher had no executable browser behind it. The Playwright browser download was denied by the environment, and the separate cloud browser could not connect to the local preview. Therefore desktop/mobile rendering, keyboard traversal, screen-reader behavior, actual Material search interaction, CDN MathJax/Mermaid rendering, and browser-specific behavior have **not** been certified. jsdom checks are functional DOM checks, not a substitute for browser rendering tests.

`tests/browser_check.py` is provided for a browser-capable machine. Install Playwright and its Chromium runtime, serve the built site, then run:

```powershell
py -m pip install playwright
py -m playwright install chromium
py -m http.server 8765 --directory site
# In a second terminal:
py tests/browser_check.py http://127.0.0.1:8765/
```

For DOM tests, install Node.js, run `npm install` in `tests`, then `npm test`.

## Editorial validation

Representative slide diagrams from every lecture were inspected visually, and additional metric formulas were checked against their slide images. Every page has extracted text and a retained visual. The full OCR transcription has not been manually proofread. Nine sparse-text slides are flagged in `docs/audit.md`. Chapter synthesis consolidates repeated slides; it is not an individually expanded commentary on each slide.

External reference pages were consulted selectively. Original slide statistics, tool status, vendor examples, and all external media URLs were not independently validated. Deployment workflows were prepared but not executed on GitHub.

## Maintenance note

The installed Material package reports a maintenance end date of 5 May 2027 and identifies Zensical as its successor. This delivery retains the requested MkDocs/Material stack with tested pinned versions; review migration options before long-term dependency upgrades. No migration compatibility is claimed here.
