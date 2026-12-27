# Lecture 12 · Source reference

**Source:** Lecture 12. Sustainability in Maintenance (2026).pdf. **Pages:** 50.

[Read the textbook chapter](../lectures/lecture-12.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Sustainability in Software Evolution and Maintenance Robertas Damaševičius, robertas.damasevicius@po** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L12-001.webp" loading="lazy" alt="Lecture 12, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainability in Software 
Evolution and Maintenance
Robertas Damaševičius, 
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**Outline • Sustainability in Software Systems • Sustainable and ureure-Proof Software • Essential vs.** · Extraction: native

<details><summary>View source slide 2</summary><img src="../../assets/slides/L12-002.webp" loading="lazy" alt="Lecture 12, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Outline
• Sustainability in Software Systems
• Sustainable and ureure-Proof Software
• Essential vs. Accidental Complexity
• Software Maintenance Role in Sustainability
• Software-Related Risks and Dependability
• Software Erosion and Architecture Decay
• Graceful Degradation
• Technical and Architectural Sustainability
• Evolution Strategies for Sustainable Systems
• Metrics and Rules for Sustainable Software</pre>

## Slide 3 {#slide-3}

**Sustainability and sustainable systems • Sustainable system is a system which characteristics stay w** · Extraction: native

<details><summary>View source slide 3</summary><img src="../../assets/slides/L12-003.webp" loading="lazy" alt="Lecture 12, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainability 
and 
sustainable 
systems
• Sustainable system is a system which 
characteristics stay within an acceptable range
• For example, size or complexity does not exceed 
some threshold values
• Characteristics can vary with time and the 
patterns of variability within a system can change
• See Lehman’s laws of evolution (2nd, 6th, etc.)
• Sustainability is the ability to maintain or support 
a process continuously over time
• For example, continue using a legacy system
• Corporate (business) sustainability – focus on long-
term benefits rather than immediate (short-term) 
returns
• For example, developing (deploying) systems that 
have long life-cycle</pre>

## Slide 4 {#slide-4}

**The Imperative of Software Sustainability Software you use today will be available—and continue to b** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L12-004.webp" loading="lazy" alt="Lecture 12, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Imperative of Software Sustainability

Software you use today will be available—and continue to

be improved and supported—in the future.

The Sustainability Composite

Ss

)

“G

Maintainability Reliability Extensibility

Locating and fixing Continuity of correct The ability to be

errors in operational service over long extended and the effort
software. lifecycles. required to do so.

A sustainable system keeps its characteristics (like size and complexity) below threshold values over time, aligning with
corporate focus on long-term benefits rather than short-term returns.</pre>

## Slide 5 {#slide-5}

**The Forces of Entropy Force of Devils of Systems-Engineering: Entropy + Complexity, « Change, + Unce** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L12-005.webp" loading="lazy" alt="Lecture 12, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Forces of Entropy

Force of Devils of Systems-Engineering:
Entropy + Complexity,
« Change,

+ Uncertainty

Business Software- Evolution Process: Software-
Requirements System Systems Engineering System

Software is fundamentally under siege by entropy.
Operating Variability changes over time, obeying Lehman&#x27;s

Environment laws of evolution.
Requirements

tn tn+t</pre>

## Slide 6 {#slide-6}

**Complexity of Software Projects Software System Google Search Engine Facebook Microsoft Windows OS A** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L12-006.webp" loading="lazy" alt="Lecture 12, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Complexity

of Software

Projects

Software System

Google Search Engine
Facebook

Microsoft Windows OS
Amazon E-commerce Platform
IBM Watson

Boeing 787 Software Systems
Oracle Database

SAP ERP

Apple&#x27;s iOS

Tesla Autopilot

Burj Khalifa (Dubai)

Estimated Work Hours (millions)
100+

80+

50+

40+

30+

25+

20+

15+

Estimated Cost (billions USD)
50+
40+
30+
25+
15+
20+
15+
10+
10+

8+

15</pre>

## Slide 7 {#slide-7}

**Software as a Source of Risk. Estimated Work Hours (Millions) for Major Software Systems (} Human Fa** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L12-007.webp" loading="lazy" alt="Lecture 12, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software as a Source of Risk.

Estimated Work Hours (Millions) for Major Software Systems

(} Human Factor

Google Search Engine 100+ (any Produced by people, prone to
human error and inconsistency.

Facebook

Inherent Complexity

&amp; &amp;) Massive codebases carrying

both necessary constraints and
unnecessary complications.

Microsoft Windows OS 50+

Amazon E-commerce Platform (Ret

IBM Watson 30+ &gt; Evolution &amp; Uncertainty

A Subject to constantly shifting
{9} environmental, regulatory, and

Boeing 787 Systems Pay business constraints.

(4

°

20 40 60 80 100+</pre>

## Slide 8 {#slide-8}

**The Two Faces of Complexity. Essential Complexity « Definition: Rooted deeply in the core problem to** · Extraction: ocr

<details><summary>View source slide 8</summary><img src="../../assets/slides/L12-008.webp" loading="lazy" alt="Lecture 12, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Two Faces of Complexity.

Essential Complexity

« Definition: Rooted deeply in the core
problem to be solved.

¢ Nature: Generates business value.
Fundamentally unavoidable.

Rule:

Optimize.

Accidental Complexity

+ Definition: Stems from poor solutions,
technical debt, and environmental impacts.

¢ Nature: Drains value. Entirely self-
inflicted.

Rule:
Minimize or
Eliminate.

Successful management requires aggressive optimization of essential complexity and continuous

elimination of accidental complexity across all development phases.</pre>

## Slide 9 {#slide-9}

**Essential Complexity: The Problem Domain. Problem domain: functional and non-functional requirements** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L12-009.webp" loading="lazy" alt="Lecture 12, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Essential Complexity: The Problem Domain.

Problem domain: functional and non-functional

requirements, legal, commercial, temporal and other
business-related constraints

J defines

Essential complexity

Domain-Specific Inherent Constraints Examples
Tied tightly to the specific rules, Cannot be simplified or removed Real-time processing systems,
requirements, and logic of the without altering the fundamental strict security requirements,

business problem being solved. nature of the system itself. complex algorithmic rules.</pre>

## Slide 10 {#slide-10}

**Accidental Complexity: The Solution Domain Accidental complexity a Solution complexity fT ‘ defines ** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L12-010.webp" loading="lazy" alt="Lecture 12, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Accidental Complexity: The Solution Domain

Accidental complexity

a

Solution complexity

fT ‘ defines

Solution domain:

Concepts, implementation, tools, technologies,
IT-organizational and technical constraints

Process-Driven Self-Inflicted Examples
Arises from unsuitable methods, tools, Directly caused by specific technology Cut-and-paste “cowboy programming,”
or development practices utilized choices, such as mismatched frameworks severe code smells, inadequate

during implementation. or languages. documentation, redundant management.</pre>

## Slide 11 {#slide-11}

**Complexity Management in Action Track 1: Proactive Development Re-Architecture Technology Portfolio ** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L12-011.webp" loading="lazy" alt="Lecture 12, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Complexity Management in Action

Track 1: Proactive Development

Re-Architecture
Technology Portfolio / Program:
Application Landscape Eliminate, Refactor,
Replace

Organizations must implement two distinct processes: an embedded simplification step during
development, and scheduled, periodic maintenance for complexity reducti</pre>

## Slide 12 {#slide-12}

**Software-related accidents** · Extraction: native · **Review: sparse text**

<details><summary>View source slide 12</summary><img src="../../assets/slides/L12-012.webp" loading="lazy" alt="Lecture 12, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software-related 
accidents</pre>

## Slide 13 {#slide-13}

**How to manage software- related risks? • Build dependable software systems – quality at all levels a** · Extraction: native

<details><summary>View source slide 13</summary><img src="../../assets/slides/L12-013.webp" loading="lazy" alt="Lecture 12, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">How to 
manage 
software-
related risks?
• Build dependable software systems – quality at all 
levels and stages of development must be maintained.
• adequate architecture,
• dependable design, 
• careful implementation, 
• serious testing.
• Dependability - user’s ability to depend on a system in 
its intended environment, with its intended use, even 
when these assumptions are violated or external 
events cause disruptions.</pre>

## Slide 14 {#slide-14}

**Dependability • Dependability = high resilience against operating errors, failures, attacks, malfunc** · Extraction: native

<details><summary>View source slide 14</summary><img src="../../assets/slides/L12-014.webp" loading="lazy" alt="Lecture 12, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Dependability
• Dependability = high resilience against operating 
errors, failures, attacks, malfunctions, design and 
implementation errors, etc.
• Resilience is the capability of a system to remain
within a specific range of characteristics, before, 
during and after a disruption.
• 1. General resilience: The capabilities common to 
all systems to absorb a disruption and recover to 
an acceptable level of performance 
• 2. Application-specific dependability properties: 
which depend upon the application area.</pre>

## Slide 15 {#slide-15}

**Building Dependable Systems Dependability requires high resilience against operating errors, failure** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L12-015.webp" loading="lazy" alt="Lecture 12, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Building Dependable Systems

Dependability requires high resilience against operating errors, failures,
attacks, and design errors across all stages (architecture, design,
implementation, testing).

Industry Context Matrix
. — .

| Automotive go E-Banking Healthcare

* Safety: Absolute prevention * Security: Flawless defense « Absolute Safety: Never cause
of accidents. against hacking and breaches. harm to a patient.

* Reliability: Zero system ¢ Integrity: Guarantee no ¢ Trustworthiness: Deliver
failures on the highway. digital loss of funds. perfectly reliable and

* Conformance: Strict * Availability: Guaranteed 24/7 accurate results.
adherence to all laws and uptime and access.

regulations.</pre>

## Slide 16 {#slide-16}

**Engineering for Resilience: Graceful Degradation Definition Mechanism: Instead of failing completely** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L12-016.webp" loading="lazy" alt="Lecture 12, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Engineering for Resilience: Graceful Degradation

Definition

Mechanism: Instead of failing completely,
the system continues working with a
degradation in the quality of service.

Implementation Tactics
2 + Reduced Functionality: Deactivating
Benefits non-critical modules via Feature
+ Avoids total system crash durin, Toggles.
partial falhiios, Graceful + Partial Availability: Relying on failover
+ Significantly increases overall system Degradation mechanisms and backup
resilience. components.

+ Ensures continuous operation. + Lower Quality of Service (QoS):
Temporarily accepting slower
performance or limited layers to
maintain survival.

Crucial Use-Case: Legacy Systems

Especially vital for critical legacy systems that
cannot be fully modernized but must remain
operational under pressure.</pre>

## Slide 17 {#slide-17}

*** Ability of software to continue functioning « Operates at reduced performance or limited funct- De** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L12-017.webp" loading="lazy" alt="Lecture 12, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">* Ability of software to
continue functioning

« Operates at reduced

performance or limited funct-

Definition

(J) Legacy Systems

¢ Reacts gracefully to partial

failures
Key Concepts

ig) Degradation over
Failure
¢ Avoid total system
crash
Partial System
Availability
* Some modules may
become inactive
fl Reduced Quality
of Service (GoS)
¢ Slower
performance
« Lower accuracy

ia Consumer Applications

Graceful

Degradation of
Software

Benefits

i Increases system
resilience

&lt;@ Enhances user
experience

@ Supports continuous
operation

Y Critical Systems

* Still in use but not
fully modernized

¢ Medical, aviation,
defense: must. crash

* Mobile apps under
poor network.conditons

Techniques

&lt; Failover Mechanisms
¢ Use backup
components.
@ Feature Toggles
¢ Disable non-critical
features dynamically
i Monitoring &amp; Alerts
¢ Early detection of
degraded states</pre>

## Slide 18 {#slide-18}

**Software erosion • Software erodes over time – • quality decreases, • entropy (disorder) increases •** · Extraction: native

<details><summary>View source slide 18</summary><img src="../../assets/slides/L12-018.webp" loading="lazy" alt="Lecture 12, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software
erosion
• Software erodes over time –
• quality decreases, 
• entropy (disorder) increases
• Visible results:
• Resistance to change
• Technical debt
• An increase in disorder/entropy can be introduced: 
• (a) through assets (requirements, specifications, 
architecture, design decisions, implementation forms) 
and
• (b) in all stages of software evolution.</pre>

## Slide 19 {#slide-19}

**Recognizing the Symptoms of System Rot w Rigidity Every single change forces many other cascading ch** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L12-019.webp" loading="lazy" alt="Lecture 12, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Recognizing the Symptoms of System Rot

w Rigidity Every single change forces many other cascading changes across the system.
A Fragility Changes cause the system to break in conceptually unrelated places
gy 9g 8 y&#x27; ptually places.

she Immobility _ It is impossible to disentangle the system into reusable components.
Ny Viscosity Doing things right is vastly harder and slower than doing things wrong.

Code is hard to read and understand; it completely fails to express its intent.

Io
4
2.
&lt;

“The software starts to rot like a bad piece of meat if not properly maintained.” — Robert C. Martin</pre>

## Slide 20 {#slide-20}

**The Entropy Effect: Architecture Erosion. Before: Pristine System Technical Debt Architecture Erosio** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L12-020.webp" loading="lazy" alt="Lecture 12, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Entropy Effect: Architecture Erosion.

Before: Pristine System

Technical Debt

Architecture Erosion

After: Eroded Architecture

Internal Sources of Erosion

- Unplanned maintenance and fire-fighting
- Quick-fixes that bypass standards

- Deferred re-architecting and refactoring

- Ignorance of architecture patterns

External Sources of Erosion

- Evolution of paradigms (Monolith to Microservices)
- 3rd party software changes and deprecation

- New laws and rigid regulations

- Shifting threats from the operating environment</pre>

## Slide 21 {#slide-21}

**Fighting Entropy: The Refactoring Mandate. Phase 3: Repair Phase 1: Avoid Periodically pause feature** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L12-021.webp" loading="lazy" alt="Lecture 12, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Fighting Entropy:
The Refactoring Mandate.

Phase 3: Repair Phase 1: Avoid
Periodically pause feature Prevent the accumulation of
development to remove technical debt and architecture
deep-rooted technical debt erosion during initial

using dedicated refactoring development and feature
technical debt using dedicated extension.

refactoring tools and
comprehensive re-architecting.

Phase 2: Eliminate

Continuously repair minor
architecture damage and
eliminate localized debt during
daily software evolution
(Continuous Refactoring).

‘A\ NotebookLM</pre>

## Slide 22 {#slide-22}

**The Ultimate Goal: Future-Proof Systems A future-proof software-system is a structure that enables t** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L12-022.webp" loading="lazy" alt="Lecture 12, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Ultimate Goal: Future-Proof Systems

A future-proof software-system is a structure that enables the management of

complexity, change, and uncertainty with the least effort and acceptable risk.

Value Generation

IW

Generates business value
efficiently with the least
possible friction.

Entropy Mitigation

oS

Optimally absorbs and
mitigates the inevitable
effects of complexity,
change, and uncertainty.

Guaranteed Quality

%

Builds the system to be as
dependable as required,
guaranteeing strict
Quality-of-Service (QoS)
properties.</pre>

## Slide 23 {#slide-23}

**23 Future-Proof Software-Systems “It is not the strongest of the species that survives, nor the most** · Extraction: native

<details><summary>View source slide 23</summary><img src="../../assets/slides/L12-023.webp" loading="lazy" alt="Lecture 12, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">23
Future-Proof Software-Systems
“It is not the strongest of the species that survives,
nor the most intelligent that survives.
It is the one that is the most adaptable to change.”
Charles Darwin: The Origin of Species (1859)
Which software do we need and how do we produce it?
… This is also true for software!
Products &amp; services have to adapt quickly to new requirements. Therefore:
▪Short time-to-market
▪Reasonable development cost
▪Adequate quality properties
are key characteristics of future-proof software-systems. 
Agility</pre>

## Slide 24 {#slide-24}

**The Triad of Future-Proof Systems 1. Short time-to-market 3. Reasonable development cost 2. Adequate** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L12-024.webp" loading="lazy" alt="Lecture 12, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Triad of Future-Proof Systems

1. Short time-to-market

3. Reasonable
development cost

2. Adequate
quality properties

Products and services must adapt quickly to new requirements.
Systems that fail to balance this triad cannot survive the future.</pre>

## Slide 25 {#slide-25}

**Moving Beyond “Green” Software Software Sustainability The long-term maintenance of operations, reso** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L12-025.webp" loading="lazy" alt="Lecture 12, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Moving Beyond “Green” Software

Software
Sustainability

The long-term maintenance of operations,
resources, and clients.

The ability to provide long-term
maintenance of critical systems and
digital assets.

Sustainability of
Software</pre>

## Slide 26 {#slide-26}

**Sustainable Software Engineering Economical Technical wx LEN Sustainable Software Engineering** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L12-026.webp" loading="lazy" alt="Lecture 12, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainable
Software
Engineering

Economical

Technical wx
LEN

Sustainable

Software
Engineering</pre>

## Slide 27 {#slide-27}

**Sustainability in Open- Source Software Definition of “Sustainability” from the OSS literature Organ** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L12-027.webp" loading="lazy" alt="Lecture 12, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainability
in Open-

Source
Software

Definition of “Sustainability” from the OSS
literature

Organisation sustainability (in this case, organisations

that adopt OSS model) refers to the long-term
maintenance of an organisation, particularly if
securing funding, resources, operations and clients.
“a sustainable project is one that exhibits software
development and maintenance activities in the long

run”.

An ability “to provide long-term maintenance of

critical systems and digital assets”.

Sustainability of OSS communities is essential for the

long-term sustainability of OSS.

Their research implicates that a sustainable OSS
project must have 1) sustainable development
community, who perform 2) sustainable development

activities, and 3) sustainable maintenance activities.</pre>

## Slide 28 {#slide-28}

**Sustainable Software Engineering • Sustainable software engineering aims to create reliable, long-la** · Extraction: native

<details><summary>View source slide 28</summary><img src="../../assets/slides/L12-028.webp" loading="lazy" alt="Lecture 12, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainable 
Software 
Engineering 
• Sustainable software engineering aims to create 
reliable, long-lasting software that meets the needs 
of users while reducing negative environmental and 
social impacts
• Dimensions of sustainability in Software Engineering:
• Individual
• Social
• Economic – keep costs low
• Environmental – energy-efficiency, etc.
• Technical
• Sustainable systems are future-proof systems</pre>

## Slide 29 {#slide-29}

**Engineering for Perdurability - Perdurability: Ensuring the long-time usage of systems. - Adequate E** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L12-029.webp" loading="lazy" alt="Lecture 12, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Engineering for Perdurability

- Perdurability: Ensuring the long-time
usage of systems.

- Adequate Evolution: Adapting
seamlessly to changing surrounding
conditions and requirements.

- Cost-Effective Lifecycles: Long-living
systems are only sustainable if they can

Technical Sustainability be maintained without cost overruns.

High maintainability, portability, and usability directly promote software sustainability.</pre>

## Slide 30 {#slide-30}

**Architecture is the Foundation of Longevity Wrong design decisions Design erosion no . Produce . Dec** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L12-030.webp" loading="lazy" alt="Lecture 12, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Architecture is the Foundation of Longevity

Wrong design decisions Design erosion

no . Produce .
Decision network complexity Loss of quality

Stability Anti-Patterns The Cost of Survival
Capturing good design decisions A lack of sustainability is actively Maintenance actions must
provides a baseline for measured through architectural constantly be performed to repay
architectural stability over time. smells. technical debt and keep it at

acceptable levels.</pre>

## Slide 31 {#slide-31}

**Sustainable Software Evolution 1. Modify/Extend: Add functionality according to stakeholder requirem** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L12-031.webp" loading="lazy" alt="Lecture 12, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainable Software Evolution

1. Modify/Extend:
Add functionality according to
stakeholder requirements.

/ Evolution is =
4. Adapt: / managed and 2. Change/Maintain

Respond to new demands in repeats for the Quality:

s sin te Improve or maintain quality
the operating environment. lifetime of the of service properties.
system.

3. Avoid Erosion:
Actively avoid or rectify
architectural erosion and
technical debt.</pre>

## Slide 32 {#slide-32}

**Evolution of sustainable (future-proof) software Evolution is managed and repeats itself in cycles f** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L12-032.webp" loading="lazy" alt="Lecture 12, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Evolution of
sustainable
(future-proof)

software

Evolution is managed and repeats itself in cycles
for the whole lifetime of the software-system

| Modify or extend the
functionaality
| according to the
starkeholder&#x27;s requirements

Avoid and reduce =
technical debt Change the level
of the relevant
quality of service
properties
(improve or maintain)

Adapt to new Avoid or rectify
or changed architecture
demands of the pases) erosion
operating

environment</pre>

## Slide 33 {#slide-33}

**Core Principles Primary Quality Attribu Value for Business Strategic advantage ROI (Return oran Inve** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L12-033.webp" loading="lazy" alt="Lecture 12, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Core Principles

Primary Quality Attribu

Value for Business

Strategic advantage

ROI (Return oran Invesstment)
Deyexdability

Well-documented
code

Supporting Practices

Agile Development
Iterative cycies
Quick adaptation

Continuous Integration /
Deployment

Readable, well
documentated code

Dependability
Fault tolerance
Consistent behlavior
Secure design

Business Value

Changeability (Ridalifiabluity)
Dependabiliticr (Reliability,Stability)

| Supporting Practices

+ Agile Development
&#91;- Iterative cycies Quick adaptation
+ Continuous integration / Deployment
Automation Test coverage

|_ Documentation &amp; Living documethtation
f -
Knowledge; Sharing Code comments &amp;

“ Refactoring README files

Future-Proof
Software

Technology Management

Use of up-to-date tools &amp; languages

———— |

Architectural Strategies

Layered architecture

Microservices / Serviceoriented

design

Scalable infrastructure (cloud-native)

Open standards and protocols

Long-Term Vision

Evolvability over time

Alignment with enterprise architecture
Stakehoider alignment &amp; feedback loops
Tooling flexibility

Plugin or component-based

systems</pre>

## Slide 34 {#slide-34}

**The Anatomy of a Future-Proof System - Business value Primary Properties - Changeability - Dependabi** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L12-034.webp" loading="lazy" alt="Lecture 12, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Anatomy of a Future-Proof System

- Business value
Primary Properties - Changeability

- Dependability

Future-Proof
Software

(Note: These MUST be improved
during every single evolution cycle).

Secondary Properties —— - Domain-specific requirements

(Note: These must only be made as
good as necessary).

A) NotebookLM</pre>

## Slide 35 {#slide-35}

**Architecture smells derived from metrics to estimate sustainability of architecture knowledge** · Extraction: native

<details><summary>View source slide 35</summary><img src="../../assets/slides/L12-035.webp" loading="lazy" alt="Lecture 12, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Architecture smells derived from metrics to 
estimate sustainability of architecture knowledge</pre>

## Slide 36 {#slide-36}

**The Core Metrics of Adaptation Changeability Defined as a low resistance to change. Allows quick and** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L12-036.webp" loading="lazy" alt="Lecture 12, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Core Metrics of Adaptation

Changeability

Defined as a low resistance to
change. Allows quick and cost-
effective adaptations. High
resistance guarantees high costs
and delayed time-to-market.

Dependability

A highly variable concept
depending on the application
area. A composition of various
quality-of-service properties
essential for trust.</pre>

## Slide 37 {#slide-37}

**Sustainability and Technical Quality • Sustainability and technical quality are two sides of the sam** · Extraction: native

<details><summary>View source slide 37</summary><img src="../../assets/slides/L12-037.webp" loading="lazy" alt="Lecture 12, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainability 
and Technical 
Quality
• Sustainability and technical quality are two sides 
of the same coin.
• Technical quality is a precondition for 
changeability, maintainability, testability and 
extensibility.
• Technical quality can be measured using 
software metrics
• Bad technical quality can be captured by 
software smells (anti-patterns)
• Investments in technical quality only pay off in 
the medium and long term
37</pre>

## Slide 38 {#slide-38}

**Managed evolution of future-proof systems • Controlled evolution to future-proof systems • Requires ** · Extraction: native

<details><summary>View source slide 38</summary><img src="../../assets/slides/L12-038.webp" loading="lazy" alt="Lecture 12, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Managed 
evolution of 
future-proof 
systems
• Controlled evolution to future-proof systems
• Requires having a strategy with the following 
characteristics:
• 1. Business value, changeability, and 
dependability are continuously improved;
• 2. Business value, changeability, and 
dependability are expressed and tracked by 
reliable software metrics;
• 3. All (other) quality attributes are maintained as 
good as necessary;
• 4. The system evolves in adequate, risk-
controlled steps.</pre>

## Slide 39 {#slide-39}

**Changeability The Path of Managed Evolution A successful future-proof strategy requires: |. Continuo** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L12-039.webp" loading="lazy" alt="Lecture 12, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Changeability

The Path of Managed Evolution

A successful future-proof
strategy requires:
|. Continuous improvement of

value, changeability, and
dependability.

2. Tracking via reliable software
metrics.

3. Evolution in adequate, risk-
controlled steps.</pre>

## Slide 40 {#slide-40}

**“The Trajectory to Death” in Playfair Display 4 State of Unmanageability = Death (Petrification). Ch** · Extraction: ocr

<details><summary>View source slide 40</summary><img src="../../assets/slides/L12-040.webp" loading="lazy" alt="Lecture 12, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">“The Trajectory to Death” in Playfair Display

4

State of Unmanageability
= Death (Petrification).

Changeability

Business Value

Without managed evolution, systems lose their ability to change,
ultimately freezing and dying despite attempts to add business value.</pre>

## Slide 41 {#slide-41}

**How to Achieve Software Sustainability? • Sustainability cannot be achieved without the implementati** · Extraction: native

<details><summary>View source slide 41</summary><img src="../../assets/slides/L12-041.webp" loading="lazy" alt="Lecture 12, slide 41; machine-readable transcription follows below."></details>

<pre class="slide-transcript">How to 
Achieve 
Software 
Sustainability?
• Sustainability cannot be achieved without the 
implementation of good practice rules and guidelines
• Achieving sustainability requires effort and this effort 
needs to be considered in planning.
• Typically, it is sufficient to spend about 20% of the 
time available in each iteration on sustainability.
• By investing a relatively small additional effort today 
a huge future cost can be avoided.
• On the short term, building sustainable software 
costs more. 
• On the long term it can reduce the overall cost of 
a project by more than 50%.</pre>

## Slide 42 {#slide-42}

**Sustainability &amp; evolution • Technical Debt and Erosion: • Poor practices lead to technical debt, un** · Extraction: native

<details><summary>View source slide 42</summary><img src="../../assets/slides/L12-042.webp" loading="lazy" alt="Lecture 12, slide 42; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainability 
&amp; evolution
• Technical Debt and Erosion:
• Poor practices lead to technical debt, undermine 
sustainability.
• Sustainable practices help mitigate risks and support 
evolution.
• Metrics and Monitoring:
• Both sustainability and evolution rely on metrics and 
monitoring to assess the health of the software.
• Measuring factors such as code quality, performance, 
and maintainability helps identify areas for 
improvement.</pre>

## Slide 43 {#slide-43}

**Sustainability &amp; evolution • Sustainable software supports smooth and effective evolution: • Softwar** · Extraction: native

<details><summary>View source slide 43</summary><img src="../../assets/slides/L12-043.webp" loading="lazy" alt="Lecture 12, slide 43; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Sustainability 
&amp; evolution
• Sustainable software supports smooth and effective 
evolution:
• Software evolution ensures that software remains 
sustainable.
• Focusing on sustainability can extend useful life of 
software.
• Perfective, Corrective &amp; Preventive evolution
• Evolution as a Means to Achieve Sustainability:
• Regular updates and continuous improvement for 
sustainability.
• Evolutionary practices help keep software aligned 
with current requirements and technologies.
• These practices prevent software from becoming 
obsolete.</pre>

## Slide 44 {#slide-44}

**Three Modes of System Evolution 1. Perfective Evolution Modifying software to improve functionality,** · Extraction: ocr

<details><summary>View source slide 44</summary><img src="../../assets/slides/L12-044.webp" loading="lazy" alt="Lecture 12, slide 44; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Three Modes of System Evolution

1. Perfective
Evolution

Modifying software to improve
functionality, integrate third-
party systems, and enhance

scalability/security.

2. Corrective
Evolution

Reactive modifications
performed after delivery to fix
discovered problems.

3. Preventive
Evolution

Proactive modifications (like
refactoring or architectural
improvements) to detect and fix
latent faults before they break
the system.</pre>

## Slide 45 {#slide-45}

**Three Modes of System Evolution 1. Perfective Evolution Modifying software to improve functionality,** · Extraction: ocr

<details><summary>View source slide 45</summary><img src="../../assets/slides/L12-045.webp" loading="lazy" alt="Lecture 12, slide 45; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Three Modes of System Evolution

1. Perfective
Evolution

Modifying software to improve
functionality, integrate third-
party systems, and enhance

scalability/security.

2. Corrective
Evolution

Reactive modifications
performed after delivery to fix
discovered problems.

3. Preventive
Evolution

Proactive modifications (like
refactoring or architectural
improvements) to detect and fix
latent faults before they break
the system.</pre>

## Slide 46 {#slide-46}

**Three Modes of System Evolution 1. Perfective Evolution Modifying software to improve functionality,** · Extraction: ocr

<details><summary>View source slide 46</summary><img src="../../assets/slides/L12-046.webp" loading="lazy" alt="Lecture 12, slide 46; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Three Modes of System Evolution

1. Perfective
Evolution

Modifying software to improve
functionality, integrate third-
party systems, and enhance

scalability/security.

2. Corrective
Evolution

Reactive modifications
performed after delivery to fix
discovered problems.

3. Preventive
Evolution

Proactive modifications (like
refactoring or architectural
improvements) to detect and fix
latent faults before they break
the system.</pre>

## Slide 47 {#slide-47}

**Concrete Rules for Sustainable Projects — &amp; Cycle-Free eat 2 Package Architecture AON Se LCG ao ; Si** · Extraction: ocr

<details><summary>View source slide 47</summary><img src="../../assets/slides/L12-047.webp" loading="lazy" alt="Lecture 12, slide 47; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Concrete Rules for Sustainable Projects

—
&amp;

Cycle-Free eat 2 Package
Architecture AON Se LCG ao ; Size &lt; 50
Average Component Maximum

Down to the Dependency (for 500 Maximum lines of cyclomatic Maximum
subsystem level. compilation units). code per file. complexity per types/classes per
method. package.</pre>

## Slide 48 {#slide-48}

**Quality is the Ultimate Mitigation Strategy - Sustainability and technical quality are two sides of ** · Extraction: ocr

<details><summary>View source slide 48</summary><img src="../../assets/slides/L12-048.webp" loading="lazy" alt="Lecture 12, slide 48; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Quality is the Ultimate Mitigation Strategy

- Sustainability and technical quality
are two sides of the same coin.

- Quality guarantees cost-efficient
maintenance and shields systems
against obsolescence.

- Strict adherence to engineering
practices—avoiding anti-patterns and
code smells—is the only way to
ensure a system remains future-proof.</pre>

## Slide 49 {#slide-49}

**Summary • Sustainability is the ability for cost-efficient software maintenance and evolution • Sust** · Extraction: native

<details><summary>View source slide 49</summary><img src="../../assets/slides/L12-049.webp" loading="lazy" alt="Lecture 12, slide 49; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Summary
• Sustainability is the ability for cost-efficient software 
maintenance and evolution
• Sustainability is part of software quality - quality 
determines sustainability
• Sustainability has the same aims as software 
maintenance – develop systems that are resilient 
(dependable), can be used very long and are easy to 
change if needed (future-proof)
• Sustainability problems can be mitigated by good 
engineering practice (using design patterns, avoiding 
code smells &amp; anti-patterns)
• Software sustainability is gaining importance, but lack 
of guidelines and standards hinders integration into 
software engineering</pre>

## Slide 50 {#slide-50}

**Suggested reading Future-Proof Software-Systems Carola Lilienthal Sustainable Software Architecture ** · Extraction: ocr

<details><summary>View source slide 50</summary><img src="../../assets/slides/L12-050.webp" loading="lazy" alt="Lecture 12, slide 50; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Suggested reading

Future-Proof
Software-Systems

Carola Lilienthal

Sustainable
Software
Architecture

Anadya Deb

Annoauniaaenannnniatnaansaniiny

Lilienthal, Carola. 2019.

Sustainable Software
Architecture: Analyze and
Reduce Technical Debt

Frank J. Furrer. 2019.

Future-Proof Software-
Systems: A Sustainable
Evolution Strategy</pre>

