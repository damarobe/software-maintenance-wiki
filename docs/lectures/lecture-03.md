# 03 · Software evolution and Lehman’s laws

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 03</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain change, evolution, and program types and apply the distinction to a maintenance decision.
- Explain eight empirical laws and apply the distinction to a maintenance decision.
- Explain organizations, environments, and feedback and apply the distinction to a maintenance decision.
- Explain observing evolution without confusing proxies and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 1: Technical debt and software maintenance](lecture-01.md) · [Chapter 2: Legacy systems and modernization](lecture-02.md)

**Concepts:** [software evolution](../concepts/software-evolution.md) · [lehman laws](../concepts/lehman-laws.md) · [e type](../concepts/e-type.md)

## Change, evolution, and program types {#l03-section-1}

A change is an individual modification. Evolution is the sustained sequence of modifications through which software and its environment influence each other. Repository history provides observations of that process, but commit activity is not a direct measure of value or quality. Changes can represent repair, growth, restructuring, or mechanical formatting.

Lehman’s S–P–E distinction separates programs defined by a formal specification, programs addressing problems through approximate or practical solutions, and E-type systems embedded in real-world activity. The evolution laws principally concern E-type systems. A banking platform changes as financial practices and regulations change; a formally specified computation can have a much more stable correctness criterion.

*Source basis: [slide 3](../sources/lecture-03.md#slide-3), [slide 11](../sources/lecture-03.md#slide-11), [slide 12](../sources/lecture-03.md#slide-12), [slide 13](../sources/lecture-03.md#slide-13), [slide 14](../sources/lecture-03.md#slide-14), [slide 19](../sources/lecture-03.md#slide-19), [slide 20](../sources/lecture-03.md#slide-20), [slide 21](../sources/lecture-03.md#slide-21).*

## Eight empirical laws {#l03-section-2}

Continuing change states that an E-type system must adapt to remain useful. Increasing complexity states that complexity tends to grow unless work reduces it. Self-regulation concerns regularities in the evolution process. Conservation of organizational stability concerns the approximate stability of effective work rate. Conservation of familiarity limits the change a team can assimilate. Continuing growth reflects pressure for additional capability. Declining quality describes loss of perceived fitness without adaptation. Feedback system emphasizes the multiple interacting control loops.

These are empirical generalizations, not universal mathematical theorems. They help formulate questions about an observed system: is feature growth accompanied by complexity growth, is comprehension becoming a bottleneck, and what feedback changes the release process? A counterexample or a change in development organization requires contextual interpretation rather than hiding observations that do not fit.

*Source basis: [slide 1](../sources/lecture-03.md#slide-1), [slide 15](../sources/lecture-03.md#slide-15), [slide 16](../sources/lecture-03.md#slide-16), [slide 17](../sources/lecture-03.md#slide-17), [slide 18](../sources/lecture-03.md#slide-18), [slide 19](../sources/lecture-03.md#slide-19), [slide 20](../sources/lecture-03.md#slide-20), [slide 21](../sources/lecture-03.md#slide-21).*

## Organizations, environments, and feedback {#l03-section-3}

The lecture connects evolution with organizational structure, persistent adaptation, and uncertain requirements. Conway’s law directs attention to communication boundaries and system structure. The Red Queen analogy emphasizes that continuing work can be necessary merely to sustain relative fitness. Such relationships are useful explanatory lenses, but none licenses a deterministic prediction of architecture from an organization chart.

Evolution is influenced by customers, maintainers, tooling, competitors, dependencies, and operational incidents. A local optimization can increase global coordination cost. For example, splitting a service may reduce the size of one codebase while introducing cross-service release dependencies. Study the feedback loops and the unit of analysis before interpreting a trend.

*Source basis: [slide 33](../sources/lecture-03.md#slide-33), [slide 34](../sources/lecture-03.md#slide-34), [slide 35](../sources/lecture-03.md#slide-35), [slide 36](../sources/lecture-03.md#slide-36), [slide 43](../sources/lecture-03.md#slide-43).*

## Observing evolution without confusing proxies {#l03-section-4}

An evolution matrix arranges entities, metrics, and versions so that structural change can be examined over time. Treemaps reveal where size and churn concentrate; radar diagrams compare profiles after scale normalization; repository animations show activity and participation. Each representation exposes some relationships and obscures others.

Choose stable entity identifiers and handle renaming before computing longitudinal trends. Distinguish additions from deletions and generated code from maintained source. Avoid treating growing LOC as either automatic progress or automatic decay. Combine structural metrics with defects, change lead time, and qualitative knowledge. Historical visualizations from the slides are illustrations, not a dataset that can be reconstructed from their raster images.

*Source basis: [slide 38](../sources/lecture-03.md#slide-38), [slide 39](../sources/lecture-03.md#slide-39), [slide 40](../sources/lecture-03.md#slide-40), [slide 41](../sources/lecture-03.md#slide-41), [slide 42](../sources/lecture-03.md#slide-42), [slide 43](../sources/lecture-03.md#slide-43).*

## Worked example — added teaching material

Two releases add the same number of lines. One adds independent tests; the other adds conditionals to a central dispatcher. LOC growth alone cannot distinguish their maintenance consequences. Compare dependency changes, complexity, review findings, and incident outcomes.

### Equation 3.1 {#eq-3-1}

\[
x_{t+1}=\max(0,x_t+g-r)
\]

The tutorial uses this added toy recurrence: complexity x grows by g and is reduced by maintenance effort r each step. It illustrates a trade-off and does not fit or prove Lehman’s laws.

## Source figure {#fig-3-1}

<figure><img src="../../assets/slides/L03-023.webp" loading="lazy" alt="Lecture 3, slide 23: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 3.1. Supplied lecture 3, slide 23. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-03.md#slide-23).

## Interactive investigation

[Open the evolution tutorial](../tutorials/evolution.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="evolution"></maintenance-lab>

## Common mistakes and limitations

The slides’ Linux timeline labels should not be read as a claim that Linux began in 1994; that year refers to the 1.0-era baseline rather than its first public release.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate software evolution to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Would a linear complexity curve from a simulator validate the law of increasing complexity?

??? success "Discuss the answer"
    No. The curve follows the simulator’s assumptions. Empirical validation requires observations, operational definitions, and competing explanations.

<course-quiz chapter="3"></course-quiz>

## Practical assignment

Select ten releases of a repository and design an evolution study. Specify metrics, renaming rules, generated-code exclusions, and threats to validity before collecting data.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 1: Technical debt and software maintenance](lecture-01.md)
- [Chapter 2: Legacy systems and modernization](lecture-02.md)
- [Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 44 source slides, text and figures](../sources/lecture-03.md) · [Editorial review notes](../audit.md)

<course-progress chapter="3"></course-progress>
