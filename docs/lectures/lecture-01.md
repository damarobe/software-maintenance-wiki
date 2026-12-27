# 01 · Technical debt and software maintenance

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 01</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain why delivered software keeps changing and apply the distinction to a maintenance decision.
- Explain debt principal, interest, and repayment and apply the distinction to a maintenance decision.
- Explain classifying maintenance by purpose and apply the distinction to a maintenance decision.
- Explain monitoring and automated intervention and apply the distinction to a maintenance decision.

## Prerequisites

Basic programming, testing, and familiarity with a software project.

**Concepts:** [technical debt](../concepts/technical-debt.md) · [maintenance types](../concepts/maintenance-types.md) · [predictive maintenance](../concepts/predictive-maintenance.md)

## Why delivered software keeps changing {#l01-section-1}

Delivery begins a sustained relationship between a software system and its environment. Faults become visible under workloads that were absent during development; operating systems and dependencies change; users discover new needs. Maintenance therefore includes correction, adaptation, improvement, and prevention. A system can remain executable yet become less useful because its assumptions no longer match the organization using it.

Maintainability concerns the effort and reliability of making these changes. Meeting today’s functional specification does not establish that tomorrow’s change will be affordable. Poor documentation, tightly coupled components, missing tests, and unclear responsibilities make even a small request expensive to investigate and risky to release.

*Source basis: [slide 2](../sources/lecture-01.md#slide-2), [slide 3](../sources/lecture-01.md#slide-3), [slide 6](../sources/lecture-01.md#slide-6), [slide 16](../sources/lecture-01.md#slide-16).*

## Debt principal, interest, and repayment {#l01-section-2}

Technical debt describes obligations created when a design or implementation leaves work for the future. The principal is the work needed to remove the deficiency. Interest is the additional effort it imposes on subsequent changes. Architectural debt can spread through dependency chains; test debt weakens the ability to establish whether a change is safe; documentation debt makes engineers repeatedly reconstruct the same knowledge.

Debt may be a deliberate short-term business decision or an accidental consequence of limited knowledge. Its management requires an explicit owner, evidence of impact, a repayment option, and a review date. The existence of imperfect code alone does not determine repayment priority. Frequency of change, expected lifetime, incident risk, and the cost of intervention matter. A rarely touched subsystem may be less urgent than a modest defect in a frequently changed interface.

*Source basis: [slide 10](../sources/lecture-01.md#slide-10), [slide 16](../sources/lecture-01.md#slide-16), [slide 17](../sources/lecture-01.md#slide-17).*

## Classifying maintenance by purpose {#l01-section-3}

Corrective maintenance addresses observed faults. Adaptive maintenance keeps the system usable in a changed environment. Perfective maintenance improves performance, usability, or functionality. Preventive maintenance reduces the chance or cost of future problems. Classification is based on the primary purpose: changing a database driver because an operating system no longer supports it is adaptive, while restructuring the same integration to make future changes safer is preventive.

The lecture groups corrective and adaptive work as reactive, and preventive and perfective work as proactive. Treat this as a teaching simplification: an announced platform change can be handled proactively. Maintenance category and timing strategy are different dimensions. A single release may contain several categories, so classify individual change requests rather than forcing an entire release into one category.

*Source basis: [slide 22](../sources/lecture-01.md#slide-22), [slide 23](../sources/lecture-01.md#slide-23), [slide 24](../sources/lecture-01.md#slide-24), [slide 25](../sources/lecture-01.md#slide-25), [slide 26](../sources/lecture-01.md#slide-26), [slide 27](../sources/lecture-01.md#slide-27), [slide 28](../sources/lecture-01.md#slide-28), [slide 29](../sources/lecture-01.md#slide-29).*

## Monitoring and automated intervention {#l01-section-4}

Predictive maintenance uses observations such as logs, incidents, and performance histories to estimate future problems. Prescriptive maintenance adds a recommendation about which action to take. Autonomous maintenance executes some actions automatically. Prediction quality is distinct from action safety: a useful warning does not prove that a generated patch preserves business rules.

An operational workflow should collect evidence, estimate impact, choose a bounded action, validate it, and monitor the outcome. For software, “wear” is metaphorical: changing requirements, dependencies, and accumulated complexity create the pressure. Automated diagnosis and repair require tests, deployment controls, and a recovery path. These engineering safeguards are added explanations rather than guarantees made by the source slides.

*Source basis: [slide 28](../sources/lecture-01.md#slide-28), [slide 32](../sources/lecture-01.md#slide-32), [slide 33](../sources/lecture-01.md#slide-33), [slide 34](../sources/lecture-01.md#slide-34), [slide 35](../sources/lecture-01.md#slide-35), [slide 36](../sources/lecture-01.md#slide-36), [slide 37](../sources/lecture-01.md#slide-37), [slide 38](../sources/lecture-01.md#slide-38).*

## Worked example — added teaching material

A reporting service adds 4 hours of avoidable effort to each monthly release. A refactoring costs 30 hours. Under a constant-workload, undiscounted model, the break-even point is 30/4 = 7.5 releases, so repayment occurs during the eighth release. If the service will be retired after three releases, this calculation alone does not support repayment. Risk reduction may still justify it.

### Equation 1.1 {#eq-1-1}

\[
B(n)=n i-P
\]

B is cumulative net effort saved after n changes, i is extra effort avoided per change, and P is repayment effort. This is an added educational model, not an empirical law.

## Source figure {#fig-1-1}

<figure><img src="../../assets/slides/L01-015.webp" loading="lazy" alt="Lecture 1, slide 15: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 1.1. Supplied lecture 1, slide 15. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-01.md#slide-15).

## Interactive investigation

[Open the debt tutorial](../tutorials/debt.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="debt"></maintenance-lab>

## Common mistakes and limitations

Do not equate every deferred feature with technical debt or assume all debt must be repaid immediately.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate technical debt to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

A scheduled patch removes a known defect before users encounter it. Is its category determined by the schedule or by the defect being corrected?

??? success "Discuss the answer"
    Its primary purpose is corrective. Scheduling it proactively does not change that purpose.

<course-quiz chapter="1"></course-quiz>

## Practical assignment

Create a debt register for a familiar project with five entries. Estimate principal, frequency of change, uncertainty, and risk. Explain which entry should be addressed first and why.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 2: Legacy systems and modernization](lecture-02.md)
- [Chapter 3: Software evolution and Lehman’s laws](lecture-03.md)
- [Chapter 6: Code smells and refactoring](lecture-06.md)
- [Chapter 7: Anti-patterns and structural recovery](lecture-07.md)
- [Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 40 source slides, text and figures](../sources/lecture-01.md) · [Editorial review notes](../audit.md)

<course-progress chapter="1"></course-progress>
