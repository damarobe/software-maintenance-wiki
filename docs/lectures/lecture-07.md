# 07 · Anti-patterns and structural recovery

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 07</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain an anti-pattern includes a recovery path and apply the distinction to a maintenance decision.
- Explain blob, spaghetti, and disappearing structure and apply the distinction to a maintenance decision.
- Explain recovery through responsibility and hierarchy and apply the distinction to a maintenance decision.
- Explain organizational causes and decision records and apply the distinction to a maintenance decision.
- Explain additional architectural anti-patterns and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 2: Legacy systems and modernization](lecture-02.md) · [Chapter 6: Code smells and refactoring](lecture-06.md)

**Concepts:** [anti pattern](../concepts/anti-pattern.md) · [blob](../concepts/blob.md) · [spaghetti code](../concepts/spaghetti-code.md)

## An anti-pattern includes a recovery path {#l07-section-1}

An anti-pattern describes a recurring attractive response to a problem that produces harmful consequences, together with a route toward a better solution. It includes context and forces, not just an insulting name for code. A pattern’s suitability depends on the situation: the same structure can be a justified compromise in one setting and a recurring failure in another.

Distinguish a smell from an anti-pattern. A smell is a local cue for investigation. An anti-pattern connects symptoms to a recurring mechanism and consequences. The taxonomy extends beyond code into architecture and management. Recovery must address the force maintaining the problem, such as ownership boundaries or delivery incentives, rather than only rewriting syntax.

*Source basis: [slide 1](../sources/lecture-07.md#slide-1), [slide 2](../sources/lecture-07.md#slide-2), [slide 3](../sources/lecture-07.md#slide-3), [slide 4](../sources/lecture-07.md#slide-4), [slide 5](../sources/lecture-07.md#slide-5), [slide 6](../sources/lecture-07.md#slide-6), [slide 7](../sources/lecture-07.md#slide-7), [slide 8](../sources/lecture-07.md#slide-8).*

## Blob, spaghetti, and disappearing structure {#l07-section-2}

The Blob concentrates behavior in one dominant object while surrounding objects mainly hold data. Spaghetti code intertwines control flow and responsibilities so that local reasoning becomes difficult. Lava Flow preserves obsolete fragments because their purpose is uncertain. Poltergeists introduce short-lived classes that mostly pass control without meaningful responsibilities.

These descriptions guide investigation. For a Blob, identify coherent responsibilities and collaborators before extraction. For spaghetti code, establish behavior and introduce structured control flow incrementally. For Lava Flow, collect usage evidence and dependency information before deletion. For Poltergeists, consider transferring behavior to the objects that own it. Avoid replacing a known design defect with a speculative hierarchy.

*Source basis: [slide 15](../sources/lecture-07.md#slide-15), [slide 18](../sources/lecture-07.md#slide-18), [slide 22](../sources/lecture-07.md#slide-22), [slide 23](../sources/lecture-07.md#slide-23), [slide 24](../sources/lecture-07.md#slide-24), [slide 30](../sources/lecture-07.md#slide-30), [slide 31](../sources/lecture-07.md#slide-31), [slide 35](../sources/lecture-07.md#slide-35).*

## Recovery through responsibility and hierarchy {#l07-section-3}

Structural recovery can involve extracting classes, consolidating duplicated behavior, introducing an interface, or replacing inheritance with delegation. An intermediate superclass may collect genuinely shared behavior, but superficial duplication does not prove a stable abstraction. The expected reasons for change should guide the design.

Sequence recovery into small units. First establish a behavioral boundary and tests, then move one responsibility, adapt callers, and compare behavior. Changes to object identity, construction, or lifecycle deserve particular attention. Do not mix removal of obsolete features with behavior-preserving transformations without documenting which contract is intentionally changing.

*Source basis: [slide 1](../sources/lecture-07.md#slide-1), [slide 3](../sources/lecture-07.md#slide-3), [slide 4](../sources/lecture-07.md#slide-4), [slide 6](../sources/lecture-07.md#slide-6), [slide 7](../sources/lecture-07.md#slide-7), [slide 8](../sources/lecture-07.md#slide-8), [slide 9](../sources/lecture-07.md#slide-9), [slide 10](../sources/lecture-07.md#slide-10).*

## Organizational causes and decision records {#l07-section-4}

Repeated design failures often survive because responsibility and incentives remain unchanged. A team may keep extending a central object because no one owns the surrounding boundaries. A rushed replacement may recreate a Big Ball of Mud if requirements and interfaces remain unclear.

A recovery record should describe symptoms, contextual causes, affected stakeholders, alternatives, staged changes, and evidence of improvement. Measure success against a maintenance task—such as adding a payment method without modifying unrelated components—rather than the number of newly introduced classes. Technical cleanup and organizational learning are complementary.

*Source basis: [slide 2](../sources/lecture-07.md#slide-2), [slide 4](../sources/lecture-07.md#slide-4), [slide 5](../sources/lecture-07.md#slide-5), [slide 11](../sources/lecture-07.md#slide-11), [slide 13](../sources/lecture-07.md#slide-13), [slide 14](../sources/lecture-07.md#slide-14), [slide 17](../sources/lecture-07.md#slide-17), [slide 18](../sources/lecture-07.md#slide-18).*

## Additional architectural anti-patterns {#l07-section-5}

A Swiss Army Knife exposes too many unrelated capabilities through one interface, forcing clients to depend on a broad contract. Split interfaces by client need and coherent responsibility. A Golden Hammer applies a familiar technology to problems for which its assumptions are unsuitable; recovery begins by comparing alternatives against requirements rather than defending familiarity. Reinvent the Wheel duplicates available capability without a justified benefit, while indiscriminate reuse can import equally serious constraints.

A Stovepipe System accumulates isolated point-to-point integrations with incompatible assumptions. Shared interface conventions and clear component boundaries can reduce integration effort, but diagrams suggesting linear rather than quadratic integration are conceptual illustrations rather than guaranteed complexity bounds. Functional Decomposition becomes an OO anti-pattern when procedural responsibilities are disguised as classes without meaningful objects or encapsulation. Architecture mining recovers useful interfaces and responsibilities from existing systems before redesign.

*Source basis: [slide 15](../sources/lecture-07.md#slide-15), [slide 18](../sources/lecture-07.md#slide-18), [slide 25](../sources/lecture-07.md#slide-25), [slide 26](../sources/lecture-07.md#slide-26), [slide 27](../sources/lecture-07.md#slide-27), [slide 29](../sources/lecture-07.md#slide-29), [slide 32](../sources/lecture-07.md#slide-32), [slide 33](../sources/lecture-07.md#slide-33).*

## Worked example — added teaching material

An OrderManager validates customers, calculates prices, sends email, and persists records. Identify independent reasons for change, then extract pricing and notification behind explicit contracts. Keep transaction ownership visible; scattering database writes across new objects can make the design harder to reason about.

## Source figure {#fig-7-1}

<figure><img src="../../assets/slides/L07-042.webp" loading="lazy" alt="Lecture 7, slide 42: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 7.1. Supplied lecture 7, slide 42. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-07.md#slide-42).

## Interactive investigation

[Open the refactoring tutorial](../tutorials/refactoring.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="refactoring"></maintenance-lab>

## Common mistakes and limitations

Do not interpret every small forwarding object as a Poltergeist; an adapter can enforce a valuable architectural boundary.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate anti pattern to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Why is naming an anti-pattern insufficient to justify a rewrite?

??? success "Discuss the answer"
    The diagnosis needs context, consequences, and a feasible recovery plan. A label does not establish that replacement is safer or cheaper.

<course-quiz chapter="7"></course-quiz>

## Practical assignment

Write an anti-pattern report for a fictional order system: context, symptoms, root forces, consequences, staged recovery, and validation evidence.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 2: Legacy systems and modernization](lecture-02.md)
- [Chapter 6: Code smells and refactoring](lecture-06.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 45 source slides, text and figures](../sources/lecture-07.md) · [Editorial review notes](../audit.md)

<course-progress chapter="7"></course-progress>
