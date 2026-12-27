# Carbon intensity explorer

## Objective

Compute operational, embodied, and per-transaction emissions with consistent units.

## Theory and assumptions

SCI = (E × I + M)/R. At step t, energy = E × (1 − 0.05t). Boundaries and embodied allocation are assumed, not estimated by the widget.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="carbon"></maintenance-lab>

## Guided experiment

Verify 2 kWh × 300 g/kWh + 100 g, divided by 1000 transactions = 0.7 g/transaction. Step to 60% energy reduction and explain why embodied allocation remains.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="12"></course-quiz>

## Related chapters

- [Sustainability in software maintenance](../lectures/lecture-12.md)
