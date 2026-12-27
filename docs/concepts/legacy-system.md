# Legacy System {#legacy-system}

**Definition.** A valuable existing sociotechnical system whose continued use and change are constrained by its accumulated history.

## Explanation and example

A legacy system combines software, data, infrastructure, operating procedures, and organizational knowledge. Age alone is an inadequate criterion: an old system may remain dependable and valuable, while a recent system can already be difficult to change. Its business rules may be incompletely documented because they are embedded in code and work practices.

**Illustrative application:** Modernize a payroll calculation behind a wrapper. Preserve the legacy result as the reference for a controlled set of cases, including leap years, rounding, and corrections. Compare old and new results before switching callers. Differences need adjudication: the old implementation may contain defects, so behavioral equivalence is evidence rather than the sole definition of correctness.

## Related chapter equation

[2.1 and its assumptions](../lectures/lecture-02.md#eq-2-1). This chapter equation is relevant context, not necessarily a definition of this concept.

## Learn and practice

- Introduced in [Chapter 2](../lectures/lecture-02.md).
- [Interactive tutorial](../tutorials/migration.md).
- [Exercise and assessment](../lectures/lecture-02.md#practical-assignment).

## Prerequisites

[Chapter 1](../lectures/lecture-01.md)

## Related concepts

[wrapping](wrapping.md), [migration](migration.md)

## Applied in — backlinks

- [Chapter 8: Maintenance processes and lifecycle models](../lectures/lecture-08.md)
- [Chapter 10: Program understanding and software visualization](../lectures/lecture-10.md)
- [Chapter 12: Sustainability in software maintenance](../lectures/lecture-12.md)
