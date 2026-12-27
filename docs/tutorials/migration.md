# Migration batches and coexistence

## Objective

Reason about incremental replacement and temporary legacy operating costs.

## Theory and assumptions

After release t: remaining = max(0, modules − t × batch). Cost is summed over remaining legacy modules after each release; modules are assumed equally costly.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="migration"></maintenance-lab>

## Guided experiment

Compare batches of 1, 2, and 4 for 12 modules. Explain which costs are excluded before recommending a batch size.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="2"></course-quiz>

## Related chapters

- [Legacy systems and modernization](../lectures/lecture-02.md)
