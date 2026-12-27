# Coupling {#coupling}

**Definition.** Dependence between software elements, measured using an explicitly defined relationship and counting convention.

## Explanation and example

The CK family characterizes several different structural properties. WMC is the sum of method complexity weights (or the number of methods when each has weight one). DIT measures inheritance depth; NOC counts immediate children; CBO counts coupled classes under a stated coupling definition; RFC counts potentially invoked methods in a response set; LCOM measures lack of cohesion using a specified variant.

**Illustrative application:** For Ca=8 and Ce=2, instability is 0.2. If three of four types are abstract, A=0.75 and D=|0.75+0.2−1|=0.05. This locates a package near the main sequence but does not establish correctness or prove low maintenance cost.

## Related chapter equation

[5.1 and its assumptions](../lectures/lecture-05.md#eq-5-1). This chapter equation is relevant context, not necessarily a definition of this concept.

## Learn and practice

- Introduced in [Chapter 5](../lectures/lecture-05.md).
- [Interactive tutorial](../tutorials/coupling.md).
- [Exercise and assessment](../lectures/lecture-05.md#practical-assignment).

## Prerequisites

[Chapter 4](../lectures/lecture-04.md)

## Related concepts

[ck metrics](ck-metrics.md), [cohesion](cohesion.md), [maintainability index](maintainability-index.md), [service cohesion](service-cohesion.md)

## Applied in — backlinks

- [Chapter 6: Code smells and refactoring](../lectures/lecture-06.md)
- [Chapter 7: Anti-patterns and structural recovery](../lectures/lecture-07.md)
- [Chapter 12: Sustainability in software maintenance](../lectures/lecture-12.md)
