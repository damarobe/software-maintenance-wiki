# Anti Pattern {#anti-pattern}

**Definition.** A recurring apparently useful solution that leads to adverse consequences, described with context and a recovery path.

## Explanation and example

An anti-pattern describes a recurring attractive response to a problem that produces harmful consequences, together with a route toward a better solution. It includes context and forces, not just an insulting name for code. A pattern’s suitability depends on the situation: the same structure can be a justified compromise in one setting and a recurring failure in another.

**Illustrative application:** An OrderManager validates customers, calculates prices, sends email, and persists records. Identify independent reasons for change, then extract pricing and notification behind explicit contracts. Keep transaction ownership visible; scattering database writes across new objects can make the design harder to reason about.

## Learn and practice

- Introduced in [Chapter 7](../lectures/lecture-07.md).
- [Interactive tutorial](../tutorials/refactoring.md).
- [Exercise and assessment](../lectures/lecture-07.md#practical-assignment).

## Prerequisites

[Chapter 2](../lectures/lecture-02.md), [Chapter 6](../lectures/lecture-06.md)

## Related concepts

[blob](blob.md), [spaghetti code](spaghetti-code.md)

## Applied in — backlinks

- [Chapter 12: Sustainability in software maintenance](../lectures/lecture-12.md)
