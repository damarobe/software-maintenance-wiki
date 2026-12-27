# Syllabus

Prof. Robertas Damaševičius · Software Evolution and Maintenance · English

## Prerequisites

Programming in at least one language, basic testing, data structures, and introductory software engineering. No particular university affiliation or credit allocation is assumed.

## Suggested 12-session sequence

| Session | Topic | Practical work |
|---|---|---|
| 1 | [Technical debt and software maintenance](lectures/lecture-01.md) | Create a debt register for a familiar project with five entries. Estimate principal, frequency of change, uncertainty, and risk. Explain which entry should be addressed first and why. |
| 2 | [Legacy systems and modernization](lectures/lecture-02.md) | Prepare a modernization decision record comparing an upgrade, wrapper, and replacement. Include business value, operational disruption, data validation, rollback feasibility, and one uncertainty that could change the decision. |
| 3 | [Software evolution and Lehman’s laws](lectures/lecture-03.md) | Select ten releases of a repository and design an evolution study. Specify metrics, renaming rules, generated-code exclusions, and threats to validity before collecting data. |
| 4 | [Software quality evaluation and metrics](lectures/lecture-04.md) | Draw a control-flow graph for a function with two sequential if statements. Count nodes and edges, compute complexity, and propose tests. Explain why branch coverage alone may miss interactions. |
| 5 | [Object- and service-oriented metrics](lectures/lecture-05.md) | Measure two packages using a documented dependency definition. Explain their I, A, and D values alongside one concrete change scenario. Avoid ranking them solely by D. |
| 6 | [Code smells and refactoring](lectures/lecture-06.md) | Refactor the tutorial’s discount function while retaining behavior for negative, zero, threshold, and large inputs. State which inputs are valid and distinguish specification changes from refactoring. |
| 7 | [Anti-patterns and structural recovery](lectures/lecture-07.md) | Write an anti-pattern report for a fictional order system: context, symptoms, root forces, consequences, staged recovery, and validation evidence. |
| 8 | [Maintenance processes and lifecycle models](lectures/lecture-08.md) | Create a maintenance workflow with an emergency branch and a normal branch. Specify entry and exit evidence for impact analysis, verification, and release. |
| 9 | [Configuration management and version control](lectures/lecture-09.md) | Design a release manifest containing source revision, dependency lock, build environment, test evidence, artifact identity, and release notes. Explain who updates each field. |
| 10 | [Program understanding and software visualization](lectures/lecture-10.md) | Draw a dependency graph for a small price calculation. Select the output as a slicing criterion and identify relevant statements. Explain what changes when the criterion is only the formatted currency label. |
| 11 | [Software reviews and inspections](lectures/lecture-11.md) | Review the tutorial example using a checklist for boundary values, side effects, and naming. Record findings with severity, evidence, and a suggested verification step. |
| 12 | [Sustainability in software maintenance](lectures/lecture-12.md) | Compare maintaining an existing service with replacing it. Define a functional unit, assessment period, energy assumptions, migration effort, hardware allocation, and effects on maintainers. Identify uncertainties that could reverse the ranking. |

## Assessment approach

Use quizzes formatively. For assessed work, evaluate correctness, explicit assumptions, evidence, reproducibility, and treatment of limitations. Local browser completion is a study aid, not a secure gradebook.

[Learning outcomes](learning-outcomes.md) · [Capstone](exercises/index.md)
