import sys,json,pathlib,re,html,yaml,shutil
from chapters import CHAPTERS
from concepts import DEFINITIONS,REUSE
R=pathlib.Path(__file__).resolve().parents[1];D=R/'docs'
def write(p,s):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
slides=json.loads((R/'metadata/slides.json').read_text());sources=json.loads((R/'metadata/sources.json').read_text())
registry=[];edges=[]
for c in CHAPTERS:
 n=c['id'];src=[s for s in slides if s['lecture']==n];slug=f'lecture-{n:02}'
 text=f"# {n:02} · {c['title']}\n\n<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER {n:02}</span>\n\n"
 text+='!!! info "Reading this chapter"\n    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.\n\n'
 text+='## Learning objectives\n\n'+ '\n'.join(f'- Explain {s[0].lower()} and apply the distinction to a maintenance decision.' for s in c['sections'])+'\n\n'
 text+='## Prerequisites\n\n'+(' · '.join(f'[Chapter {p}: {CHAPTERS[p-1]["title"]}](lecture-{p:02}.md)' for p in c['prereq']) if c['prereq'] else 'Basic programming, testing, and familiarity with a software project.')+'\n\n'
 text+='**Concepts:** '+ ' · '.join(f'[{k.replace("-"," ")}](../concepts/{k}.md)' for k in c['concepts'])+'\n\n'
 for i,(title,pat,body) in enumerate(c['sections'],1):
  matches=[s['slide'] for s in src if re.search(pat,s['text'],re.I)]
  refs=matches[:8] or [1]
  text+=f'## {title} {{#l{n:02}-section-{i}}}\n\n{body}\n\n'
  text+='*Source basis: '+', '.join(f'[slide {p}](../sources/{slug}.md#slide-{p})' for p in refs)+'.*\n\n'
 text+='## Worked example — added teaching material\n\n'+c['example']+'\n\n'
 if c['formula']:
  text+=f"### Equation {n}.1 {{#eq-{n}-1}}\n\n\\[\n{c['formula']}\n\\]\n\n{c['formula_text']}\n\n"
 # One representative source figure, independently traceable; full visuals in appendix.
 figure={1:15,2:49,3:23,4:28,5:10,6:21,7:42,8:36,9:23,10:20,11:19,12:26}[n]
 text+=f'## Source figure {{#fig-{n}-1}}\n\n<figure><img src="../../assets/slides/L{n:02}-{figure:03}.webp" loading="lazy" alt="Lecture {n}, slide {figure}: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure {n}.1. Supplied lecture {n}, slide {figure}. Original labels retained.</figcaption></figure>\n\n[Read the figure’s extracted text](../sources/{slug}.md#slide-{figure}).\n\n'
 text+=f'## Interactive investigation\n\n[Open the {c["lab"]} tutorial](../tutorials/{c["lab"]}.md). Adjust inputs, predict the outcome, then explain any difference.\n\n<maintenance-lab mode="{c["lab"]}"></maintenance-lab>\n\n'
 text+=f'## Common mistakes and limitations\n\n{c["pitfall"]}\n\n## Key takeaways\n\n- Use explicit definitions and state the context of a maintenance decision.\n- Relate {c["concepts"][0].replace("-"," ")} to observable behavior and change effort.\n- Use the source references to distinguish lecture claims from added interpretation.\n\n## Self-assessment\n\n{c["question"]}\n\n??? success "Discuss the answer"\n    {c["answer"]}\n\n<course-quiz chapter="{n}"></course-quiz>\n\n## Practical assignment\n\n{c["exercise"]}\n\n**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.\n\n'
 text+='## Related topics and backlinks\n\n'+ '\n'.join(f'- [Chapter {p}: {CHAPTERS[p-1]["title"]}](lecture-{p:02}.md)' for p in sorted(set(c['prereq']+REUSE[n])))+'\n\n'
 text+=f'## Further reading and source record\n\n[Academic references](../references.md) · [All {len(src)} source slides, text and figures](../sources/{slug}.md) · [Editorial review notes](../audit.md)\n\n<course-progress chapter="{n}"></course-progress>\n'
 write(f'docs/lectures/{slug}.md',text)
 # all source text escaped, never interpreted as site instructions or scripts
 st=f'# Lecture {n} · Source reference\n\n**Source:** {sources[n-1]["filename"]}. **Pages:** {len(src)}.\n\n[Read the textbook chapter](../lectures/{slug}.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.\n\n'
 for s in src:
  title=' '.join(s['text'].split())[:100] or 'Image-only slide'
  st+=f'## Slide {s["slide"]} {{#slide-{s["slide"]}}}\n\n**{html.escape(title).replace('[','&#91;').replace(']','&#93;')}** · Extraction: {s["method"]}'+ (' · **Review: sparse text**' if s['review'] else '')+'\n\n'
  st+=f'<details><summary>View source slide {s["slide"]}</summary><img src="../../assets/slides/{s["image"]}" loading="lazy" alt="Lecture {n}, slide {s["slide"]}; machine-readable transcription follows below."></details>\n\n<pre class="slide-transcript">{html.escape(s["text"] or "No reliable text recovered; inspect the slide image.").replace("[","&#91;").replace("]","&#93;")}</pre>\n\n'
 write(f'docs/sources/{slug}.md',st)
 for k in c['concepts']:
  related=[x for x in c['concepts'] if x!=k]
  item={'id':k,'label':k.replace('-',' ').title(),'definition':DEFINITIONS[k],'introduced_in':n,'applied_in':REUSE[n],'related':related,'url':f'concepts/{k}/'};registry.append(item)
  ct=f'# {item["label"]} {{#{k}}}\n\n**Definition.** {DEFINITIONS[k]}\n\n## Explanation and example\n\n{c["sections"][0][2].split(chr(10)+chr(10))[0]}\n\n**Illustrative application:** {c["example"]}\n\n'
  if c['formula']:ct+=f'## Related chapter equation\n\n[{n}.1 and its assumptions](../lectures/lecture-{n:02}.md#eq-{n}-1). This chapter equation is relevant context, not necessarily a definition of this concept.\n\n'
  ct+=f'## Learn and practice\n\n- Introduced in [Chapter {n}](../lectures/lecture-{n:02}.md).\n- [Interactive tutorial](../tutorials/{c["lab"]}.md).\n- [Exercise and assessment](../lectures/lecture-{n:02}.md#practical-assignment).\n\n## Prerequisites\n\n'+(', '.join(f'[Chapter {p}](../lectures/lecture-{p:02}.md)' for p in c['prereq']) or 'Basic programming knowledge.')+'\n\n## Related concepts\n\n'+', '.join(f'[{x.replace("-"," ")}]({x}.md)' for x in related)+'\n\n## Applied in — backlinks\n\n'+('\n'.join(f'- [Chapter {p}: {CHAPTERS[p-1]["title"]}](../lectures/lecture-{p:02}.md)' for p in REUSE[n]) or 'Integrative topic: use in the capstone maintenance plan.')+'\n'
  write(f'docs/concepts/{k}.md',ct)
 for p in c['prereq']:edges.append({'source':f'lecture-{p:02}','target':slug,'type':'prerequisite'})
 for k in c['concepts']:edges.append({'source':slug,'target':k,'type':'introduces'})
 for p in REUSE[n]:
  for k in c['concepts']:edges.append({'source':k,'target':f'lecture-{p:02}','type':'applied-in'})
write('metadata/concepts.yml',yaml.safe_dump(registry,allow_unicode=True,sort_keys=False));write('metadata/lecture-relations.yml',yaml.safe_dump(edges,sort_keys=False))
nodes=[{'id':f'lecture-{c["id"]:02}','label':f'{c["id"]:02} · {c["title"]}','url':f'lectures/lecture-{c["id"]:02}/','kind':'lecture'} for c in CHAPTERS]+[{**i,'kind':'concept'} for i in registry]
for lab in sorted({c['lab'] for c in CHAPTERS}):
 nodes.append({'id':'lab-'+lab,'label':lab.title()+' lab','url':f'tutorials/{lab}/','kind':'tutorial'})
 for c in CHAPTERS:
  if c['lab']==lab:edges.append({'source':f'lecture-{c["id"]:02}','target':'lab-'+lab,'type':'practices'})
write('docs/assets/graph.json',json.dumps({'nodes':nodes,'edges':edges},ensure_ascii=False))
write('docs/concepts/index.md','# Concept encyclopedia\n\nDefinitions use stable concept identifiers. Each page links to its introducing chapter, applications, and practice.\n\n'+ '\n'.join(f'- [{i["label"]}]({i["id"]}.md) — {i["definition"]}' for i in registry))
write('docs/graph.md','# Course knowledge graph\n\nSelect a lecture or search for a concept. The graph shows its immediate relationships; the accessible list beneath it provides the same destinations. Prerequisite and application links are editorial mappings, not claims that the slides explicitly specify a prerequisite.\n\n<course-graph></course-graph>\n')
write('docs/index.md','''# Software Evolution & Maintenance

<div class="hero"><span class="eyebrow">A CONNECTED COURSE TEXTBOOK</span><h2>Understand change.<br>Build software that lasts.</h2><p>Prof. Robertas Damaševičius · English · 12 lecture chapters</p><p>Explore the decisions, measurements, and engineering practices that keep software useful throughout its lifetime.</p></div>

<div class="stat-grid"><div><strong>12</strong>chapters</div><div><strong>40</strong>concepts</div><div><strong>10</strong>interactive labs</div><div><strong>529</strong>source slides indexed</div></div>

## Start learning

Begin with [the syllabus](syllabus.md), explore the [concept encyclopedia](concepts/index.md), or follow relationships in the [knowledge graph](graph.md). Use [interactive laboratories](tutorials/index.md) to test your understanding and [assessments](quizzes/index.md) to receive immediate feedback.

**Audience:** students with programming and introductory software-engineering experience. The explanations are aimed at advanced undergraduate study, with analytical extensions for postgraduate discussion. This is an editorial level assumption; university and formal course level were not specified in the supplied prompt.

## Learning path

'''+ '\n'.join(f'{c["id"]}. [{c["title"]}](lectures/lecture-{c["id"]:02}.md)' for c in CHAPTERS)+'''

## Your progress

<course-progress></course-progress>

Progress is stored only in this browser when local storage is available. It is not synchronized between devices and can be cleared by browser settings. No account is needed.

## How to study

Read one chapter, inspect its source references, predict an interactive result, and then run the experiment. Explain unexpected outcomes before attempting the quiz. Keep a maintenance journal linking each decision to its assumptions and evidence.

[Coverage and editorial notes](audit.md) document extraction limitations and qualifications. Original slide PDF files are deliberately excluded from this website and package.
''')
write('docs/syllabus.md','# Syllabus\n\nProf. Robertas Damaševičius · Software Evolution and Maintenance · English\n\n## Prerequisites\n\nProgramming in at least one language, basic testing, data structures, and introductory software engineering. No particular university affiliation or credit allocation is assumed.\n\n## Suggested 12-session sequence\n\n| Session | Topic | Practical work |\n|---|---|---|\n'+ '\n'.join(f'| {c["id"]} | [{c["title"]}](lectures/lecture-{c["id"]:02}.md) | {c["exercise"]} |' for c in CHAPTERS)+'\n\n## Assessment approach\n\nUse quizzes formatively. For assessed work, evaluate correctness, explicit assumptions, evidence, reproducibility, and treatment of limitations. Local browser completion is a study aid, not a secure gradebook.\n\n[Learning outcomes](learning-outcomes.md) · [Capstone](exercises/index.md)\n')
write('docs/learning-outcomes.md','# Learning outcomes\n\nBy completing the course, students should be able to:\n\n'+ '\n'.join(f'- Explain and apply {c["title"].lower()} to a documented maintenance decision.' for c in CHAPTERS)+'\n- Distinguish metric evidence from causal claims and context-dependent heuristics.\n- Produce a maintenance plan with impact analysis, validation, configuration records, and sustainability considerations.\n')
write('docs/exercises/index.md','# Practice and capstone\n\n## Chapter assignments\n\n'+ '\n'.join(f'- [Chapter {c["id"]} assignment](../lectures/lecture-{c["id"]:02}.md#practical-assignment): {c["exercise"]}' for c in CHAPTERS)+'''

## Capstone: maintain a small existing system

Choose a repository you are authorized to modify. Record its initial revision and build instructions. Identify a maintenance need, classify it, map affected dependencies, and establish a behavioral baseline. Propose alternatives, estimate uncertainty, make a small reviewable change, and provide validation evidence. Include a release manifest, residual risks, and a sustainability reflection.

### Rubric

| Criterion | Weight |
|---|---:|
| Problem definition and evidence | 20% |
| Impact analysis and alternatives | 20% |
| Implementation and behavior preservation | 25% |
| Verification and reproducibility | 20% |
| Critical reflection and communication | 15% |

This rubric is a suggested teaching addition, not an official university assessment policy.

## Python practice

[Download the executable metric examples](../notebooks/metrics.py). Run with `python metrics.py`; no additional packages are needed. Modify one assumption and explain the resulting change. Browser labs compute equivalent examples using JavaScript without a backend.
''')
write('docs/quizzes/index.md','# Self-assessment\n\nEach chapter has a multiple-choice check with explanations. These checks are formative and allow repeated attempts.\n\n'+ '\n'.join(f'## {c["id"]}. {c["title"]}\n\n<course-quiz chapter="{c["id"]}"></course-quiz>\n' for c in CHAPTERS)+'''\n## Numerical reasoning

<numeric-check></numeric-check>

## Match maintenance purposes

<matching-check></matching-check>

## True or false

<true-false-check></true-false-check>
''')
write('docs/animations/index.md','# Animation gallery\n\nSilent, user-controlled demonstrations. Every laboratory supports step, play, pause, replay, and reset. Parameters affect computed outputs; process stages are teaching models rather than execution of a production workflow.\n\n'+ '\n'.join(f'- [{lab.title()} demonstration](../tutorials/{lab}.md)' for lab in sorted({c['lab'] for c in CHAPTERS})))
# source audit
short=[s for s in slides if s['review']]
write('docs/audit.md','# Coverage and editorial review\n\n## Extraction inventory\n\nAll 12 lectures and all 529 pages have a slide-level text/image entry. Native extraction and Tesseract OCR were compared per page. OCR is not a verified transcript. Representative diagrams from every lecture were visually inspected; all pages have not been manually proofread.\n\n| Lecture | Pages | OCR-selected pages | Sparse pages |\n|---|---:|---:|---:|\n'+ '\n'.join(f'| [{c["id"]}. {c["title"]}](sources/lecture-{c["id"]:02}.md) | {sum(s["lecture"]==c["id"] for s in slides)} | {sum(s["lecture"]==c["id"] and s["method"]=="ocr" for s in slides)} | {sum(s["lecture"]==c["id"] and s["review"] for s in slides)} |' for c in CHAPTERS)+'\n\n## Sparse-text review queue\n\n'+ '\n'.join(f'- [Lecture {s["lecture"]}, slide {s["slide"]}](sources/lecture-{s["lecture"]:02}.md#slide-{s["slide"]}) — inspect the retained visual; the page may be a title, question, or image-only content.' for s in short)+'''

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
''')
write('docs/references.md','''# References and provenance

## Supplied teaching materials

Prof. Robertas Damaševičius, lectures 1–12, supplied 2025/2026 editions. Each chapter provides slide-level links. Filenames, page counts, and SHA-256 hashes appear in `metadata/sources.json`. Original PDFs are excluded. Existing source attributions are preserved in slide images and extracted text; OCR URLs are not automatically verified.

## Academic and technical references

These entries support definitions and further study. They are not claims that every slide was independently validated. Full papers are not bundled.

1. Chidamber, S. R., and Kemerer, C. F. (1994). A Metrics Suite for Object Oriented Design. *IEEE Transactions on Software Engineering*, 20(6), 476–493. [Author-hosted paper](https://sites.pitt.edu/~ckemerer/CK%20research%20papers/MetricForOOD_ChidamberKemerer94.pdf). Relevant to Chapter 5.
2. Lehman, M. M. (1980). Programs, Life Cycles, and Laws of Software Evolution. *Proceedings of the IEEE*, 68(9). [Publisher record](https://ieeexplore.ieee.org/abstract/document/1456074/). Foundational background for Chapter 3; the complete eight-law formulation developed over time.
3. Maalej, W., Tiarks, R., Roehm, T., and Koschke, R. (2014). On the Comprehension of Program Comprehension. *ACM Transactions on Software Engineering and Methodology*, 23(4). [DOI](https://doi.org/10.1145/2622669). Cited in lecture 10, slide 6; retained as source-provided further reading.
4. Fowler, M. *Catalog of Refactorings*, supporting *Refactoring*, second edition. [Author’s catalog](https://refactoring.com/catalog/). Further reading for Chapters 6–7; transformation descriptions are not formal proofs of behavior preservation.
5. Microsoft. [Maintainability index range and meaning](https://learn.microsoft.com/en-us/visualstudio/code-quality/code-metrics-maintainability-index-range-and-meaning). Clarifies formula variants for Chapter 5.
6. Green Software Foundation. [Software Carbon Intensity specification](https://sci.greensoftware.foundation/). Supports the added SCI example in Chapter 12. State the version and boundaries for any real assessment.

## Website maintenance documentation

- [Material for MkDocs: creating a site](https://squidfunk.github.io/mkdocs-material/creating-your-site/)
- [GitHub: upload Pages artifact](https://github.com/actions/upload-pages-artifact)
- [GitHub: deploy Pages](https://github.com/actions/deploy-pages)

External reference pages were consulted on 27 December 2026 where accessible. Historical statistics and vendor examples in the lecture slides were not independently replicated.
''')
write('metadata/bibliography.bib','''@article{Chidamber1994,
 author={Chidamber, Shyam R. and Kemerer, Chris F.},
 title={A Metrics Suite for Object Oriented Design},
 journal={IEEE Transactions on Software Engineering}, year={1994}, volume={20}, number={6}, pages={476--493},
 url={https://sites.pitt.edu/~ckemerer/CK%20research%20papers/MetricForOOD_ChidamberKemerer94.pdf}
}
@article{Lehman1980,
 author={Lehman, Meir M.}, title={Programs, Life Cycles, and Laws of Software Evolution},
 journal={Proceedings of the IEEE}, year={1980}, volume={68}, number={9},
 url={https://ieeexplore.ieee.org/abstract/document/1456074/}
}
@article{Maalej2014,
 author={Maalej, Walid and Tiarks, Rebecca and Roehm, Tobias and Koschke, Rainer},
 title={On the Comprehension of Program Comprehension},
 journal={ACM Transactions on Software Engineering and Methodology}, year={2014}, volume={23}, number={4}, doi={10.1145/2622669}
}
@misc{GSFSCI, author={{Green Software Foundation}}, title={Software Carbon Intensity Specification}, url={https://sci.greensoftware.foundation/}, note={Accessed 2026-12-27}}
''')
# data for assessments
quiz=[]
distractors=json.loads((R/'scripts/quiz_distractors.json').read_text())
for c in CHAPTERS:
 quiz.append({'chapter':c['id'],'question':c['question'],'correct':c['answer'],'options':[c['answer'], *distractors[c['id']-1]],'explanation':c['answer']+' Review the chapter example and state your assumptions.'})
write('docs/assets/quizzes.json',json.dumps(quiz,ensure_ascii=False))
# site configuration
nav=[{'Start here':'index.md'},{'Course':[{'Syllabus':'syllabus.md'},{'Learning outcomes':'learning-outcomes.md'}]},{'Chapters':[{f'{c["id"]:02} {c["title"]}':f'lectures/lecture-{c["id"]:02}.md'} for c in CHAPTERS]},{'Concepts':[{'Index':'concepts/index.md'},{'Knowledge graph':'graph.md'}]+[{i['label']:f'concepts/{i["id"]}.md'} for i in registry]},{'Practice':[{'Laboratories':[{'Overview':'tutorials/index.md'}]+[{k.title():f'tutorials/{k}.md'} for k in ['debt','migration','evolution','availability','coupling','refactoring','process','slice','review','carbon']]},{'Animations':'animations/index.md'},{'Exercises':'exercises/index.md'},{'Quizzes':'quizzes/index.md'}]},{'Sources':[{'Editorial audit':'audit.md'},{'References':'references.md'}]+[{f'Lecture {c["id"]}':f'sources/lecture-{c["id"]:02}.md'} for c in CHAPTERS]}]
config={'site_name':'Software Evolution & Maintenance','site_description':'An interactive course textbook by Prof. Robertas Damaševičius','site_url':'https://damarobe.github.io/software-maintenance-wiki/','repo_url':'https://github.com/damarobe/software-maintenance-wiki','edit_uri':'edit/main/docs/','theme':{'name':'material','font':False,'palette':[{'scheme':'default','primary':'indigo','accent':'teal','toggle':{'icon':'material/weather-night','name':'Switch to dark theme'}},{'scheme':'slate','primary':'indigo','accent':'teal','toggle':{'icon':'material/weather-sunny','name':'Switch to light theme'}}],'features':['navigation.tabs','navigation.sections','navigation.top','navigation.footer','search.suggest','search.highlight','content.code.copy']},'plugins':['search','autorefs'],'markdown_extensions':['admonition','attr_list','md_in_html','tables','pymdownx.details','pymdownx.superfences',{'pymdownx.arithmatex':{'generic':True}},'toc'],'extra_css':['assets/css/course.css'],'extra_javascript':['assets/js/course.js','assets/js/math.js','https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js','https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js','assets/js/diagrams.js'],'nav':nav}
write('mkdocs.yml',yaml.safe_dump(config,allow_unicode=True,sort_keys=False))
write('requirements.txt','mkdocs==1.6.1\nmkdocs-material==9.8.3\nmkdocs-autorefs==1.4.5\npymdown-extensions==14.0.1\n')
write('requirements-conversion.txt','-r requirements.txt\nPyMuPDF==1.26.6\nPillow==13.0.0\n')
write('docs/assets/js/math.js',r'window.MathJax={tex:{inlineMath:[["\\(","\\)"]],displayMath:[["\\[","\\]"]]},options:{processHtmlClass:"arithmatex",ignoreHtmlClass:".*"}};')
write('docs/assets/js/diagrams.js','document.addEventListener("DOMContentLoaded",()=>{if(window.mermaid){document.querySelectorAll("code.language-mermaid").forEach(el=>{const box=document.createElement("div");box.className="mermaid";box.textContent=el.textContent;el.parentElement.replaceWith(box)});mermaid.initialize({startOnLoad:false,securityLevel:"strict"});mermaid.run();}});')
write('docs/assets/css/course.css','''
:root {--course-accent:#007e80}.md-typeset{font-size:.82rem;line-height:1.75}.md-header{box-shadow:none}.md-typeset h1{font-weight:750;letter-spacing:-.03em}.md-typeset h2{font-weight:650}.hero{background:#10263d;color:#eef8fc;border-radius:20px;padding:2.5rem;margin:1.5rem 0}.hero h2{color:#fff;font-size:2rem;line-height:1.2;margin:.5rem 0}.eyebrow{font-size:.65rem;letter-spacing:.13em;font-weight:700;color:#208c92}.hero .eyebrow{color:#7ee1d2}.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.stat-grid>div{background:var(--md-code-bg-color);border-radius:12px;padding:1rem;font-size:.7rem}.stat-grid strong{display:block;font-size:1.7rem;color:var(--course-accent)}.slide-transcript{white-space:pre-wrap;overflow-wrap:anywhere;font-family:inherit;font-size:.72rem;background:var(--md-code-bg-color);padding:1rem;border-radius:8px}figure{margin:1.3rem 0}figcaption{font-size:.7rem;opacity:.8}maintenance-lab,course-quiz,course-progress,course-graph,numeric-check,matching-check,true-false-check{display:block;margin:1.2rem 0} .lab,.quiz,.progress-box,.graph-box{padding:1.25rem;border:1px solid var(--md-default-fg-color--lightest);border-radius:14px;background:var(--md-code-bg-color)}.lab-controls{display:flex;flex-wrap:wrap;gap:12px}.lab label{display:flex;flex-direction:column;min-width:135px;font-size:.7rem}.lab input,.graph-box input,.quiz input,.quiz select,.graph-box select{font:inherit;padding:.45rem;border:1px solid #81909a;border-radius:6px;color:var(--md-default-fg-color);background:var(--md-default-bg-color);max-width:100%}.lab button,.quiz button,.progress-box button{font:inherit;border:1px solid #007e80;background:#007477;color:white;border-radius:6px;padding:.4rem .8rem;margin:.5rem .3rem .3rem 0;cursor:pointer}.lab button:hover,.quiz button:hover{background:#005e60}.lab svg{width:100%;height:auto;max-height:270px;border:1px solid var(--md-default-fg-color--lightest);background:var(--md-default-bg-color);margin-top:1rem}.lab-output{font-weight:650;min-height:3em}.lab-status{font-size:.72rem}.quiz fieldset{border:0;padding:0}.quiz label{display:block;padding:.4rem 0}.quiz input[type=radio]{margin-right:.5rem}.quiz legend{font-weight:650}.feedback{min-height:1.6em}.graph-box svg{width:100%;background:var(--md-default-bg-color);border-radius:8px}.graph-box text{fill:var(--md-default-fg-color);font-family:inherit}.graph-box a circle{fill:#208c92}.graph-box a:hover circle{fill:#d28a2f}.graph-box a:focus circle{stroke:#d28a2f;stroke-width:5}.graph-list{max-height:24rem;overflow:auto}button:focus-visible,input:focus-visible,select:focus-visible,a:focus-visible{outline:3px solid #d28a2f;outline-offset:3px}.progress-box progress{width:100%;height:1rem}pre{overflow:auto}.review-code{white-space:pre-wrap}@media(max-width:600px){.hero{padding:1.4rem}.hero h2{font-size:1.5rem}.stat-grid{grid-template-columns:repeat(2,1fr)}.lab,.quiz,.graph-box{padding:.8rem}.lab-controls label{width:100%}}
''')
write('docs/notebooks/metrics.py','''"""Teaching examples; no external dependencies. Inputs use stated units."""
import math

def availability(uptime, downtime):
    if uptime < 0 or downtime < 0 or uptime + downtime == 0:
        raise ValueError("Durations must be nonnegative with positive total")
    return uptime / (uptime + downtime)

def instability(incoming, outgoing):
    if incoming < 0 or outgoing < 0:
        raise ValueError("Counts must be nonnegative")
    return outgoing / (incoming + outgoing) if incoming + outgoing else None

def carbon_intensity(energy_kwh, grid_g_per_kwh, embodied_g, units):
    if min(energy_kwh, grid_g_per_kwh, embodied_g) < 0 or units <= 0:
        raise ValueError("Nonnegative emissions and positive functional units required")
    return (energy_kwh * grid_g_per_kwh + embodied_g) / units

if __name__ == "__main__":
    print("Availability:", availability(99, 1))
    print("Instability:", instability(8, 2))
    print("SCI gCO2e/transaction:", carbon_intensity(2, 300, 100, 1000))
''')
print('Created',len(CHAPTERS),'chapters,',len(registry),'concepts')
