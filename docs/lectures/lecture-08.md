# 08 · Maintenance processes and lifecycle models

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 08</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain a process makes change accountable and apply the distinction to a maintenance decision.
- Explain quick fixes and iterative enhancement and apply the distinction to a maintenance decision.
- Explain development models and verification alignment and apply the distinction to a maintenance decision.
- Explain evolution, servicing, and retirement and apply the distinction to a maintenance decision.
- Explain named maintenance models and prototype choices and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 1: Technical debt and software maintenance](lecture-01.md) · [Chapter 2: Legacy systems and modernization](lecture-02.md) · [Chapter 3: Software evolution and Lehman’s laws](lecture-03.md)

**Concepts:** [maintenance process](../concepts/maintenance-process.md) · [staged model](../concepts/staged-model.md) · [impact analysis](../concepts/impact-analysis.md)

## A process makes change accountable {#l08-section-1}

A maintenance process converts a reported need into a controlled, evaluated change. Its activities include intake, classification, investigation, impact analysis, planning, implementation, verification, release, and follow-up. Roles and evidence matter as much as the order of steps. A process description should identify who can approve a change and what establishes completion.

Different models emphasize different constraints. A small correction may follow a compact loop; a broad migration needs extensive analysis and transition planning. Emergency handling still requires traceability and later reconciliation. The fastest local patch can create long-term cost if it bypasses configuration records and regression evidence.

*Source basis: [slide 2](../sources/lecture-08.md#slide-2), [slide 3](../sources/lecture-08.md#slide-3), [slide 4](../sources/lecture-08.md#slide-4), [slide 5](../sources/lecture-08.md#slide-5), [slide 6](../sources/lecture-08.md#slide-6), [slide 7](../sources/lecture-08.md#slide-7), [slide 8](../sources/lecture-08.md#slide-8), [slide 9](../sources/lecture-08.md#slide-9).*

## Quick fixes and iterative enhancement {#l08-section-2}

A quick-fix approach applies a small change directly to address an immediate problem. Its attraction is speed, but repeated unstructured patches can weaken architecture and documentation. Iterative enhancement treats each change as a small development cycle with analysis, design, implementation, and validation. Reuse-oriented approaches search for existing components that can satisfy the new need.

The choice depends on urgency, uncertainty, and the affected system. A reuse decision must consider compatibility and future dependency management. A process model is not a promise of quality: omitted analysis and weak tests can undermine even a carefully named method. Record the assumptions and residual risk when an accelerated path is necessary.

*Source basis: [slide 3](../sources/lecture-08.md#slide-3), [slide 10](../sources/lecture-08.md#slide-10), [slide 14](../sources/lecture-08.md#slide-14), [slide 16](../sources/lecture-08.md#slide-16), [slide 18](../sources/lecture-08.md#slide-18), [slide 20](../sources/lecture-08.md#slide-20), [slide 21](../sources/lecture-08.md#slide-21), [slide 31](../sources/lecture-08.md#slide-31).*

## Development models and verification alignment {#l08-section-3}

The lecture compares lifecycle structures including staged development, V-shaped verification relationships, iterative and risk-driven approaches, and open-source feedback. The V-model associates verification activities with corresponding specification and design levels. Iterative models make feedback available earlier but still need stable acceptance criteria for each change.

For maintenance, requirements may be recovered rather than written afresh. Verification should include both the requested behavior and preservation of unaffected behavior. Open-source processes add distributed contributions and review, but openness alone does not ensure maintainability. Governance, contributor knowledge, and release discipline affect outcomes.

*Source basis: [slide 3](../sources/lecture-08.md#slide-3), [slide 5](../sources/lecture-08.md#slide-5), [slide 6](../sources/lecture-08.md#slide-6), [slide 7](../sources/lecture-08.md#slide-7), [slide 8](../sources/lecture-08.md#slide-8), [slide 9](../sources/lecture-08.md#slide-9), [slide 14](../sources/lecture-08.md#slide-14), [slide 17](../sources/lecture-08.md#slide-17).*

## Evolution, servicing, and retirement {#l08-section-4}

A staged model recognizes that a product may move from active evolution toward servicing, phase-out, and closure. During evolution, substantial functionality can change. Servicing concentrates on limited fixes and adaptation as structural knowledge or investment declines. Phase-out reduces commitments, and closure ends operation or support according to a transition plan.

Retirement is an engineering activity: data export, retention, interface replacement, user communication, and operational shutdown need owners. Calendar examples in the slides are historical illustrations and should not be treated as current vendor support guidance. The useful principle is to align change ambition with product stage, capability, and business value.

*Source basis: [slide 44](../sources/lecture-08.md#slide-44), [slide 45](../sources/lecture-08.md#slide-45), [slide 46](../sources/lecture-08.md#slide-46), [slide 47](../sources/lecture-08.md#slide-47), [slide 50](../sources/lecture-08.md#slide-50).*

## Named maintenance models and prototype choices {#l08-section-5}

Boehm’s maintenance model emphasizes management decisions and economic evaluation. Taute’s model makes change requests, estimation, scheduling, programming, testing, documentation, release, and operation explicit stages. Osborne’s model emphasizes quality assurance and understanding the existing system before modifying it. These emphases can inform a local process without requiring literal adoption of every stage. Vendor and industry examples in the slides illustrate possible contexts; they are not independently verified implementation case studies.

Evolutionary prototyping progressively develops a candidate system, whereas throw-away prototyping is used to learn and is then discarded. The distinction matters because a prototype optimized for learning can become a fragile production foundation if its limitations are forgotten. Spiral development organizes iterations around risk reduction. Incremental delivery prioritizes usable slices; iteration revisits and improves a solution. Neither term implies that documentation and regression validation are optional.

*Source basis: [slide 3](../sources/lecture-08.md#slide-3), [slide 10](../sources/lecture-08.md#slide-10), [slide 12](../sources/lecture-08.md#slide-12), [slide 33](../sources/lecture-08.md#slide-33), [slide 34](../sources/lecture-08.md#slide-34), [slide 35](../sources/lecture-08.md#slide-35), [slide 36](../sources/lecture-08.md#slide-36), [slide 37](../sources/lecture-08.md#slide-37).*

## Worked example — added teaching material

An unsupported reporting module receives a request for a new chart type. Before implementing it, determine whether the module is in evolution or phase-out. If it is being retired, migrating the report to the replacement may be more appropriate than extending the old architecture.

## Source figure {#fig-8-1}

<figure><img src="../../assets/slides/L08-036.webp" loading="lazy" alt="Lecture 8, slide 36: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 8.1. Supplied lecture 8, slide 36. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-08.md#slide-36).

## Interactive investigation

[Open the process tutorial](../tutorials/process.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="process"></maintenance-lab>

## Common mistakes and limitations

Do not assume the same approval depth is appropriate for every change. Scale controls to impact and uncertainty while preserving traceability.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate maintenance process to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Why does an emergency fix still need a configuration record?

??? success "Discuss the answer"
    Future builds, audits, rollback, and subsequent changes must be able to identify exactly what changed and why.

<course-quiz chapter="8"></course-quiz>

## Practical assignment

Create a maintenance workflow with an emergency branch and a normal branch. Specify entry and exit evidence for impact analysis, verification, and release.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 1: Technical debt and software maintenance](lecture-01.md)
- [Chapter 2: Legacy systems and modernization](lecture-02.md)
- [Chapter 3: Software evolution and Lehman’s laws](lecture-03.md)
- [Chapter 9: Configuration management and version control](lecture-09.md)
- [Chapter 11: Software reviews and inspections](lecture-11.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 50 source slides, text and figures](../sources/lecture-08.md) · [Editorial review notes](../audit.md)

<course-progress chapter="8"></course-progress>
