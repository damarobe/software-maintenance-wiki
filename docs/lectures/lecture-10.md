# 10 · Program understanding and software visualization

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 10</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain building a mental model and apply the distinction to a maintenance decision.
- Explain top-down, bottom-up, and opportunistic reasoning and apply the distinction to a maintenance decision.
- Explain reading strategies and analysis tools and apply the distinction to a maintenance decision.
- Explain visual representations as reasoning aids and apply the distinction to a maintenance decision.
- Explain cognitive models, beacons, and discourse and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 2: Legacy systems and modernization](lecture-02.md) · [Chapter 4: Software quality evaluation and metrics](lecture-04.md) · [Chapter 9: Configuration management and version control](lecture-09.md)

**Concepts:** [program understanding](../concepts/program-understanding.md) · [mental model](../concepts/mental-model.md) · [program slicing](../concepts/program-slicing.md)

## Building a mental model {#l10-section-1}

Program understanding is the construction of a useful mental model of what a system does and how it does it. Static elements include modules, types, declarations, and relationships. Dynamic elements include control flow, data flow, state changes, and sequences of interactions. Plans connect recognizable code structures to intended operations.

Understanding is task-dependent. Locating a validation rule requires different evidence from investigating a concurrency failure. A complete mental copy of a large system is neither feasible nor necessary. Begin with a concrete question and refine the model until it supports a justified change or explanation.

*Source basis: [slide 1](../sources/lecture-10.md#slide-1), [slide 2](../sources/lecture-10.md#slide-2), [slide 3](../sources/lecture-10.md#slide-3), [slide 4](../sources/lecture-10.md#slide-4), [slide 6](../sources/lecture-10.md#slide-6), [slide 7](../sources/lecture-10.md#slide-7), [slide 8](../sources/lecture-10.md#slide-8), [slide 9](../sources/lecture-10.md#slide-9).*

## Top-down, bottom-up, and opportunistic reasoning {#l10-section-2}

Top-down comprehension begins with hypotheses about goals and architecture and tests them against code. Bottom-up comprehension groups observed statements into meaningful operations and higher-level abstractions. In practice, maintainers switch between these modes as evidence confirms or contradicts expectations.

Domain knowledge can accelerate understanding but can also create false assumptions. A function named “validate” may mutate state or perform I/O. Treat names and comments as hypotheses to verify. Track uncertainty explicitly: note which behavior is observed, which is inferred, and which remains unknown. This is especially important when reconstructing undocumented business rules.

*Source basis: [slide 4](../sources/lecture-10.md#slide-4), [slide 10](../sources/lecture-10.md#slide-10), [slide 11](../sources/lecture-10.md#slide-11), [slide 12](../sources/lecture-10.md#slide-12), [slide 15](../sources/lecture-10.md#slide-15), [slide 22](../sources/lecture-10.md#slide-22), [slide 24](../sources/lecture-10.md#slide-24), [slide 25](../sources/lecture-10.md#slide-25).*

## Reading strategies and analysis tools {#l10-section-3}

The lecture contrasts abstraction-based, checklist-based, defect-based, and perspective-based reading. Abstraction-based reading traces important concepts across the system. Checklists target recurring concerns. Defect-based scenarios focus attention on known failure classes. Perspective-based reading examines an artifact as a tester, designer, or user would.

Static dependencies show possible relationships; runtime traces show observed relationships for particular executions. A backward slice identifies statements potentially influencing a selected value at a program point, while a forward slice follows potential consequences. Static slices may overapproximate; dynamic slices are limited to observed runs. Neither establishes that unobserved behavior is irrelevant.

*Source basis: [slide 3](../sources/lecture-10.md#slide-3), [slide 7](../sources/lecture-10.md#slide-7), [slide 9](../sources/lecture-10.md#slide-9), [slide 19](../sources/lecture-10.md#slide-19), [slide 20](../sources/lecture-10.md#slide-20), [slide 21](../sources/lecture-10.md#slide-21), [slide 22](../sources/lecture-10.md#slide-22), [slide 23](../sources/lecture-10.md#slide-23).*

## Visual representations as reasoning aids {#l10-section-4}

Call graphs, dependency diagrams, state machines, and data-flow views externalize relationships that are difficult to retain mentally. A useful diagram has an explicit question and consistent semantics. A large graph with many crossings can be less informative than a focused view of the affected subsystem.

Layout should group related elements, reduce unnecessary crossings, and distinguish direction and state clearly. A state diagram supports reasoning about valid transitions, but only if transitions and guards match the implementation. Keep diagrams linked to evidence and update them when changes invalidate their assumptions. Visual polish is not a substitute for semantic accuracy.

*Source basis: [slide 3](../sources/lecture-10.md#slide-3), [slide 17](../sources/lecture-10.md#slide-17), [slide 18](../sources/lecture-10.md#slide-18), [slide 21](../sources/lecture-10.md#slide-21), [slide 39](../sources/lecture-10.md#slide-39), [slide 40](../sources/lecture-10.md#slide-40).*

## Cognitive models, beacons, and discourse {#l10-section-5}

Beacons are recognizable cues such as meaningful names, familiar control structures, and informative comments. Programming discourse comprises conventions that allow readers to infer how familiar plans are combined. Cues accelerate comprehension only when they are trustworthy. Chunking groups low-level statements into a meaningful operation; cross-indexing connects code structure with the domain role it serves.

The lecture compares Letovsky’s specification, implementation, and annotation layers; Shneiderman and Mayer’s syntactic and semantic knowledge; Brooks’s hypothesis-and-beacon reasoning; Soloway’s plans and discourse; Pennington’s program and situation models; and von Mayrhauser and Vans’s integrated, opportunistic account. Schulte’s block model examines structure and function at atoms, blocks, relations, and macrostructure. These are complementary research perspectives, not an algorithm that every programmer follows identically. Use them to explain observed strategies and design learning tasks, while checking original publications before making detailed historical or empirical claims.

*Source basis: [slide 15](../sources/lecture-10.md#slide-15), [slide 16](../sources/lecture-10.md#slide-16), [slide 21](../sources/lecture-10.md#slide-21), [slide 24](../sources/lecture-10.md#slide-24), [slide 25](../sources/lecture-10.md#slide-25), [slide 26](../sources/lecture-10.md#slide-26), [slide 27](../sources/lecture-10.md#slide-27), [slide 28](../sources/lecture-10.md#slide-28).*

## Worked example — added teaching material

To explain why an order total is wrong, start at the displayed value and trace its dependencies backward: formatting, rounding, discount selection, subtotal, and input quantities. Then run a boundary case to check the inferred path. The investigation narrows the system rather than reading every file sequentially.

## Source figure {#fig-10-1}

<figure><img src="../../assets/slides/L10-020.webp" loading="lazy" alt="Lecture 10, slide 20: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 10.1. Supplied lecture 10, slide 20. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-10.md#slide-20).

## Interactive investigation

[Open the slice tutorial](../tutorials/slice.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="slice"></maintenance-lab>

## Common mistakes and limitations

Do not treat a diagram generated from names alone as proof of the implemented runtime behavior.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate program understanding to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Can a runtime trace prove that a function is never called?

??? success "Discuss the answer"
    No. It only shows whether the function was called in the observed executions.

<course-quiz chapter="10"></course-quiz>

## Practical assignment

Draw a dependency graph for a small price calculation. Select the output as a slicing criterion and identify relevant statements. Explain what changes when the criterion is only the formatted currency label.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 2: Legacy systems and modernization](lecture-02.md)
- [Chapter 4: Software quality evaluation and metrics](lecture-04.md)
- [Chapter 9: Configuration management and version control](lecture-09.md)
- [Chapter 11: Software reviews and inspections](lecture-11.md)

## Further reading and source record

[Academic references](../references.md) · [All 42 source slides, text and figures](../sources/lecture-10.md) · [Editorial review notes](../audit.md)

<course-progress chapter="10"></course-progress>
