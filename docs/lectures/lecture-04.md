# 04 · Software quality evaluation and metrics

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 04</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain from quality goals to measurements and apply the distinction to a maintenance decision.
- Explain reliability, availability, and repair and apply the distinction to a maintenance decision.
- Explain size and control-flow complexity and apply the distinction to a maintenance decision.
- Explain halstead metrics and interpretation and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 1: Technical debt and software maintenance](lecture-01.md)

**Concepts:** [quality model](../concepts/quality-model.md) · [cyclomatic complexity](../concepts/cyclomatic-complexity.md) · [halstead](../concepts/halstead.md) · [availability](../concepts/availability.md)

## From quality goals to measurements {#l04-section-1}

Quality is fitness for stated and implied needs. A quality characteristic such as maintainability is broader than any source-code metric. An operational measure must specify what is counted, the unit, the scope, and how observations are obtained. Product measures describe an artifact; process measures describe development and maintenance; project measures concern resources and delivery.

The source distinguishes internal attributes from externally visible quality. This relationship must be established rather than assumed. Coupling may help explain change effort, but effort also depends on expertise, tools, and task difficulty. A measurement program should start with a decision, then identify evidence useful for that decision. Avoid combining incomparable scales into a single score without normalization and justification.

*Source basis: [slide 1](../sources/lecture-04.md#slide-1), [slide 2](../sources/lecture-04.md#slide-2), [slide 3](../sources/lecture-04.md#slide-3), [slide 6](../sources/lecture-04.md#slide-6), [slide 7](../sources/lecture-04.md#slide-7), [slide 8](../sources/lecture-04.md#slide-8), [slide 9](../sources/lecture-04.md#slide-9), [slide 10](../sources/lecture-04.md#slide-10).*

## Reliability, availability, and repair {#l04-section-2}

Reliability concerns failure-free operation over an interval under stated conditions. Availability concerns readiness to provide service when required. Maintainability includes the ease and speed of restoring or modifying a system. A system can fail frequently yet have high availability if recovery is very rapid; conversely, rare failures can cause long outages.

For a simple alternating up/down renewal model, availability is mean uptime divided by mean uptime plus mean downtime. The lecture uses MTBF and MTTR notation. Define MTBF carefully because some conventions include repair time. Scheduled outages, degraded operation, and partial failures require an explicit service definition. “Five nines” has no useful meaning without the observation window and what counts as unavailable.

*Source basis: [slide 4](../sources/lecture-04.md#slide-4), [slide 5](../sources/lecture-04.md#slide-5), [slide 7](../sources/lecture-04.md#slide-7), [slide 8](../sources/lecture-04.md#slide-8), [slide 10](../sources/lecture-04.md#slide-10), [slide 11](../sources/lecture-04.md#slide-11), [slide 15](../sources/lecture-04.md#slide-15), [slide 16](../sources/lecture-04.md#slide-16).*

## Size and control-flow complexity {#l04-section-3}

LOC depends on language and counting conventions. Logical statements and physical lines differ, and generated code can dominate a count without representing equivalent maintenance effort. Function points measure functional size through a defined counting procedure rather than simply counting statements.

Cyclomatic complexity is the dimension of a control-flow graph’s cycle space under the usual entry/exit construction. For one connected routine it is E−N+2; more generally E−N+2P applies with P components under the corresponding convention. It can guide basis-path test design, but it does not count every feasible execution path. Loops may admit infinitely many executions, and some structural paths may be infeasible. A threshold such as ten is a review signal, not a proof of defectiveness.

*Source basis: [slide 10](../sources/lecture-04.md#slide-10), [slide 11](../sources/lecture-04.md#slide-11), [slide 12](../sources/lecture-04.md#slide-12), [slide 24](../sources/lecture-04.md#slide-24), [slide 25](../sources/lecture-04.md#slide-25), [slide 27](../sources/lecture-04.md#slide-27), [slide 28](../sources/lecture-04.md#slide-28), [slide 29](../sources/lecture-04.md#slide-29).*

## Halstead metrics and interpretation {#l04-section-4}

Halstead metrics classify tokens into operators and operands. With distinct counts n₁ and n₂ and total counts N₁ and N₂, vocabulary is n₁+n₂ and length is N₁+N₂. Volume is length multiplied by log₂ vocabulary. Difficulty commonly uses (n₁/2)(N₂/n₂), and effort is difficulty multiplied by volume.

Results depend on language and tokenization rules. A tool must declare how it treats function calls, punctuation, and repeated literals. These measures are structural proxies, not direct observations of human effort. Compare like with like, investigate outliers, and do not infer that decreasing a metric necessarily decreases defects. The lecture itself cautions that complexity–defect association can be confounded by size.

*Source basis: [slide 31](../sources/lecture-04.md#slide-31), [slide 32](../sources/lecture-04.md#slide-32).*

## Worked example — added teaching material

With mean uptime 99 hours and mean repair time 1 hour, model availability is 99/(99+1)=0.99. Reducing repair time to 0.1 hours raises it to approximately 0.998991 without changing failure frequency. This illustrates why recovery engineering and failure prevention are separate interventions.

### Equation 4.1 {#eq-4-1}

\[
A=\frac{U}{U+D},\quad v(G)=E-N+2P,\quad V=(N_1+N_2)\log_2(n_1+n_2)
\]

U and D are mean up/down durations; E, N, and P describe the control-flow graph. Halstead volume requires a positive vocabulary.

## Source figure {#fig-4-1}

<figure><img src="../../assets/slides/L04-028.webp" loading="lazy" alt="Lecture 4, slide 28: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 4.1. Supplied lecture 4, slide 28. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-04.md#slide-28).

## Interactive investigation

[Open the availability tutorial](../tutorials/availability.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="availability"></maintenance-lab>

## Common mistakes and limitations

Quality-standard editions differ. Historical ISO 9126 and ISO 25010 diagrams in the slides should retain their source context rather than be presented as an automatically current taxonomy.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate quality model to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Does cyclomatic complexity count all possible executions of a loop?

??? success "Discuss the answer"
    No. It characterizes independent structural paths; repeated loop iterations can create infinitely many executions.

<course-quiz chapter="4"></course-quiz>

## Practical assignment

Draw a control-flow graph for a function with two sequential if statements. Count nodes and edges, compute complexity, and propose tests. Explain why branch coverage alone may miss interactions.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 1: Technical debt and software maintenance](lecture-01.md)
- [Chapter 5: Object- and service-oriented metrics](lecture-05.md)
- [Chapter 6: Code smells and refactoring](lecture-06.md)
- [Chapter 11: Software reviews and inspections](lecture-11.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 33 source slides, text and figures](../sources/lecture-04.md) · [Editorial review notes](../audit.md)

<course-progress chapter="4"></course-progress>
