# Availability and recovery

## Objective

Separate the contribution of failure frequency from restoration time.

## Theory and assumptions

A = uptime/(uptime + downtime). At step t, downtime is multiplied by (1 − t/12). The model assumes stationary alternating up/down periods.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="availability"></maintenance-lab>

## Guided experiment

Start with uptime 99 and downtime 1. Verify 99%. Step through recovery improvements and explain why 100% in the idealized endpoint is not a realistic operational guarantee.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="4"></course-quiz>

## Related chapters

- [Software quality evaluation and metrics](../lectures/lecture-04.md)
