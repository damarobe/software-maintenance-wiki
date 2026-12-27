# 11 · Software reviews and inspections

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 11</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain review and testing answer different questions and apply the distinction to a maintenance decision.
- Explain forms of review and inspection roles and apply the distinction to a maintenance decision.
- Explain preparation, defects, and follow-up and apply the distinction to a maintenance decision.
- Explain review measurements and human factors and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 6: Code smells and refactoring](lecture-06.md) · [Chapter 9: Configuration management and version control](lecture-09.md) · [Chapter 10: Program understanding and software visualization](lecture-10.md)

**Concepts:** [review](../concepts/review.md) · [inspection](../concepts/inspection.md) · [defect density](../concepts/defect-density.md)

## Review and testing answer different questions {#l11-section-1}

A review examines an artifact without requiring its execution. It can identify unclear requirements, inconsistent interfaces, missing cases, and maintainability problems before executable code exists. Testing executes behavior under selected conditions. Reviews and tests are complementary sources of evidence, not substitutes for one another.

Reviews may inspect requirements, designs, code, tests, or configuration plans. Their objectives should be explicit: defect detection, knowledge sharing, conformance, or architectural feedback. Mixing too many objectives into one meeting can dilute attention. A reviewer needs sufficient context to assess consequences beyond whether the edited lines look plausible.

*Source basis: [slide 1](../sources/lecture-11.md#slide-1), [slide 2](../sources/lecture-11.md#slide-2), [slide 5](../sources/lecture-11.md#slide-5), [slide 6](../sources/lecture-11.md#slide-6), [slide 7](../sources/lecture-11.md#slide-7), [slide 8](../sources/lecture-11.md#slide-8), [slide 9](../sources/lecture-11.md#slide-9), [slide 10](../sources/lecture-11.md#slide-10).*

## Forms of review and inspection roles {#l11-section-2}

A walkthrough is commonly led by the author to explain an artifact and solicit feedback. A technical review evaluates suitability and alternatives. A formal inspection uses a defined process, roles, entry criteria, preparation, defect recording, rework, and follow-up. The author, moderator, reader, recorder, and inspectors contribute different responsibilities.

The moderator manages the process, the reader guides the group through the artifact, and the recorder captures findings. Independent preparation makes meetings more productive because participants arrive with concrete observations. Roles may be combined in small teams, but their responsibilities should remain visible. Review findings should describe the issue and its impact rather than evaluate the author personally.

*Source basis: [slide 1](../sources/lecture-11.md#slide-1), [slide 2](../sources/lecture-11.md#slide-2), [slide 5](../sources/lecture-11.md#slide-5), [slide 6](../sources/lecture-11.md#slide-6), [slide 14](../sources/lecture-11.md#slide-14), [slide 15](../sources/lecture-11.md#slide-15), [slide 16](../sources/lecture-11.md#slide-16), [slide 19](../sources/lecture-11.md#slide-19).*

## Preparation, defects, and follow-up {#l11-section-3}

A reviewable change has a clear purpose, manageable scope, and accessible supporting information. Preparation should use a focused checklist appropriate to the artifact: boundary cases for code, consistency for requirements, and reproducibility for release configuration. During inspection, distinguish confirmed defects from questions and improvement suggestions.

Rework addresses findings; follow-up checks that the agreed corrections are effective and have not introduced new problems. A checklist is a memory aid, not a completeness proof. Repeated findings can improve the checklist and the development process. Avoid long review queues that turn feedback into an expensive late-stage event.

*Source basis: [slide 11](../sources/lecture-11.md#slide-11), [slide 14](../sources/lecture-11.md#slide-14), [slide 18](../sources/lecture-11.md#slide-18), [slide 20](../sources/lecture-11.md#slide-20), [slide 21](../sources/lecture-11.md#slide-21), [slide 22](../sources/lecture-11.md#slide-22), [slide 27](../sources/lecture-11.md#slide-27), [slide 35](../sources/lecture-11.md#slide-35).*

## Review measurements and human factors {#l11-section-4}

Useful review measures include preparation time, review rate, defects found per unit size, and the proportion of findings resolved. Interpret them cautiously: finding more defects can indicate a thorough review or a lower-quality input. Low defect counts can indicate good code or superficial inspection. Defect density also depends on counting rules and severity classification.

Collaborative tools support comments, revision comparison, and approvals, but tool adoption does not establish review effectiveness. Psychological safety, domain knowledge, and appropriate workload matter. Do not reward reviewers solely for comment counts or authors for passing with no findings. The intended result is better shared understanding and fewer consequential defects.

*Source basis: [slide 2](../sources/lecture-11.md#slide-2), [slide 3](../sources/lecture-11.md#slide-3), [slide 4](../sources/lecture-11.md#slide-4), [slide 5](../sources/lecture-11.md#slide-5), [slide 6](../sources/lecture-11.md#slide-6), [slide 7](../sources/lecture-11.md#slide-7), [slide 9](../sources/lecture-11.md#slide-9), [slide 13](../sources/lecture-11.md#slide-13).*

## Worked example — added teaching material

An inspection finds 12 confirmed defects in 600 reviewed lines, with 6 person-hours of effort. Density is 20 defects/KLOC and detection rate is 2 defects/person-hour. Neither quantity estimates the number of remaining defects without further evidence.

### Equation 11.1 {#eq-11-1}

\[
D_{review}=\frac{1000d}{L},\quad R_{review}=\frac{d}{H}
\]

d is confirmed defects, L is reviewed lines under a stated convention, and H is total person-hours. These are descriptive rates, not individual productivity scores.

## Source figure {#fig-11-1}

<figure><img src="../../assets/slides/L11-019.webp" loading="lazy" alt="Lecture 11, slide 19: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 11.1. Supplied lecture 11, slide 19. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-11.md#slide-19).

## Interactive investigation

[Open the review tutorial](../tutorials/review.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="review"></maintenance-lab>

## Common mistakes and limitations

Do not count duplicate comments as independent defects or compare review rates across incomparable artifact types.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate review to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Does a review with no findings prove the artifact is correct?

??? success "Discuss the answer"
    No. Review coverage and reviewer knowledge are limited; absence of findings is not proof of absence of defects.

<course-quiz chapter="11"></course-quiz>

## Practical assignment

Review the tutorial example using a checklist for boundary values, side effects, and naming. Record findings with severity, evidence, and a suggested verification step.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 6: Code smells and refactoring](lecture-06.md)
- [Chapter 9: Configuration management and version control](lecture-09.md)
- [Chapter 10: Program understanding and software visualization](lecture-10.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 37 source slides, text and figures](../sources/lecture-11.md) · [Editorial review notes](../audit.md)

<course-progress chapter="11"></course-progress>
