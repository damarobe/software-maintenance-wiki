# Technical Debt {#technical-debt}

**Definition.** Future change obligations and additional effort associated with inadequate technical choices or deferred technical work.

## Explanation and example

Delivery begins a sustained relationship between a software system and its environment. Faults become visible under workloads that were absent during development; operating systems and dependencies change; users discover new needs. Maintenance therefore includes correction, adaptation, improvement, and prevention. A system can remain executable yet become less useful because its assumptions no longer match the organization using it.

**Illustrative application:** A reporting service adds 4 hours of avoidable effort to each monthly release. A refactoring costs 30 hours. Under a constant-workload, undiscounted model, the break-even point is 30/4 = 7.5 releases, so repayment occurs during the eighth release. If the service will be retired after three releases, this calculation alone does not support repayment. Risk reduction may still justify it.

## Related chapter equation

[1.1 and its assumptions](../lectures/lecture-01.md#eq-1-1). This chapter equation is relevant context, not necessarily a definition of this concept.

## Learn and practice

- Introduced in [Chapter 1](../lectures/lecture-01.md).
- [Interactive tutorial](../tutorials/debt.md).
- [Exercise and assessment](../lectures/lecture-01.md#practical-assignment).

## Prerequisites

Basic programming knowledge.

## Related concepts

[maintenance types](maintenance-types.md), [predictive maintenance](predictive-maintenance.md)

## Applied in — backlinks

- [Chapter 2: Legacy systems and modernization](../lectures/lecture-02.md)
- [Chapter 3: Software evolution and Lehman’s laws](../lectures/lecture-03.md)
- [Chapter 6: Code smells and refactoring](../lectures/lecture-06.md)
- [Chapter 7: Anti-patterns and structural recovery](../lectures/lecture-07.md)
- [Chapter 8: Maintenance processes and lifecycle models](../lectures/lecture-08.md)
- [Chapter 12: Sustainability in software maintenance](../lectures/lecture-12.md)
