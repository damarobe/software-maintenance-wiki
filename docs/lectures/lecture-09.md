# 09 · Configuration management and version control

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 09</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain configuration items and reproducible states and apply the distinction to a maintenance decision.
- Explain version control and change control and apply the distinction to a maintenance decision.
- Explain builds, baselines, and release candidates and apply the distinction to a maintenance decision.
- Explain plans, status accounting, and audits and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)

**Concepts:** [configuration item](../concepts/configuration-item.md) · [baseline](../concepts/baseline.md) · [change control](../concepts/change-control.md) · [version control](../concepts/version-control.md)

## Configuration items and reproducible states {#l09-section-1}

Configuration management identifies the artifacts that define a system, controls changes to them, records their status, and verifies that the delivered configuration matches its description. Source code is only one part: requirements, build settings, dependency definitions, tests, deployment descriptors, and documentation may also be configuration items.

A baseline is an agreed reference state subject to controlled change. It is not simply a folder with a date in its name. Reproducibility requires identifying inputs and the build environment sufficiently well to reconstruct or explain a release. Store generated artifacts when needed for provenance, but avoid treating untracked local outputs as authoritative releases.

*Source basis: [slide 1](../sources/lecture-09.md#slide-1), [slide 5](../sources/lecture-09.md#slide-5), [slide 6](../sources/lecture-09.md#slide-6), [slide 7](../sources/lecture-09.md#slide-7), [slide 8](../sources/lecture-09.md#slide-8), [slide 9](../sources/lecture-09.md#slide-9), [slide 10](../sources/lecture-09.md#slide-10), [slide 11](../sources/lecture-09.md#slide-11).*

## Version control and change control {#l09-section-2}

Version control records artifact histories and supports parallel work, comparison, and integration. Change control evaluates whether a proposed modification should be made, with what priority, and under which acceptance criteria. The two functions are related but distinct: a commit records a change even when no one has assessed its business impact.

A useful change request states the problem, rationale, affected configuration items, expected behavior, risk, and evidence required for acceptance. Review should examine dependencies and documentation as well as edited lines. Branches organize work; they do not themselves guarantee isolation from incompatible database or interface changes.

*Source basis: [slide 1](../sources/lecture-09.md#slide-1), [slide 4](../sources/lecture-09.md#slide-4), [slide 6](../sources/lecture-09.md#slide-6), [slide 7](../sources/lecture-09.md#slide-7), [slide 9](../sources/lecture-09.md#slide-9), [slide 11](../sources/lecture-09.md#slide-11), [slide 13](../sources/lecture-09.md#slide-13), [slide 15](../sources/lecture-09.md#slide-15).*

## Builds, baselines, and release candidates {#l09-section-3}

A release pipeline turns candidate changes into a tested, identifiable delivery. Compilation, unit tests, integration checks, inspection, and acceptance each answer different questions. Promotion between stages should identify the exact artifact rather than silently rebuilding from a moving branch and assuming equivalence.

A release candidate is a proposed releasable state, not a declaration that no defects exist. Known limitations, test results, compatibility information, and restoration instructions belong with the release record. Separate the identity of source revisions from the identity of deployed artifacts; environment settings and dependency resolution can otherwise create differences that version control alone does not explain.

*Source basis: [slide 4](../sources/lecture-09.md#slide-4), [slide 8](../sources/lecture-09.md#slide-8), [slide 11](../sources/lecture-09.md#slide-11), [slide 17](../sources/lecture-09.md#slide-17), [slide 18](../sources/lecture-09.md#slide-18), [slide 19](../sources/lecture-09.md#slide-19), [slide 22](../sources/lecture-09.md#slide-22), [slide 23](../sources/lecture-09.md#slide-23).*

## Plans, status accounting, and audits {#l09-section-4}

A software configuration management plan defines scope, organization, activities, schedules, resources, and maintenance of the plan. Status accounting answers which changes are proposed, approved, implemented, verified, or released. An audit checks consistency between the stated baseline, actual artifacts, and required evidence.

The lecture includes historical IEEE 828 material. Preserve its edition context rather than claiming conformance to a current standard from a template. A practical plan must fit the project and be followed. A short, accurate plan with automated records can be more useful than a long document that no longer describes actual work.

*Source basis: [slide 7](../sources/lecture-09.md#slide-7), [slide 15](../sources/lecture-09.md#slide-15), [slide 16](../sources/lecture-09.md#slide-16), [slide 39](../sources/lecture-09.md#slide-39), [slide 40](../sources/lecture-09.md#slide-40), [slide 41](../sources/lecture-09.md#slide-41).*

## Worked example — added teaching material

A release is tagged in Git, but the build downloads an unconstrained dependency. Rebuilding the same tag next month may produce a different artifact. Pin compatible dependencies and record the build environment; use artifact identifiers in deployment records.

## Source figure {#fig-9-1}

<figure><img src="../../assets/slides/L09-023.webp" loading="lazy" alt="Lecture 9, slide 23: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 9.1. Supplied lecture 9, slide 23. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-09.md#slide-23).

## Interactive investigation

[Open the process tutorial](../tutorials/process.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="process"></maintenance-lab>

## Common mistakes and limitations

Do not confuse an approved request, an implemented commit, and a verified release; these are different states.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate configuration item to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Does a Git tag by itself establish that a deployed release can be reproduced?

??? success "Discuss the answer"
    No. Dependencies, build tools, configuration, and artifact provenance can change even when the source revision is fixed.

<course-quiz chapter="9"></course-quiz>

## Practical assignment

Design a release manifest containing source revision, dependency lock, build environment, test evidence, artifact identity, and release notes. Explain who updates each field.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)
- [Chapter 10: Program understanding and software visualization](lecture-10.md)
- [Chapter 11: Software reviews and inspections](lecture-11.md)

## Further reading and source record

[Academic references](../references.md) · [All 44 source slides, text and figures](../sources/lecture-09.md) · [Editorial review notes](../audit.md)

<course-progress chapter="9"></course-progress>
