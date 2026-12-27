# Availability {#availability}

**Definition.** The extent to which a service is ready for required use, under an explicit service definition and observation window.

## Explanation and example

Quality is fitness for stated and implied needs. A quality characteristic such as maintainability is broader than any source-code metric. An operational measure must specify what is counted, the unit, the scope, and how observations are obtained. Product measures describe an artifact; process measures describe development and maintenance; project measures concern resources and delivery.

**Illustrative application:** With mean uptime 99 hours and mean repair time 1 hour, model availability is 99/(99+1)=0.99. Reducing repair time to 0.1 hours raises it to approximately 0.998991 without changing failure frequency. This illustrates why recovery engineering and failure prevention are separate interventions.

## Related chapter equation

[4.1 and its assumptions](../lectures/lecture-04.md#eq-4-1). This chapter equation is relevant context, not necessarily a definition of this concept.

## Learn and practice

- Introduced in [Chapter 4](../lectures/lecture-04.md).
- [Interactive tutorial](../tutorials/availability.md).
- [Exercise and assessment](../lectures/lecture-04.md#practical-assignment).

## Prerequisites

[Chapter 1](../lectures/lecture-01.md)

## Related concepts

[quality model](quality-model.md), [cyclomatic complexity](cyclomatic-complexity.md), [halstead](halstead.md)

## Applied in — backlinks

- [Chapter 5: Object- and service-oriented metrics](../lectures/lecture-05.md)
- [Chapter 6: Code smells and refactoring](../lectures/lecture-06.md)
- [Chapter 11: Software reviews and inspections](../lectures/lecture-11.md)
- [Chapter 12: Sustainability in software maintenance](../lectures/lecture-12.md)
