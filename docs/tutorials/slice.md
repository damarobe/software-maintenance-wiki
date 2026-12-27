# Backward slicing animation

## Objective

Follow data dependencies from an output criterion.

## Theory and assumptions

Breadth-first backward reachability on a supplied dependency graph. Each step reveals one newly reached variable. Real slicing also requires control dependencies and language semantics.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="slice"></maintenance-lab>

## Guided experiment

Compare total and label criteria. Explain why currency belongs to the label slice but not the numeric total in this specific model.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="10"></course-quiz>

## Related chapters

- [Program understanding and software visualization](../lectures/lecture-10.md)
