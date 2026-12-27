# Behavior-preserving restructuring

## Objective

Trace two implementations and recognize the limits of example-based equivalence.

## Theory and assumptions

Both implementations apply the same conditional discount. A tolerance of 1e−9 handles floating-point arithmetic; this is not formal verification.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="refactoring"></maintenance-lab>

## Guided experiment

Test below, at, and above the threshold. Compare the output before and after extracting the discount function. Explain floating-point tolerance and where a currency-rounding contract belongs.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="6"></course-quiz>

## Related chapters

- [Code smells and refactoring](../lectures/lecture-06.md)
- [Anti-patterns and structural recovery](../lectures/lecture-07.md)
