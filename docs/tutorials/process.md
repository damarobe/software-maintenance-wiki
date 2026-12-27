# Change-control animation

## Objective

Trace a maintenance request through branching review and validation states.

## Theory and assumptions

A deterministic state sequence branches at impact review and validation. Inputs are supplied judgments, not an automated risk estimator.

**Added teaching model:** inputs are illustrative. No chart displays measured study results.

<maintenance-lab mode="process"></maintenance-lab>

## Guided experiment

Set risk to 5 to request expanded impact review. Set validation to 0 and advance through the model; a release must remain blocked.

Use **Step forward** for individual states, **Play/Pause** for animation, **Replay** to restart with current parameters, and **Reset** to restore default inputs. No audio is included.

## Explain your result

What changed, what stayed fixed, and which assumption would fail in a real project? Record the input values and explain the result before changing another parameter.

## Knowledge check

<course-quiz chapter="8"></course-quiz>

## Related chapters

- [Maintenance processes and lifecycle models](../lectures/lecture-08.md)
- [Configuration management and version control](../lectures/lecture-09.md)

## Process relationships

```mermaid
flowchart TD
  A[Change request] --> B[Impact analysis]
  B --> C{High impact?}
  C -->|Yes| D[Expanded review]
  C -->|No| E[Routine review]
  D --> F[Implementation]
  E --> F
  F --> G{Validation passes?}
  G -->|No| F
  G -->|Yes| H[Release and monitor]
```
