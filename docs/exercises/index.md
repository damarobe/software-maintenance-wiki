# Practice and capstone

## Chapter assignments

- [Chapter 1 assignment](../lectures/lecture-01.md#practical-assignment): Create a debt register for a familiar project with five entries. Estimate principal, frequency of change, uncertainty, and risk. Explain which entry should be addressed first and why.
- [Chapter 2 assignment](../lectures/lecture-02.md#practical-assignment): Prepare a modernization decision record comparing an upgrade, wrapper, and replacement. Include business value, operational disruption, data validation, rollback feasibility, and one uncertainty that could change the decision.
- [Chapter 3 assignment](../lectures/lecture-03.md#practical-assignment): Select ten releases of a repository and design an evolution study. Specify metrics, renaming rules, generated-code exclusions, and threats to validity before collecting data.
- [Chapter 4 assignment](../lectures/lecture-04.md#practical-assignment): Draw a control-flow graph for a function with two sequential if statements. Count nodes and edges, compute complexity, and propose tests. Explain why branch coverage alone may miss interactions.
- [Chapter 5 assignment](../lectures/lecture-05.md#practical-assignment): Measure two packages using a documented dependency definition. Explain their I, A, and D values alongside one concrete change scenario. Avoid ranking them solely by D.
- [Chapter 6 assignment](../lectures/lecture-06.md#practical-assignment): Refactor the tutorial’s discount function while retaining behavior for negative, zero, threshold, and large inputs. State which inputs are valid and distinguish specification changes from refactoring.
- [Chapter 7 assignment](../lectures/lecture-07.md#practical-assignment): Write an anti-pattern report for a fictional order system: context, symptoms, root forces, consequences, staged recovery, and validation evidence.
- [Chapter 8 assignment](../lectures/lecture-08.md#practical-assignment): Create a maintenance workflow with an emergency branch and a normal branch. Specify entry and exit evidence for impact analysis, verification, and release.
- [Chapter 9 assignment](../lectures/lecture-09.md#practical-assignment): Design a release manifest containing source revision, dependency lock, build environment, test evidence, artifact identity, and release notes. Explain who updates each field.
- [Chapter 10 assignment](../lectures/lecture-10.md#practical-assignment): Draw a dependency graph for a small price calculation. Select the output as a slicing criterion and identify relevant statements. Explain what changes when the criterion is only the formatted currency label.
- [Chapter 11 assignment](../lectures/lecture-11.md#practical-assignment): Review the tutorial example using a checklist for boundary values, side effects, and naming. Record findings with severity, evidence, and a suggested verification step.
- [Chapter 12 assignment](../lectures/lecture-12.md#practical-assignment): Compare maintaining an existing service with replacing it. Define a functional unit, assessment period, energy assumptions, migration effort, hardware allocation, and effects on maintainers. Identify uncertainties that could reverse the ranking.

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
