# 12 · Sustainability in software maintenance

<span class='eyebrow'>SOFTWARE EVOLUTION & MAINTENANCE · CHAPTER 12</span>

!!! info "Reading this chapter"
    The explanations synthesize the supplied lecture and add teaching interpretation. Slide links show the source basis. Worked examples, exercises, simulations, and cautions are added teaching material, not measured research results. The source appendix preserves extracted text separately.

## Learning objectives

- Explain sustaining useful systems over time and apply the distinction to a maintenance decision.
- Explain essential and accidental complexity and apply the distinction to a maintenance decision.
- Explain architecture, dependency growth, and maintainability and apply the distinction to a maintenance decision.
- Explain environmental accounting and maintenance choices and apply the distinction to a maintenance decision.
- Explain dependability, graceful degradation, and managed evolution and apply the distinction to a maintenance decision.

## Prerequisites

[Chapter 1: Technical debt and software maintenance](lecture-01.md) · [Chapter 3: Software evolution and Lehman’s laws](lecture-03.md) · [Chapter 5: Object- and service-oriented metrics](lecture-05.md) · [Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)

**Concepts:** [sustainability](../concepts/sustainability.md) · [accidental complexity](../concepts/accidental-complexity.md) · [software carbon intensity](../concepts/software-carbon-intensity.md)

## Sustaining useful systems over time {#l12-section-1}

Sustainability in software evolution includes technical, economic, environmental, social, and individual dimensions. Technical sustainability concerns the ability to keep a system useful and changeable. Economic sustainability concerns viable long-term costs. Environmental sustainability concerns resource use and emissions. Social and individual dimensions include the effects on communities, users, and maintainers.

These dimensions interact. Extending useful hardware life can avoid replacement impacts, but an inefficient workload may consume more energy. Simplifying a deployment can reduce operational burden while improving reliability. Decisions should state system boundaries and compare alternatives over an appropriate period, rather than assuming that a newer technology is automatically more sustainable.

*Source basis: [slide 1](../sources/lecture-12.md#slide-1), [slide 2](../sources/lecture-12.md#slide-2), [slide 3](../sources/lecture-12.md#slide-3), [slide 4](../sources/lecture-12.md#slide-4), [slide 25](../sources/lecture-12.md#slide-25), [slide 26](../sources/lecture-12.md#slide-26), [slide 27](../sources/lecture-12.md#slide-27), [slide 28](../sources/lecture-12.md#slide-28).*

## Essential and accidental complexity {#l12-section-2}

Essential complexity arises from the problem itself: rules, constraints, and interactions that must be represented. Accidental complexity arises from chosen representations, tools, duplicated mechanisms, or unnecessary architecture. The distinction is contextual; a mechanism needed for one deployment may be unnecessary elsewhere.

Maintenance should minimize avoidable complexity while managing unavoidable complexity explicitly. Better modular boundaries, testable contracts, and understandable models can make a difficult domain tractable. Removing code is not intrinsically beneficial if it hides obligations in opaque dependencies. Consider the total comprehension and operational cost, including build systems, deployment scripts, and external services.

*Source basis: [slide 2](../sources/lecture-12.md#slide-2), [slide 3](../sources/lecture-12.md#slide-3), [slide 4](../sources/lecture-12.md#slide-4), [slide 5](../sources/lecture-12.md#slide-5), [slide 6](../sources/lecture-12.md#slide-6), [slide 7](../sources/lecture-12.md#slide-7), [slide 8](../sources/lecture-12.md#slide-8), [slide 9](../sources/lecture-12.md#slide-9).*

## Architecture, dependency growth, and maintainability {#l12-section-3}

Dependency cycles and broad change propagation undermine the ability to evolve a system in small increments. Structural metrics can identify concentration and potential risk, while change histories reveal where the risk becomes actual maintenance effort. A cycle-free architecture at one level can still contain tightly coupled implementation details at another level.

The slides present numerical design rules such as limits on complexity, file size, and package size. Treat these as context-specific recommendations requiring validation, not universal sustainability boundaries. A generated file or performance-critical kernel may need a documented exception. The useful practice is to make the trade-off explicit and monitor its consequences.

*Source basis: [slide 2](../sources/lecture-12.md#slide-2), [slide 3](../sources/lecture-12.md#slide-3), [slide 4](../sources/lecture-12.md#slide-4), [slide 9](../sources/lecture-12.md#slide-9), [slide 29](../sources/lecture-12.md#slide-29), [slide 32](../sources/lecture-12.md#slide-32), [slide 34](../sources/lecture-12.md#slide-34), [slide 41](../sources/lecture-12.md#slide-41).*

## Environmental accounting and maintenance choices {#l12-section-4}

Energy use, hardware lifetime, and workload efficiency provide concrete environmental dimensions for maintenance. Measure a functional unit such as a completed report or transaction, identify the included infrastructure, and compare equivalent service quality. Reducing per-request cost does not guarantee a lower total footprint if usage grows.

The added SCI example uses operational emissions plus an allocated share of embodied emissions per functional unit. Operational emissions are estimated from energy and electricity carbon intensity. Embodied allocation requires a stated method and time boundary. These quantities have uncertainty; the tutorial demonstrates arithmetic, not an environmental assessment of a real system. Sustainable maintenance also includes documentation and knowledge transfer so that systems remain supportable without unsustainable human effort.

*Source basis: [slide 25](../sources/lecture-12.md#slide-25), [slide 27](../sources/lecture-12.md#slide-27), [slide 28](../sources/lecture-12.md#slide-28).*

## Dependability, graceful degradation, and managed evolution {#l12-section-5}

Dependability concerns justified confidence in service under relevant conditions. Graceful degradation retains a useful subset of behavior when full service is unavailable. For example, a reporting system might provide a clearly marked cached result when a live aggregation fails. The fallback must remain appropriate to the task: silently using stale data in a safety-critical decision can be worse than an explicit failure.

Perdurability concerns long-term continued usefulness through adaptation. “Future-proof” should be interpreted as preparedness for change, not immunity to obsolescence. Managed evolution seeks a workable balance among business value, changeability, and dependability. Rigidity, fragility, and erosion are warning signs that change is becoming harder to contain. A maintenance strategy should combine prevention, monitoring, and deliberate repair rather than wait until the system becomes uneconomic to change.

*Source basis: [slide 2](../sources/lecture-12.md#slide-2), [slide 13](../sources/lecture-12.md#slide-13), [slide 14](../sources/lecture-12.md#slide-14), [slide 15](../sources/lecture-12.md#slide-15), [slide 16](../sources/lecture-12.md#slide-16), [slide 17](../sources/lecture-12.md#slide-17), [slide 19](../sources/lecture-12.md#slide-19), [slide 22](../sources/lecture-12.md#slide-22).*

## Worked example — added teaching material

For a defined workload, 2 kWh at 300 gCO₂e/kWh gives 600 gCO₂e of operational emissions. Add 100 gCO₂e of allocated embodied emissions and divide by 1,000 completed transactions: 0.7 gCO₂e/transaction. The result is meaningful only with the boundary, allocation, and service quality stated.

### Equation 12.1 {#eq-12-1}

\[
\mathrm{SCI}=\frac{EI+M}{R}
\]

E: kWh consumed; I: gCO₂e/kWh; M: allocated embodied emissions in gCO₂e; R: completed functional units. This externally sourced educational extension is attributed to the Green Software Foundation.

## Source figure {#fig-12-1}

<figure><img src="../../assets/slides/L12-026.webp" loading="lazy" alt="Lecture 12, slide 26: source diagram supporting the chapter; the adjacent source appendix provides extracted text."><figcaption>Figure 12.1. Supplied lecture 12, slide 26. Original labels retained.</figcaption></figure>

[Read the figure’s extracted text](../sources/lecture-12.md#slide-26).

## Interactive investigation

[Open the carbon tutorial](../tutorials/carbon.md). Adjust inputs, predict the outcome, then explain any difference.

<maintenance-lab mode="carbon"></maintenance-lab>

## Common mistakes and limitations

Do not equate sustainability with runtime speed alone or ignore the rebound effect from greater usage.

## Key takeaways

- Use explicit definitions and state the context of a maintenance decision.
- Relate sustainability to observable behavior and change effort.
- Use the source references to distinguish lecture claims from added interpretation.

## Self-assessment

Can per-transaction emissions fall while total emissions rise?

??? success "Discuss the answer"
    Yes. Growth in transaction volume can exceed the reduction per transaction.

<course-quiz chapter="12"></course-quiz>

## Practical assignment

Compare maintaining an existing service with replacing it. Define a functional unit, assessment period, energy assumptions, migration effort, hardware allocation, and effects on maintainers. Identify uncertainties that could reverse the ranking.

**Submission:** provide your assumptions, artifact or calculation, evidence, and a short limitations statement.

## Related topics and backlinks

- [Chapter 1: Technical debt and software maintenance](lecture-01.md)
- [Chapter 3: Software evolution and Lehman’s laws](lecture-03.md)
- [Chapter 5: Object- and service-oriented metrics](lecture-05.md)
- [Chapter 8: Maintenance processes and lifecycle models](lecture-08.md)

## Further reading and source record

[Academic references](../references.md) · [All 50 source slides, text and figures](../sources/lecture-12.md) · [Editorial review notes](../audit.md)

<course-progress chapter="12"></course-progress>
