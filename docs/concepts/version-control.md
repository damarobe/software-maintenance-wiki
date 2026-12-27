# Version Control {#version-control}

**Definition.** Recording and managing artifact histories, differences, and integration of parallel changes.

## Explanation and example

Configuration management identifies the artifacts that define a system, controls changes to them, records their status, and verifies that the delivered configuration matches its description. Source code is only one part: requirements, build settings, dependency definitions, tests, deployment descriptors, and documentation may also be configuration items.

**Illustrative application:** A release is tagged in Git, but the build downloads an unconstrained dependency. Rebuilding the same tag next month may produce a different artifact. Pin compatible dependencies and record the build environment; use artifact identifiers in deployment records.

## Learn and practice

- Introduced in [Chapter 9](../lectures/lecture-09.md).
- [Interactive tutorial](../tutorials/process.md).
- [Exercise and assessment](../lectures/lecture-09.md#practical-assignment).

## Prerequisites

[Chapter 8](../lectures/lecture-08.md)

## Related concepts

[configuration item](configuration-item.md), [baseline](baseline.md), [change control](change-control.md)

## Applied in — backlinks

- [Chapter 10: Program understanding and software visualization](../lectures/lecture-10.md)
- [Chapter 11: Software reviews and inspections](../lectures/lecture-11.md)
