# Coupling and abstractness

## Objective

Compute I, A, and D while handling undefined ratios.

## Theory and assumptions

I = Ce/(Ca+Ce), A = abstract/total, D = |A+I−1|. Each step adds one hypothetical outgoing dependency; this is a scenario, not a recommendation.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="coupling"></maintenance-lab>

## Guided experiment

Reproduce Ca=8, Ce=2, abstract=3, total=4: I=0.2, A=0.75, D=0.05. Then set both dependency counts to zero.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="5"></course-quiz>

## Related chapters

- [Object- and service-oriented metrics](../lectures/lecture-05.md)
