# 02 · Legacy systems and modernization

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 02</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain legacy systems as sociotechnical assets and apply the distinction to a maintenance decision.
- Explain choosing a modernization strategy and apply the distinction to a maintenance decision.
- Explain wrapping and interface transformation and apply the distinction to a maintenance decision.
- Explain service transformation and transition evidence and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 1: Technical debt and software maintenance](lecture-01.md)

**Concepts:** [legacy system](../concepts/legacy-system.md) · [wrapping](../concepts/wrapping.md) · [migration](../concepts/migration.md)

## Legacy systems as sociotechnical assets {#l02-section-1}

A legacy system combines software, data, infrastructure, operating procedures, and organizational knowledge. Age alone is an inadequate criterion: an old system may remain dependable and valuable, while a recent system can already be difficult to change. Its business rules may be incompletely documented because they are embedded in code and work practices.

Replacement therefore changes more than a technical artifact. Data semantics, exceptions, staff expertise, integrations, and reporting obligations must survive. Assessment should separate business value from technical quality. High value with poor technical quality is a modernization candidate; low value with poor quality may justify retirement. These are decision dimensions, not an automatic procurement formula.

*Source basis: [slide 1](../sources/lecture-02.md#slide-1), [slide 3](../sources/lecture-02.md#slide-3), [slide 5](../sources/lecture-02.md#slide-5), [slide 7](../sources/lecture-02.md#slide-7), [slide 8](../sources/lecture-02.md#slide-8), [slide 9](../sources/lecture-02.md#slide-9), [slide 13](../sources/lecture-02.md#slide-13), [slide 14](../sources/lecture-02.md#slide-14).*

## Choosing a modernization strategy {#l02-section-2}

An upgrade changes versions of existing components. Migration moves software or data to another environment. Incremental improvement changes selected capabilities while retaining substantial parts of the system. Revolutionary modernization replaces a broad foundation at once; evolutionary modernization distributes change over time.

Each option has a different risk profile. A small version upgrade can trigger a large compatibility chain. A complete replacement can eliminate old constraints but lose obscure business behavior. Incremental approaches support learning and rollback, yet temporary coexistence adds integration cost. Document dependencies, acceptance criteria, data conversion rules, and the operational transition before choosing the implementation sequence.

*Source basis: [slide 30](../sources/lecture-02.md#slide-30), [slide 31](../sources/lecture-02.md#slide-31), [slide 32](../sources/lecture-02.md#slide-32), [slide 33](../sources/lecture-02.md#slide-33), [slide 34](../sources/lecture-02.md#slide-34), [slide 35](../sources/lecture-02.md#slide-35), [slide 36](../sources/lecture-02.md#slide-36), [slide 37](../sources/lecture-02.md#slide-37).*

## Wrapping and interface transformation {#l02-section-3}

A wrapper translates requests into the legacy system’s representation, invokes existing behavior, and translates responses. It provides a controlled interface without requiring an immediate rewrite. Database, system-service, application, and function wrappers operate at different boundaries. A forward wrapper lets new components use legacy data; a backward wrapper supports legacy components accessing a new data environment.

Screen scraping derives information from presentation output. It can provide a temporary integration where no stable interface exists, but layout changes and ambiguous display semantics make it fragile. A wrapper is useful only when its contract is explicit. Character encodings, error states, time zones, precision, and transaction boundaries require tests, not just successful demonstrations of normal input.

*Source basis: [slide 46](../sources/lecture-02.md#slide-46), [slide 47](../sources/lecture-02.md#slide-47), [slide 48](../sources/lecture-02.md#slide-48), [slide 49](../sources/lecture-02.md#slide-49), [slide 50](../sources/lecture-02.md#slide-50), [slide 51](../sources/lecture-02.md#slide-51), [slide 52](../sources/lecture-02.md#slide-52), [slide 53](../sources/lecture-02.md#slide-53).*

## Service transformation and transition evidence {#l02-section-4}

Servification exposes selected capabilities through service interfaces. Cloudification moves operation into cloud infrastructure; it does not automatically improve cohesion or remove architectural debt. Composition reorganizes useful capabilities into reusable units. The appropriate boundary follows a business responsibility and its data ownership rather than an arbitrary number of lines of code.

A transition plan starts with inventory and behavior discovery, then designs interfaces and data mappings, tests a representative slice, compares outputs, and moves traffic progressively when feasible. Reconciliation checks should compare counts, totals, identifiers, and domain invariants. Retaining a rollback plan is insufficient if changes to data make rollback impossible; restoration and replay behavior must be considered explicitly.

*Source basis: [slide 46](../sources/lecture-02.md#slide-46), [slide 55](../sources/lecture-02.md#slide-55), [slide 56](../sources/lecture-02.md#slide-56), [slide 57](../sources/lecture-02.md#slide-57), [slide 58](../sources/lecture-02.md#slide-58).*

## Worked example — added teaching material

Modernize a payroll calculation behind a wrapper. Preserve the legacy result as the reference for a controlled set of cases, including leap years, rounding, and corrections. Compare old and new results before switching callers. Differences need adjudication: the old implementation may contain defects, so behavioral equivalence is evidence rather than the sole definition of correctness.

### Equation 2.1 {#eq-2-1}

\[
C_{transition}=C_{implementation}+C_{coexistence}+C_{validation}+C_{training}
\]

This added cost decomposition is a planning checklist; it is not a calibrated prediction model.

## Source figure {#fig-2-1}

<figure><img src="../../assets/slides/L02-049.webp" loading="lazy" alt="Lecture 2, slide 49: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 2.1. Supplied lecture 2, slide 49. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-02.md#slide-49).

## Interactive investigation

[Open the migration tutorial](../tutorials/migration.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="migration"></maintenance-lab>

## Common mistakes and limitations

Do not use successful compilation as evidence of correct migration; data and operational behavior also need validation.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate legacy system to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Does moving a monolith to a cloud virtual machine necessarily remove its technical debt?

??? success "Discuss the answer"
    No. Hosting changes can leave internal dependencies, missing tests, and undocumented rules unchanged.

<course-quiz chapter="2"></course-quiz>

## Practical assignment

Prepare a modernization decision record comparing an upgrade, wrapper, and replacement. Include business value, operational disruption, data validation, rollback feasibility, and one uncertainty that could change the decision.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 1: Technical debt and software maintenance](lecture-01.md)
- [Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)
- [Chapter 10: Program understanding and software visualization](lecture-10.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 67 source slides, text and figures](../sources/lecture-02.md) · [Editorial review notes](../audit.md)

<course-progress chapter="2"></course-progress>
