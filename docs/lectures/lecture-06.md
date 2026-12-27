# 06 · Code smells and refactoring

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 06</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain symptoms rather than verdicts and apply the distinction to a maintenance decision.
- Explain smell families and likely interventions and apply the distinction to a maintenance decision.
- Explain behavior preservation as an obligation and apply the distinction to a maintenance decision.
- Explain interfaces and sustained hygiene and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 1: Technical debt and software maintenance](lecture-01.md) · [Chapter 4: Software quality evaluation and metrics](lecture-04.md) · [Chapter 5: Object- and service-oriented metrics](lecture-05.md)

**Concepts:** [code smell](../concepts/code-smell.md) · [refactoring](../concepts/refactoring.md) · [feature envy](../concepts/feature-envy.md)

## Symptoms rather than verdicts {#l06-section-1}

A code smell is a visible symptom that warrants investigation of a possible design problem. A long method may mix responsibilities, but length alone does not establish that decomposition will help. Detection can combine metrics, rules, history, and learned models. False positives and missed problems remain possible.

Triage connects a symptom to an observed maintenance difficulty. Ask what changes repeatedly, which tests are hard to write, and where errors concentrate. The lecture explicitly includes options to refactor, defer, or reject a detection. A useful decision records the expected benefit and constraints rather than applying a tool’s suggested transformation automatically.

*Source basis: [slide 1](../sources/lecture-06.md#slide-1), [slide 2](../sources/lecture-06.md#slide-2), [slide 3](../sources/lecture-06.md#slide-3), [slide 4](../sources/lecture-06.md#slide-4), [slide 5](../sources/lecture-06.md#slide-5), [slide 7](../sources/lecture-06.md#slide-7), [slide 8](../sources/lecture-06.md#slide-8), [slide 10](../sources/lecture-06.md#slide-10).*

## Smell families and likely interventions {#l06-section-2}

Bloaters include long methods, large classes, long parameter lists, data clumps, and primitive obsession. They often motivate extracting coherent behavior or introducing domain objects. Object-orientation abusers include refused bequest and incompatible interfaces for similar roles. Replacing inheritance with delegation can help when substitutability does not hold.

Change preventers make local requests spread across the design. Divergent change means one unit changes for several different reasons; shotgun surgery means one reason forces edits across many units. Dispensables include dead code and redundant abstractions. Couplers include feature envy, inappropriate intimacy, and message chains. The same refactoring is not appropriate for every occurrence: a boundary may exist for deployment, security, or performance reasons.

*Source basis: [slide 10](../sources/lecture-06.md#slide-10), [slide 11](../sources/lecture-06.md#slide-11), [slide 17](../sources/lecture-06.md#slide-17), [slide 25](../sources/lecture-06.md#slide-25), [slide 28](../sources/lecture-06.md#slide-28), [slide 30](../sources/lecture-06.md#slide-30), [slide 31](../sources/lecture-06.md#slide-31).*

## Behavior preservation as an obligation {#l06-section-3}

Refactoring improves internal structure while preserving externally observable behavior within the intended contract. It is an engineering obligation supported by tests and reasoning, not an automatic guarantee attached to a transformation name. Side effects, exceptions, order of evaluation, aliasing, and timing can make apparently simple changes unsafe.

A disciplined loop establishes a baseline, chooses a small transformation, applies it, checks relevant behavior, and commits a reviewable change. Keep behavior changes distinct enough to inspect. Characterization tests are useful when the contract is poorly documented, but they can also preserve existing defects. A discovered defect needs an explicit decision rather than being silently “fixed” during restructuring.

*Source basis: [slide 9](../sources/lecture-06.md#slide-9), [slide 12](../sources/lecture-06.md#slide-12), [slide 14](../sources/lecture-06.md#slide-14), [slide 16](../sources/lecture-06.md#slide-16), [slide 21](../sources/lecture-06.md#slide-21), [slide 23](../sources/lecture-06.md#slide-23), [slide 29](../sources/lecture-06.md#slide-29), [slide 30](../sources/lecture-06.md#slide-30).*

## Interfaces and sustained hygiene {#l06-section-4}

Well-defined interfaces protect callers from implementation changes and clarify responsibilities. Moving a method toward the data it uses may reduce feature envy, but exposing previously private data can undo that benefit. An extracted class should represent a coherent responsibility rather than a convenient container for miscellaneous fields.

Refactoring is most valuable when it supports expected work. Review a proposed change using coupling, cohesion, readability, tests, and actual task difficulty. Avoid metrics gaming: splitting a method into many trivial helpers can lower local complexity while making navigation harder. Maintenance requires judgment about the overall comprehension burden.

*Source basis: [slide 28](../sources/lecture-06.md#slide-28), [slide 29](../sources/lecture-06.md#slide-29), [slide 30](../sources/lecture-06.md#slide-30), [slide 32](../sources/lecture-06.md#slide-32), [slide 33](../sources/lecture-06.md#slide-33).*

## Worked example — added teaching material

A price function calculates a subtotal, selects a discount, formats a receipt, and writes a file. Extract the discount decision into a pure function first. Compare outputs at boundary values before moving formatting or I/O. This separates a testable business rule without changing all responsibilities at once.

## Source figure {#fig-6-1}

<figure><img src="../../assets/slides/L06-021.webp" loading="lazy" alt="Lecture 6, slide 21: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 6.1. Supplied lecture 6, slide 21. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-06.md#slide-21).

## Interactive investigation

[Open the refactoring tutorial](../tutorials/refactoring.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="refactoring"></maintenance-lab>

## Common mistakes and limitations

Do not remove comments that explain intent, constraints, or external obligations merely because some comments compensate for unclear code.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate code smell to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Is a 35-line method automatically defective?

??? success "Discuss the answer"
    No. Length is a screening signal. Responsibilities, complexity, change history, and readability determine whether intervention is justified.

<course-quiz chapter="6"></course-quiz>

## Practical assignment

Refactor the tutorial’s discount function while retaining behavior for negative, zero, threshold, and large inputs. State which inputs are valid and distinguish specification changes from refactoring.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 1: Technical debt and software maintenance](lecture-01.md)
- [Chapter 4: Software quality evaluation and metrics](lecture-04.md)
- [Chapter 5: Object- and service-oriented metrics](lecture-05.md)
- [Chapter 7: Anti-patterns and structural recovery](lecture-07.md)
- [Chapter 10: Program understanding and software visualization](lecture-10.md)
- [Chapter 11: Software reviews and inspections](lecture-11.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 37 source slides, text and figures](../sources/lecture-06.md) · [Editorial review notes](../audit.md)

<course-progress chapter="6"></course-progress>
