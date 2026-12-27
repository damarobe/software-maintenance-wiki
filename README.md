# Software Evolution & Maintenance

An interactive English course wiki based on 12 supplied lectures by **Prof. Robertas Damaševičius**. Contains 12 explanatory chapters, 40 concept pages, 10 browser laboratories, an interactive knowledge graph, formative assessments, and 529 slide-level source references. **Original slide PDFs are not included.** Optimized WebP visuals preserve diagram context and low-text slides.

## Windows 11: run locally

Install Python 3.12 or newer and Git. Extract this ZIP and open a terminal in the `software-maintenance-wiki` folder containing `mkdocs.yml`.

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m mkdocs serve
```

Open <http://127.0.0.1:8000>. Stop with Ctrl+C. Using the interpreter path avoids PowerShell activation-policy issues. For macOS/Linux use `.venv/bin/python` instead. Standard site use needs no backend beyond a static server.

## Build and validate

```powershell
.venv\Scripts\python.exe -m mkdocs build --strict
.venv\Scripts\python.exe scripts/validate_links.py
```

The `site/` folder is generated locally. A prebuilt site is included in the ZIP for convenience; it is ignored by Git. Serve it with `py -m http.server 8000 --directory site`, then open the same local address. Do not double-click HTML files: search and JSON-backed components require HTTP.

## Create and publish the GitHub project

1. Create an **empty** repository named `software-maintenance-wiki` under `damarobe` on GitHub. Do not initialize it with another README.
2. In the extracted project directory, run:

```powershell
git init
git add .
git commit -m "Add interactive software maintenance course wiki"
git branch -M main
git remote add origin https://github.com/damarobe/software-maintenance-wiki.git
git push -u origin main
```

3. In repository **Settings → Pages**, select **GitHub Actions** as the source.
4. Open **Actions → Publish course wiki** and wait for successful build and deployment. If needed, use **Run workflow** after enabling Pages.
5. The intended URL is <https://damarobe.github.io/software-maintenance-wiki/>. This delivery does not create or publish that repository.

If choosing another repository name, update `site_url` and `repo_url` in `mkdocs.yml`; the components resolve assets relative to their script and support project-site paths. The validator's optional absolute-path prefix is currently the default repository name; site-generated content uses relative links.

## Updating content

Edit chapter Markdown under `docs/lectures/`, concepts under `docs/concepts/`, and tutorial pages under `docs/tutorials/`. The source text is separate in `docs/sources/`; never silently treat OCR corrections as new source claims. Stable section and concept anchors should be retained when renaming headings.

The editorial source data are in `scripts/chapters.py` and `scripts/concepts.py`. `scripts/build_content.py` regenerates chapters and course pages, overwriting manual changes to those generated files. **Choose either direct Markdown editing or source-data regeneration, and commit before regeneration.** `scripts/build_labs.py` regenerates tutorial pages. Update `mkdocs.yml` navigation when adding pages.

`metadata/concepts.yml` and `metadata/lecture-relations.yml` record concept and lecture mappings. `python scripts/build_crossreferences.py` rebuilds `docs/assets/graph.json` from those registries, including tutorial mappings. Validate after every update.

## Converting additional lectures

Source PDFs stay outside the repository. Install the optional conversion dependencies and Tesseract OCR with the English language data:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-conversion.txt
.venv\Scripts\python.exe scripts/convert_slides.py --input "E:\CourseSources" --output conversion-output
```

The converter hashes input content, caches each page, uses native text plus OCR when Tesseract is available, and writes text/optimized visuals without copying PDFs. Conversion output requires academic review and integration; it does not automatically author reliable chapters. Use `--workers 4` to limit resource use. If OCR is unavailable it marks affected pages for review. Review source text, update the chapter and concept mapping, then build and validate.

## Learning features

- Step, play, pause, replay, and reset controls in all laboratories.
- Actual computations with input validation; synthetic assumptions are labelled.
- Multiple-choice, numerical, true/false, and matching checks with feedback.
- Per-browser chapter completion; no cross-device synchronization or gradebook.
- Light/dark themes, responsive layout, keyboard-operable controls, and accessible text alternatives.
- No runtime telemetry, login, paid service, or audio.

## Provenance and limitations

Read `docs/audit.md` and `VALIDATION.md`. Chapters synthesize lecture material and add labelled teaching examples. Every slide has an extracted-text and visual reference, but OCR has not been manually proofread in full. Original standard editions and vendor examples remain historical source material, not current compliance claims. Unclear formulas and numerical assertions are flagged for lecturer review.

Core calculations, graph, quizzes, search, and navigation are local. MathJax and Mermaid use pinned major-version CDN URLs; they need internet on first load. The text remains readable without them. No WebGL, D3, Plotly, or Pyodide is required because the implemented examples use lightweight SVG and JavaScript. Python examples are provided for local execution. External video media are not bundled.

## Structure

- `docs/`: textbook, concepts, labs, quizzes, source references, assets, Python examples.
- `metadata/`: source hashes, slide inventory, concept relations, bibliography.
- `scripts/`: incremental extraction, content generation, cross-reference rebuilding, validation.
- `.github/workflows/`: validation and GitHub Pages deployment.
- `tests/`: browser checks for controls, calculations, navigation, and responsive layouts.

## Licensing

The MIT license applies only to newly authored software in this package. Lecture text, slide visuals, lecturer identity, and third-party material retain their original rights. This delivery does not grant a new public-distribution license for source imagery. See `LICENSE` and `NOTICE.md`.
