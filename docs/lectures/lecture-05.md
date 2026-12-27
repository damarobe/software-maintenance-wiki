# 05 · Object- and service-oriented metrics

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 05</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain classes, responsibilities, and inheritance and apply the distinction to a maintenance decision.
- Explain package coupling and the main sequence and apply the distinction to a maintenance decision.
- Explain system-level summaries and their limits and apply the distinction to a maintenance decision.
- Explain services need boundary-level measurements and apply the distinction to a maintenance decision.
- Explain additional metric equations and source caveats and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 4: Software quality evaluation and metrics](lecture-04.md)

**Concepts:** [ck metrics](../concepts/ck-metrics.md) · [coupling](../concepts/coupling.md) · [cohesion](../concepts/cohesion.md) · [maintainability index](../concepts/maintainability-index.md) · [service cohesion](../concepts/service-cohesion.md)

## Classes, responsibilities, and inheritance {#l05-section-1}

The CK family characterizes several different structural properties. WMC is the sum of method complexity weights (or the number of methods when each has weight one). DIT measures inheritance depth; NOC counts immediate children; CBO counts coupled classes under a stated coupling definition; RFC counts potentially invoked methods in a response set; LCOM measures lack of cohesion using a specified variant.

These are complementary indicators. A deep hierarchy can complicate comprehension, while a flat hierarchy can still contain a highly coupled god class. The slide phrasing “average methods weighted by complexity” should not replace the standard summed WMC definition. LCOM variants differ substantially: results from different tools are not comparable until their formulas and handling of accessors, static members, and inherited methods are known.

*Source basis: [slide 3](../sources/lecture-05.md#slide-3), [slide 4](../sources/lecture-05.md#slide-4), [slide 5](../sources/lecture-05.md#slide-5), [slide 6](../sources/lecture-05.md#slide-6), [slide 40](../sources/lecture-05.md#slide-40).*

## Package coupling and the main sequence {#l05-section-2}

Afferent coupling describes incoming dependency pressure; efferent coupling describes outgoing dependencies. Counting conventions may use classes or packages, so retain the chosen convention. Instability I=Ce/(Ca+Ce) ranges from zero to one when the denominator is nonzero. Abstractness A is the fraction of abstract types in a package. The normalized main-sequence distance is |A+I−1|.

Stable concrete packages may be difficult to change because dependents rely on implementation details. Highly abstract packages without dependents can signal speculative design. These interpretations are diagnostic, not design commandments. An isolated package has Ca=Ce=0, making instability undefined; assigning zero silently would suggest evidence of stability that the denominator does not provide.

*Source basis: [slide 7](../sources/lecture-05.md#slide-7), [slide 8](../sources/lecture-05.md#slide-8), [slide 9](../sources/lecture-05.md#slide-9), [slide 10](../sources/lecture-05.md#slide-10), [slide 11](../sources/lecture-05.md#slide-11), [slide 12](../sources/lecture-05.md#slide-12), [slide 26](../sources/lecture-05.md#slide-26), [slide 36](../sources/lecture-05.md#slide-36).*

## System-level summaries and their limits {#l05-section-3}

The lecture combines size, complexity, and Halstead volume in a maintainability index. One common unnormalized variant is 171−5.2 ln(V)−0.23G−16.2 ln(LOC). Other variants include comments or normalize the result to 0–100. Always disclose which variant is used, how files are aggregated, and how zero-sized inputs are handled.

The software maturity index uses the current module total and counts of added, changed, and deleted modules to summarize release stability. A stable release is not necessarily a good release: doing little work can produce a high score while defects remain unresolved. Weighted quality models such as the slide’s SQMMA also require the original variable definitions, calibration context, and weights. Their coefficients are not universal constants.

*Source basis: [slide 13](../sources/lecture-05.md#slide-13), [slide 14](../sources/lecture-05.md#slide-14), [slide 15](../sources/lecture-05.md#slide-15), [slide 16](../sources/lecture-05.md#slide-16), [slide 17](../sources/lecture-05.md#slide-17), [slide 18](../sources/lecture-05.md#slide-18), [slide 19](../sources/lecture-05.md#slide-19), [slide 40](../sources/lecture-05.md#slide-40).*

## Services need boundary-level measurements {#l05-section-4}

Service systems add concerns that class metrics cannot capture: shared data, external calls, endpoint usage, payload exposure, resilience behavior, and ownership boundaries. A small service can still be strongly coupled if every request depends on a synchronized chain of other services. Conversely, an internally large service may have a coherent responsibility and stable contract.

The lecture’s illustrative cohesion framework computes Nap as used endpoints divided by defined endpoints and Nop as accessed operations divided by defined operations, then averages them. Interpret these as usage ratios. A value of one does not prove semantic cohesion: every endpoint of a poorly grouped service might be exercised. Observation windows, workload representativeness, and cold or seasonal features matter. The wiki labels this as the lecture’s framework, not a universally accepted cohesion metric.

*Source basis: [slide 22](../sources/lecture-05.md#slide-22), [slide 24](../sources/lecture-05.md#slide-24), [slide 25](../sources/lecture-05.md#slide-25), [slide 26](../sources/lecture-05.md#slide-26), [slide 27](../sources/lecture-05.md#slide-27), [slide 29](../sources/lecture-05.md#slide-29), [slide 30](../sources/lecture-05.md#slide-30), [slide 31](../sources/lecture-05.md#slide-31).*

## Additional metric equations and source caveats {#l05-section-5}

The source includes several formulas whose definitions need to travel with their values. The following transcription preserves the useful mathematical structure and separates ambiguous material from operational definitions.

| Quantity | Expression | Interpretation and limitation |
|---|---|---|
| Weighted methods per class | \(\mathrm{WMC}=\sum_{j=1}^{m} c_j\) | Specify the method complexity weight; unit weights reduce WMC to a count. |
| Maturity index | \(\mathrm{SMI}=[M_t-(F_a+F_c+F_d)]/M_t\) | \(M_t\) is the current module count; the slide calls \(F_c\) replaced modules. Define how replacement differs from modification. Undefined for zero modules and potentially negative under large churn. |
| Endpoint usage | \(N_{ap}=W/A_p\) | Used endpoints over defined endpoints during a stated observation period. |
| Operation usage | \(N_{op}=M_u/O\) | Accessed operations over defined operations under the same observation scope. |
| Lecture service score | \(H=(N_{ap}+N_{op})/2\) | A mean usage ratio; it does not prove semantic cohesion. |
| SQMMA aggregate | \(0.27A_n+0.19C_h+0.27S_t+0.27T_e\) | Analyzability, changeability, stability, and testability submodels must use their original definitions and scales. |

Slide 13 writes information-flow complexity as length multiplied by fan-in and squared fan-out, and gives \(C(i)=S(i)+D(i)\). Its Triex-index symbols and counting rules are insufficiently defined for a reliable implementation in this package. The visual is preserved in the source appendix; do not infer missing definitions from OCR. The same applies to the SQMMA submodel coefficients in slide 19: they are preserved, but no unvalidated calculator is presented.

For an added usage example, if 6 of 8 endpoints and 9 of 12 operations are observed, both ratios are 0.75 and the lecture score is 0.75. An unobserved endpoint may be a valid rare-use feature rather than dead code. Extend the observation period or examine requirements before removal.

*Source basis: [slide 13](../sources/lecture-05.md#slide-13), [slide 14](../sources/lecture-05.md#slide-14), [slide 15](../sources/lecture-05.md#slide-15), [slide 17](../sources/lecture-05.md#slide-17), [slide 18](../sources/lecture-05.md#slide-18), [slide 19](../sources/lecture-05.md#slide-19), [slide 27](../sources/lecture-05.md#slide-27), [slide 32](../sources/lecture-05.md#slide-32).*

## Worked example — added teaching material

For Ca=8 and Ce=2, instability is 0.2. If three of four types are abstract, A=0.75 and D=|0.75+0.2−1|=0.05. This locates a package near the main sequence but does not establish correctness or prove low maintenance cost.

### Equation 5.1 {#eq-5-1}

\[
I=\frac{C_e}{C_a+C_e},\quad A=\frac{N_a}{N_t},\quad D=|A+I-1|
\]

Na counts abstract types and Nt counts all types. Ratios with zero denominators are reported as undefined.

## Source figure {#fig-5-1}

<figure><img src="../../assets/slides/L05-010.webp" loading="lazy" alt="Lecture 5, slide 10: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 5.1. Supplied lecture 5, slide 10. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-05.md#slide-10).

## Interactive investigation

[Open the coupling tutorial](../tutorials/coupling.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="coupling"></maintenance-lab>

## Common mistakes and limitations

Thresholds from NASA/Lorenz examples and lecture dashboards are contextual screening heuristics. Verify the cited source and domain before treating them as policy.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate ck metrics to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

If every endpoint is used, has a service necessarily achieved strong business cohesion?

??? success "Discuss the answer"
    No. Usage coverage and a unified business responsibility are different properties.

<course-quiz chapter="5"></course-quiz>

## Practical assignment

Measure two packages using a documented dependency definition. Explain their I, A, and D values alongside one concrete change scenario. Avoid ranking them solely by D.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 4: Software quality evaluation and metrics](lecture-04.md)
- [Chapter 6: Code smells and refactoring](lecture-06.md)
- [Chapter 7: Anti-patterns and structural recovery](lecture-07.md)
- [Chapter 12: Sustainability in software maintenance](lecture-12.md)

## Further reading and source record

[Academic references](../references.md) · [All 40 source slides, text and figures](../sources/lecture-05.md) · [Editorial review notes](../audit.md)

<course-progress chapter="5"></course-progress>
