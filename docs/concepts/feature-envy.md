# Feature Envy {#feature-envy}

**Definition.** A symptom in which behavior depends excessively on another object’s data rather than its own responsibility.

## Explanation and example

A code smell is a visible symptom that warrants investigation of a possible design problem. A long method may mix responsibilities, but length alone does not establish that decomposition will help. Detection can combine metrics, rules, history, and learned models. False positives and missed problems remain possible.

**Illustrative application:** A price function calculates a subtotal, selects a discount, formats a receipt, and writes a file. Extract the discount decision into a pure function first. Compare outputs at boundary values before moving formatting or I/O. This separates a testable business rule without changing all responsibilities at once.

## Learn and practice

- Introduced in [Chapter 6](../lectures/lecture-06.md).
- [Interactive tutorial](../tutorials/refactoring.md).
- [Exercise and assessment](../lectures/lecture-06.md#practical-assignment).

## Prerequisites

[Chapter 1](../lectures/lecture-01.md), [Chapter 4](../lectures/lecture-04.md), [Chapter 5](../lectures/lecture-05.md)

## Related concepts

[code smell](code-smell.md), [refactoring](refactoring.md)

## Applied in — backlinks

- [Chapter 7: Anti-patterns and structural recovery](../lectures/lecture-07.md)
- [Chapter 10: Program understanding and software visualization](../lectures/lecture-10.md)
- [Chapter 11: Software reviews and inspections](../lectures/lecture-11.md)
- [Chapter 12: Sustainability in software maintenance](../lectures/lecture-12.md)
