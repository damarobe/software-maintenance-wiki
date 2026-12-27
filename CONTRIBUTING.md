# Contributing

Keep stable anchors and relative URLs. Link a source-derived change to the lecture and slide; label added examples and assumptions. Do not introduce statistics or citations without evidence. Retain source attributions. Document formula conventions, units, zero-denominator behavior, and limitations.

For a content change, run `python -m mkdocs build --strict` and `python scripts/validate_links.py`. For a component change, run the browser checks and inspect desktop and mobile views. Do not commit the original PDFs, cached PNGs, Python environments, or generated `site/` directory.

Review changes through a pull request. Explain the teaching objective, what changed, and the checks actually performed. A numerical heuristic must not be silently promoted to a universal rule.
