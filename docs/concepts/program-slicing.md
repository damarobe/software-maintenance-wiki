# Program Slicing {#program-slicing}

**Definition.** Selecting program statements relevant to a specified value or effect at a program point.

## Explanation and example

Program understanding is the construction of a useful mental model of what a system does and how it does it. Static elements include modules, types, declarations, and relationships. Dynamic elements include control flow, data flow, state changes, and sequences of interactions. Plans connect recognizable code structures to intended operations.

**Illustrative application:** To explain why an order total is wrong, start at the displayed value and trace its dependencies backward: formatting, rounding, discount selection, subtotal, and input quantities. Then run a boundary case to check the inferred path. The investigation narrows the system rather than reading every file sequentially.

## Learn and practice

- Introduced in [Chapter 10](../lectures/lecture-10.md).
- [Interactive tutorial](../tutorials/slice.md).
- [Exercise and assessment](../lectures/lecture-10.md#practical-assignment).

## Prerequisites

[Chapter 2](../lectures/lecture-02.md), [Chapter 4](../lectures/lecture-04.md), [Chapter 9](../lectures/lecture-09.md)

## Related concepts

[program understanding](program-understanding.md), [mental model](mental-model.md)

## Applied in — backlinks

- [Chapter 11: Software reviews and inspections](../lectures/lecture-11.md)
