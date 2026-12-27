# Lecture 5 · Source reference

**Source:** Lecture 5. Object oriented software metrics (2026).pdf. **Pages:** 40.

[Read the textbook chapter](../lectures/lecture-05.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Object- and Service-Oriented Software Metrics Robertas Damaševičius robertas.damasevicius@polsl.pl 1** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L05-001.webp" loading="lazy" alt="Lecture 5, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Object- and Service-Oriented 
Software Metrics
Robertas Damaševičius 
robertas.damasevicius@polsl.pl
1</pre>

## Slide 2 {#slide-2}

**The Architecture of Quality Requires Multi-Layer Measurement Software quality is not a single number** · Extraction: ocr

<details><summary>View source slide 2</summary><img src="../../assets/slides/L05-002.webp" loading="lazy" alt="Lecture 5, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Architecture of Quality
Requires Multi-Layer

Measurement

Software quality is not a
single number.

It requires distinct
diagnostic scanners for
different layers of
abstraction. To ensure
maintainability, an
architect must measure
everything from the
psychological complexity
of a single function to the
overarching dependencies
of the entire system.

r— 4.System —__—_—— &gt;&#93;

(Holistic: maintainability,
evolution)

3. Package ———&#93;
(Macro: modules,
dependencies)

2. Class &lt;————
(Component: objects,
inheritance)

1. Function ——— &#93;
(Micro: lines of code,
flow)</pre>

## Slide 3 {#slide-3}

**Layer 2 | Object-Oriented Structure: Size and Inheritance Root Class Number of Children (NOC): NOM: ** · Extraction: ocr

<details><summary>View source slide 3</summary><img src="../../assets/slides/L05-003.webp" loading="lazy" alt="Lecture 5, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 2 | Object-Oriented Structure: Size and Inheritance

Root Class Number of Children (NOC):
NOM: 10 Number of classes inherited
Hierarchy Nesting Level (HNL) / directly from a specific class.

Depth of Inheritance Tree (DIT):

The longest path from the root

class to the inherited class. St
Class A Class B Class C

NOM: 5 NOM: 3 NOM: 4

Class A.1 Class A.2 Class C.1
NOM: 2 NOM: 1 NOM: 2

A TRIPWIRE: DIT &gt; 4 ClassA11&#93;Q Number of Methods (NOM):

The Inheritance Trade-off: Deep trees promote NOM: 6 *CCCoCrT Total methods per class.
code reuse but severely compromise
encapsulation and increase overall code density.</pre>

## Slide 4 {#slide-4}

**Layer 2 | The C-K Metrics: Balancing Coupling and Cohesion 1 | Weighted Methods per Class (WMC): Ave** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L05-004.webp" loading="lazy" alt="Lecture 5, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 2 | The C-K Metrics: Balancing Coupling and Cohesion

1 | Weighted Methods per Class (WMC): Average methods weighted by complexity.

Coupling Between Objects (CBO): Number of distinct coupled classes. Target: Keep low.
Response for a Class (RFC): Methods invokable in response to a received message. Target: Keep low.

Lack of Cohesion Methods (LCOM): Number of disjoint method pairs. Target: Keep low (aim for high cohesion).</pre>

## Slide 5 {#slide-5}

**The Refactoring Dashboard: When to Intervene NASA Refactoring Rules Refactoring is required if at le** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L05-005.webp" loading="lazy" alt="Lecture 5, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Refactoring Dashboard: When to Intervene

NASA Refactoring Rules

Refactoring is required if at least TWO of

Lorenz Rules of Thumb

Rules of Thumb and

the following conditions are met:

WMC &gt; 100
GBO&gt;)5

RFC &gt; 100
NOM &gt; 40

RFC &gt; 5 x NOM

Metric

Average
Method Size

Average
Methods per
Class

Instance
Variables per
Class

Comments
&lt; 24 LOC (for C++)

&lt; 20 (Bigger averages indicate
too much responsibility in too
few classes)

&lt; 6 (More variables indicate
the class is doing more than it
should)</pre>

## Slide 6 {#slide-6}

**Threshold values of metrics TABLE 12.1. OO Metrics and Rules of Thumb Recommended by Lorenz (1993) M** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L05-006.webp" loading="lazy" alt="Lecture 5, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Threshold values of metrics

TABLE 12.1.

OO Metrics and Rules of Thumb Recommended by Lorenz (1993)

Metric

Rules of Thumb and Comments

1. Average Method Size (LOC)

2. Average Number of Methods per
Class

3. Average Number of Instance Variables
per Class

4. Class Hierarchy Nesting Level (Depth
of Inheritance Tree, DIT)

Should be less than 8 LOC for Smalltalk
and 24 LOC for C++

Should be less than 20. Bigger averages
indicate too much responsibility in too few
classes.

Should be less than 6. More instance var-
iables indicate that one class is doing more
than it should.

Should be less than 6, starting from the
framework classes or the root class.</pre>

## Slide 7 {#slide-7}

**Layer 3 | Package Architecture: Vulnerability vs. Responsibility Afferent Coupling (Ca) Efferent Cou** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L05-007.webp" loading="lazy" alt="Lecture 5, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 3 | Package Architecture: Vulnerability vs. Responsibility

Afferent Coupling (Ca) Efferent Coupling (Ce)

Package A

External Block 4

External Block 5

External Block 6

External Block 1

External Block 2

External Block 3

Efferent Coupling (Ce): Outgoing Afferent Coupling (Ca): Incoming
The number of classes inside the package that The number of external packages that depend
depend on classes outside the package. This on classes inside this package. This measures
measures the VULNERABILITY of the package the RESPONSIBILITY of the package.

to external changes.</pre>

## Slide 8 {#slide-8}

**Efferent Coupling (Ce) 8 • Assess the relationships between classes. • Number of classes in a given ** · Extraction: native

<details><summary>View source slide 8</summary><img src="../../assets/slides/L05-008.webp" loading="lazy" alt="Lecture 5, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Efferent 
Coupling 
(Ce)
8
• Assess the relationships between classes. 
• Number of classes in a given package, which 
depends on the classes in other packages. 
• Allows us to assess the vulnerability of a 
package due to the changes to the package 
on which it depends.</pre>

## Slide 9 {#slide-9}

**Afferent Coupling (Ca) 9 • Evaluate other types of dependencies between package, inbound dependencie** · Extraction: native

<details><summary>View source slide 9</summary><img src="../../assets/slides/L05-009.webp" loading="lazy" alt="Lecture 5, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Afferent 
Coupling 
(Ca)
9
• Evaluate other types of dependencies 
between package, inbound dependencies. 
• Assess the vulnerability of the remaining 
packages to changes in the package under 
analysis.</pre>

## Slide 10 {#slide-10}

**Layer 3 | Calculating Instability and Abstractness (oo) 0.5 1 PLE tae 1 Instability (I) 1 (Ca + Ce) ** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L05-010.webp" loading="lazy" alt="Lecture 5, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 3 | Calculating Instability and Abstractness

(oo)

0.5 1 PLE tae
1 Instability (I) 1 (Ca + Ce)
0 = Highly Stable 1 = Highly Unstable
(Hard to change due to high responsibility). (Easy to change, high maintenance needs).
0 0.5 1 EE fd
j Abstractness (A) \ (Nc + Na)

0 = Fully Specific / Concrete. 1 = Fully Abstract.

Stable packages should be abstract. Unstable packages

should be concrete and easily replaceable.</pre>

## Slide 11 {#slide-11}

**The Map of Architectural Risk The Goal Keep the distance (D) from the Main Sequence as low as possib** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L05-011.webp" loading="lazy" alt="Lecture 5, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Map of Architectural Risk

The Goal

Keep the distance (D) from the Main
Sequence as low as possible. Good
maintainability lives on this line.

ir The Zone of
Uselessness

Abstract

0.8

bd } Bottom Left (I=0, A=0):

The Zone of Pain

Packages here are highly stable
(depended upon) but entirely concrete.
They are rigid, inflexible, and extremely
difficult to modify.

0.5
0.4

Abstractness (A)

0.2

The Zone
of Pain

&quot; Top Right (I=1, A=1):
The Zone of Uselessness
Packages here are totally abstract but

have no incoming dependencies. They
(¢) 0.2 0.4/0.5). 0:6 0.8 1 are a waste of programmer time—features

Stable Instability (I) Unstable no one uses.

Concrete</pre>

## Slide 12 {#slide-12}

**Distance from the main sequence 12 • The D metric should be as low as possible to keep components cl** · Extraction: native

<details><summary>View source slide 12</summary><img src="../../assets/slides/L05-012.webp" loading="lazy" alt="Lecture 5, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Distance from 
the main 
sequence
12
• The D metric should be as low as possible to 
keep components close to the main sequence. 
• A = 0 and I = 0, package is stable and concrete, 
pachage is inflexible and can not be expanded;
• A = 1 and I = 1, the abstract package must have 
some connection to the outside in order to 
create an instance that implements the function 
defined by the abstract classes in this package</pre>

## Slide 13 {#slide-13}

**Layer 4 | System-Wide Data Flow and Structural Complexity Module A }E2C2! Data) Module B Global Data** · Extraction: ocr

<details><summary>View source slide 13</summary><img src="../../assets/slides/L05-013.webp" loading="lazy" alt="Lecture 5, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 4 | System-Wide Data Flow and Structural Complexity

Module A }E2C2! Data) Module B Global Data Module C
Fan-out Structure Fan-out

Local Data

Information Flow Complexity | Structural Metrics Triex Index (TI)

_ M10 A

no-1

High complexity is mitigated by System complexity C(i) is the sum of
breaking down software into smaller Structural complexity S(i) and Data (1) TRIPWIRE: Tl &gt; n? is considered
modules to reduce dependencies. complexity D(|). bad; TI &lt; nis good.

I(M) = length(M) * fan_in(M) c(i) = S(i) + D(i)

* (fan_out(M))? TI</pre>

## Slide 14 {#slide-14}

**Layer 4 | System-Wide Data Flow and Structural Complexity Module A }E2C2! Data) Module B Global Data** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L05-014.webp" loading="lazy" alt="Lecture 5, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 4 | System-Wide Data Flow and Structural Complexity

Module A }E2C2! Data) Module B Global Data Module C
Fan-out Structure Fan-out

Local Data

Information Flow Complexity | Structural Metrics Triex Index (TI)

_ M10 A

no-1

High complexity is mitigated by System complexity C(i) is the sum of
breaking down software into smaller Structural complexity S(i) and Data (1) TRIPWIRE: Tl &gt; n? is considered
modules to reduce dependencies. complexity D(|). bad; TI &lt; nis good.

I(M) = length(M) * fan_in(M) c(i) = S(i) + D(i)

* (fan_out(M))? TI</pre>

## Slide 15 {#slide-15}

**Layer 4 | System-Wide Data Flow and Structural Complexity Module A +202! 288.) Module B I ietobaibat** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L05-015.webp" loading="lazy" alt="Lecture 5, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 4 | System-Wide Data Flow and Structural Complexity

Module A +202! 288.) Module B I ietobaibatal | Module C
structure

Local Data

Information Flow Complexity | Structural Metrics Triex Index (TI)

_ Tino

ne-1
High complexity is mitigated by System complexity C(i) is the sum of

breaking down software into smaller Structural complexity S(i) and Data (1) TRIPWIRE: Tl &gt; n?is considered
modules to reduce dependencies. complexity D(i). bad; Tl &lt; nis good.

A) NotebookLM

I(M) = length(M) * fan_in(M) C(i) = S(i) + D(i)

* (fan_out(M) )? TI</pre>

## Slide 16 {#slide-16}

**The Ultimate Synthesis: The Maintainability Index (MI) Halstead Volume (Vv) Cyclomatic Complexity (G** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L05-016.webp" loading="lazy" alt="Lecture 5, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Ultimate Synthesis: The Maintainability Index (MI)

Halstead
Volume
(Vv)

Cyclomatic
Complexity
(G)

Maintainability
Index Formula

MI = 171 - 5.2 * In(V)
- 0.23 *G
- 16.2 * Ln(LOC)

Low Good
Maintainability Maintainability

0-9 9 20-100

Comment
Percentage
(CM)

The Maintainability Index summarizes all preceding structural and syntactic metrics into a
single trackable health score used by modern dashboards and tools like Visual Studio.</pre>

## Slide 17 {#slide-17}

**Layer 4 | Tracking Evolution: The Maintainability Maturity Index (SMI) _ o IMI = Ss M SMI Score Mt =** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L05-017.webp" loading="lazy" alt="Lecture 5, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 4 | Tracking Evolution: The Maintainability Maturity Index (SMI)

_
o

IMI =
Ss M

SMI Score

Mt = Total modules in current version
Fa = Modules added

Fc = Modules replaced

Fd = Modules deleted

Time

SMI acts as a timeline metric. The value approaches 1.0 when a software
system stabilizes and requires fewer structural changes over time.</pre>

## Slide 18 {#slide-18}

**Testability SQMMA: The Holistic Quality Model Analyzability Stability Ayiqeabueyo Based on ISO 9126 ** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L05-018.webp" loading="lazy" alt="Lecture 5, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Testability

SQMMA: The Holistic Quality Model

Analyzability

Stability

Ayiqeabueyo

Based on ISO 9126 / ISO 25010 standards.
Weights are calculated using expert judgment
and AHP (Analytic Hierarchy Process).

¢ Analyzability: Influenced by Complexity,
Size, and Comments.

¢ Changeability: Influenced by Size,
Nesting, and Coupling.

¢ Stability: Influenced by Subclasses,
Coupling, and Hierarchies.

¢ Testability: Influenced by Complexity,
Communication, and Subclasses.

Maintainability is the weighted sum of
these four pillars.</pre>

## Slide 19 {#slide-19}

**SQMMA: Software Quality Model for Maintainability Analysis Quality Computation formulas Attributes A** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L05-019.webp" loading="lazy" alt="Lecture 5, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">SQMMA:
Software
Quality Model

for
Maintainability
Analysis

Quality

Computation formulas

Attributes
Analyzability | -0.39*CComplexity - 0.28*Size +
0.31*Comments - 0.32*Complexity -
0.32*MethodInheri
Changeability | -0.13*avgSize - 0.16*Nesting - 0.16*Coupling
- 0.13*LCohesion - 0.15*Hierarchies -
0.13*Polymorph - 0.14*MethodInheri
Stability -0.19*Subclasses - 0.21*Coupling -
0.20*Hierarchies - 0.18*EntExt -
0.21*Communication
Testability -0.23*CComplexity - 0.19*Nesting -

0.19*Communication - 0.18*Subclasses -
0.21*EffCoupling

Maintainability

0.27*Analyzability + 0.19*Changeability +
0.27*Stability + 0.27*Testability

Weights were calculated using expert judgment and AHP
(Analytic Hierarchy Process) method

19</pre>

## Slide 20 {#slide-20}

**The Architect’s Metrics Toolkit Metric Family Key Metrics Primary Objective Layer Function Package T** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L05-020.webp" loading="lazy" alt="Lecture 5, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Architect’s Metrics Toolkit

Metric Family Key Metrics Primary Objective

Layer

Function

Package

Tripwire / Red Flag

v(F) &gt; 10

DIT &gt; 4,WMC &gt; 100

High LCOM

High I + LowA
(Zone of Pain)

MI &lt; 10
(Red Zone)</pre>

## Slide 21 {#slide-21}

**The Architect’s Metrics Toolkit Metric Family Key Metrics Primary Objective Layer Function Package T** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L05-021.webp" loading="lazy" alt="Lecture 5, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Architect’s Metrics Toolkit

Metric Family Key Metrics Primary Objective

Layer

Function

Package

Tripwire / Red Flag

v(F) &gt; 10

DIT &gt; 4,WMC &gt; 100

High LCOM

High I + LowA
(Zone of Pain)

MI &lt; 10
(Red Zone)</pre>

## Slide 22 {#slide-22}

**Monolith SOA (Service-Oriented) Microservices Enterprise Service Bus The Paradigm Shift The Conseque** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L05-022.webp" loading="lazy" alt="Lecture 5, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Monolith SOA (Service-Oriented) Microservices

Enterprise Service Bus

The Paradigm Shift The Consequence The Problem

We evolved from monolithic Modules are no longer tightly Our architectural design evolved,
codebases to distributed coupled in a single executable; but our methods for evaluating
microservice networks. they are independent processes software health and cohesion were

communicating via endpoints. left behind in the monolithic era.</pre>

## Slide 23 {#slide-23}

**Image-only slide** · Extraction: ocr · **Review: sparse text**

<details><summary>View source slide 23</summary><img src="../../assets/slides/L05-023.webp" loading="lazy" alt="Lecture 5, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">No reliable text recovered; inspect the slide image.</pre>

## Slide 24 {#slide-24}

**The Measurement Paradigm Shift The Monolithic Era al) | Microservices-Based Systems (MBS) i&gt; Lines o** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L05-024.webp" loading="lazy" alt="Lecture 5, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Measurement Paradigm Shift

The Monolithic Era al) | Microservices-Based Systems (MBS)
i&gt; Lines of Code-(LOC) = &gt; Microservice Functional Density sss»
Fails to capture service = Measures TRUE SERVICE me =$&gt; i
boundaries. erry GRANULARITY. —.
fe -Number-of-Classes ( &gt; Business Context Purity
Ignores business context and cuss Evaluates DOMAIN
decentralization. (a) ALIGNMENT.
fe -Class Dependencies &gt; Shared Data Rate autonomy Inder 5/5
Misses network latency and Quantifies TRUE SERVICE CEN
distributed data coupling. ® AUTONOMY. fr

Insight: Traditional metrics measure size and syntax. Microservice

metrics must measure autonomy, modularity, and resilience.</pre>

## Slide 25 {#slide-25}

**The Measurement Gap Service-Oriented / Inter-Service Measurement Classes &amp; Network Interfaces &amp; Focu** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L05-025.webp" loading="lazy" alt="Lecture 5, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Measurement Gap

Service-Oriented /
Inter-Service

Measurement Classes &amp; Network Interfaces &amp;
Focus Attributes Parameters
Level of Internal External
Analysis (Codebase) (Between services)

Incompatible with Measures network
distributed API nodes. coupling, not internal
node health.

Legacy Monolithic

Diagnostic
Verdict

Most modern metrics evaluate how microservices talk to each other. We lack a

standardized way to measure the internal health of the microservice itself.</pre>

## Slide 26 {#slide-26}

**The 5-Dimensional Telemetry Framework 1. Domain Design (Goal-orientation, Boundaries, Size) 2. Data ** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L05-026.webp" loading="lazy" alt="Lecture 5, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The 5-Dimensional Telemetry Framework

1. Domain Design
(Goal-orientation, Boundaries, Size)

2. Data Design

(Encapsulation, Data Autonomy)

3. API Design

(Complexity, Resilience, Interoperability)

4. Communication
(Inter-partition routing, Message Persistence)

5. Essential Characteristics
(Coupling, Instability, Maintainability)</pre>

## Slide 27 {#slide-27}

**The Diagnostic Pipeline Step 1: Step 2: Step 3: Step 4: Step 5: Ingest Repo Map Telemetry Calculate ** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L05-027.webp" loading="lazy" alt="Lecture 5, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Diagnostic Pipeline

Step 1: Step 2: Step 3: Step 4: Step 5:
Ingest Repo Map Telemetry Calculate Nap Calculate Nop Derive Score
Connect to Parse code to Determine ratio Trace execution Average Nap and
codebase e.g., identify all defined of active vs. paths to find Nop to output the
GitHub Endpoints and dormant active vs. dormant final Cohesion
Operations endpoints operations

metric

The pipeline is static and non-invasive. It evaluates the architecture purely
through codebase analysis, independent of runtime traffic.</pre>

## Slide 28 {#slide-28}

**Domain Design: Finding the Goldilocks Zone Distributed Monoliths (Too bloated, low autonomy) A Nano-** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L05-028.webp" loading="lazy" alt="Lecture 5, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Domain Design: Finding the Goldilocks Zone

Distributed Monoliths
(Too bloated,
low autonomy)

A

Nano-Services
(Too granular, high
network overhead)

Service size and coupling

Metric Insight: MFD balances a service&#x27;s functional capabilities against its operational scope.

MFD = (W_f * Functionality) + (W_d * Data) + (W_c * Connections) + (W_a * Autonomy)

A high MFD indicates a densely packed service; a low MFD suggests an under-utilized, overly broad scope.</pre>

## Slide 29 {#slide-29}

**The Anatomy of Microservice Cohesion Microservice (M) Se a ee a ee ~ | —. | ! | | Th | Endpoints (Ap** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L05-029.webp" loading="lazy" alt="Lecture 5, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Anatomy of Microservice Cohesion

Microservice (M)
Se a ee a ee ~

| —.

|
! |
|
Th
|
Endpoints (Ap) a3 lL Operations (0)
Be

&#x27; Ny
, oo &lt;——Y— Functional Wiring (R)

A microservice is defined by the functional relationship between its exposed endpoints and
its internal operations. Bloat occurs when sockets and gears exist but are never triggered.</pre>

## Slide 30 {#slide-30}

**Data Design: Un-Tangling the Database Metric Insight: Shared Data Rate (SDR) measures the ratio of e** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L05-030.webp" loading="lazy" alt="Lecture 5, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Data Design: Un-Tangling the Database

Metric Insight: Shared Data Rate (SDR) measures the ratio of external data elements
accessed vs. total data elements used.

Data Tangling Diagram

State A: Complete Autonomy (SDR = 0) State B: Data Coupling Debt (SDR = 0.67)
Service 1 Service 2 Service 3
CREF
DB1 DB2 DB3

Diagnostic Rule: Aim for SDR -&gt; 0. High SDR values reveal hidden dependencies that destroy

service autonomy and make independent scaling impossible.</pre>

## Slide 31 {#slide-31}

**H e HH 4 Metric Insight: The API Resilience Index API Design: The Resilience Shield Pee ae handle an** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L05-031.webp" loading="lazy" alt="Lecture 5, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">H e HH 4 Metric Insight: The API Resilience Index
API Design: The Resilience Shield Pee ae
handle and recover from cascading
failures.

Architecual core

Retries (w/ Exponential Backoff) - 1pt
Rate Limiting - 2pts

Circuit Breakers - 2pts

(Weighted Sum of Implemented Resilience Features) &quot; .
= gl B An API without these layers is a naked

(Total Possible Features) entry point for system-wide outages.

ARI</pre>

## Slide 32 {#slide-32}

**Metric 1: Endpoint Efficiency (Nap) ©@® (Active/Used Endpoints, W) ©@©®© (Total Defined Endpoints, A** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L05-032.webp" loading="lazy" alt="Lecture 5, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Metric 1: Endpoint Efficiency (Nap)

©@® (Active/Used Endpoints, W)
©@©®© (Total Defined Endpoints, Ap)

= Nap

Definition Diagnostic Meaning

The ratio of actively used communication A score approaching 0 indicates a service

endpoints to the total endpoints exposing numerous dead or legacy routes. A
programmed into the service. score of 1.0 means every open port has a
purpose.</pre>

## Slide 33 {#slide-33}

**Metric 2: Operational Efficiency (Nop) String showPosts(Model model) { model. addAttribute( , postsS** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L05-033.webp" loading="lazy" alt="Lecture 5, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Metric 2: Operational Efficiency (Nop)

String showPosts(Model model) {
model. addAttribute( , postsService.getPosts());

5 @ | eo oe: e (Accessed Operations, Mu)

(Total Operations, 0)

@HystrixCommand(fallbackMethod=&quot;defaultPosts&quot;, commandProperties={
@HystrixProperty (name=&quot;circuitBreaker.errorThresholdPercentage&quot;, value=&quot;10&quot;),
five br Depropaniy (ieie  eMcud ahaa kebe = Lene nena nl a Tsapancs alue=&quot;10&quot;),

= Nop

Diagnostic Meaning

A score approaching 0 indicates severe code
triggered by a petition to the total operations bloat—the microservice is carrying excess
contained in the microservice codebase internal logic that is never utilized by its

: endpoints.

Definition
The ratio of internal methods/functions actually</pre>

## Slide 34 {#slide-34}

**The Intra-Service Cohesion Score Nap + Nop 2 Cohesion = Critical/Dead: A poorly Bloated: Carrying un** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L05-034.webp" loading="lazy" alt="Lecture 5, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Intra-Service Cohesion Score

Nap + Nop
2

Cohesion =

Critical/Dead: A poorly Bloated: Carrying unused Perfectly Cohesive: Exact
designed service that is largely operations or dead routes. endpoints for exact tasks.
unutilized. Needs restructuring. Lean and purposeful.

By averaging endpoint efficiency and operational efficiency, we derive a single, actionable
health score for any microservice, regardless of its underlying language or platform.</pre>

## Slide 35 {#slide-35}

**&gt;| Target Service Source Service Unnecessary Fields Data Exposure Efficiency (DEE) Inter-Partition C** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L05-035.webp" loading="lazy" alt="Lecture 5, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&gt;| Target Service

Source Service

Unnecessary Fields

Data Exposure Efficiency (DEE) Inter-Partition Call Percentage (ICP)
Measures the balance between DTO granularity Assesses service independence by quantifying
and unnecessary data exposure. outbound network calls.

DEE = 1 - (Unnecessary Fields / Total Fields) High ICP = High latency risk.</pre>

## Slide 36 {#slide-36}

**Essential Characteristics: The Gravity of Instability Coupling Between Microservices (CBM) A strict ** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L05-036.webp" loading="lazy" alt="Lecture 5, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Essential Characteristics: The Gravity of Instability

Coupling Between Microservices (CBM)

A strict count of unique outbound interactions.
High CBM equals a highly brittle service.

Instability Index (1)
I = Ce / (Ca + Ce)

(Ca = Incoming dependencies, Ce = Outgoing
dependencies).

A value closer to 1 indicates a service highly
susceptible to changes from external failures.</pre>

## Slide 37 {#slide-37}

**DIMENSION TARGET QUALITY KEY METRICS : Autonomy &amp; MFD, Business Context i Domain Goal-Orientation Pu** · Extraction: ocr

<details><summary>View source slide 37</summary><img src="../../assets/slides/L05-037.webp" loading="lazy" alt="Lecture 5, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">DIMENSION TARGET QUALITY KEY METRICS
: Autonomy &amp; MFD, Business Context
i Domain Goal-Orientation Purity (BCP)

HB Data Data Encapsulation Shared Data Rate (SDR)

Inter-Partition Calls (ICP),
Data Exposure (DEE), SMP

HB Communication Interoperability

b we NPE, NCE, API Resilience
API Complexity &amp; Resilience Index (ART)

Maintainability &amp; Coupling (CBM), Instability

M@ Essential Evolvable Index (I)</pre>

## Slide 38 {#slide-38}

**The Refactoring Matrix = eG z The Over-Exposed Node The Lean Node Action: Prune dead HTTP routes Act** · Extraction: ocr

<details><summary>View source slide 38</summary><img src="../../assets/slides/L05-038.webp" loading="lazy" alt="Lecture 5, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Refactoring Matrix

=
eG
z

The Over-Exposed Node The Lean Node

Action: Prune dead HTTP routes Action: Maintain and scale.
and unused API gateways.

The Monolithic Remnant The Heavy Node

Action: Total architectural tear-down. Action: Delete deprecated internal logic
and unused helper classes.

Operational Efficiency (Nop)
(Burnt Orange JetBrains Mono)

°
=

Low Endpoint Efficiency (Nap) High

Language is irrelevant. Whether built in Java, C#, or JS, cohesion degradation stems entirely
from poor architectural design or leftover legacy code from evolving system requirements.</pre>

## Slide 39 {#slide-39}

**Implementing the Cohesion Framework Q © co Diagnostic Auditing Targeted Refactoring CI/CD Integratio** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L05-039.webp" loading="lazy" alt="Lecture 5, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Implementing the Cohesion Framework

Q © co

Diagnostic Auditing Targeted Refactoring CI/CD Integration
Run the Nap/Nop pipeline Stop guessing where tech Establish a cohesion
before migrating any debt lives. Use cohesion threshold (e.g., &gt;@.85) as
monolithic code to ensure scores &lt; 1.0 to a quality gate in your
newly extracted pinpoint exactly which deployment pipelines to
microservices aren&#x27;t microservices require prevent architectural
carrying legacy bloat. code deletion or degradation over time.

endpoint pruning.

True microservices aren&#x27;t just small—they are cohesive. A service with a cohesion

score of 1.0 does exactly what it is designed to do, and nothing else.</pre>

## Slide 40 {#slide-40}

**Object- and Service-Oriented Software Metrics Measuring What Matters. Improving What Counts. | Funct** · Extraction: ocr

<details><summary>View source slide 40</summary><img src="../../assets/slides/L05-040.webp" loading="lazy" alt="Lecture 5, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Object- and Service-Oriented Software Metrics

Measuring What Matters. Improving What Counts.

| Function Level Class Level (C-K Metrics) Cless Cohesion

Goal

Quantify quality.
Control complexity.
Improve maintainability.

G

Package / Architecture Level

Focus

Package dependencies and
architectural balance.

+ Efferent Coupling (Ce)

+ Afferent Coupling (Ca)

+ Instability (I) = Ce / (Ca + Ce)

* Abstractness (A) = Na / (Nc + Na)

+ Distance from Main Sequence D = |A + | - 1)

Minimize distance to main sequence.

Red Flag
High | + Low A (Zone of Pain)

Triex Index (TI)

Measures overall
interaction complexity.

‘il

Good if Tl &lt;n
Bad if Tl &gt; n?

Architecture Evolution

| Focus @ Focus Focus a.
&lt;/&gt; compesty of ncvigua a Design quality of classes Coherence of methods TT
functions and procedures. and their interactions. within a class.
| Key Metrics Key Metrics Key Metric Kay Metrics
+ Cyclomatic Complexity (v(F)) + WMC - Weighted Methods per Class « LCOM - Lack of Cohesion
| d :
+ Halstead Metrics (V, D, E) * CBO - Coupling Between Objects of Methods
+ DIT~ Depth of inheritance Tree
+ RFC ~ Response for a Class
Objective Objective Objective Objective
Keep complexity low. Keep metrics low (trade-offs in DIT). Keep cohesion high.
Tripwire Tripwires Red Flag
kK MF) &gt; 10 DIT&gt;4 | WMC&gt;100 High LCOM
r
System-Level: Data Flow &amp; Structural Complexity Information Flow Structural
. Complexity Complexity
focal Hibs iedlerty C{) = sq) + DG
Module A Data Module B Global Data Module C_ ~ (Structure + Data)
&#91;Fence | Structure &quot;Fou KD
t Lecaat t x
Keep Low Keep Balanced
System Maintainabilty Maintainability Model (S@MMA) Key Takeaways

+ Maintainability Index (MI)
+ Maintainability Maturity Index (SMI)

e:0@:0:0

‘Analyzabilty —Changeabity Stability Testability

Objective: Koop maintainability high (© Coatrets ewan dspancencio:
© Monitor tends, not just thresholds.
(Overall Maintainabilty = 5 (weight x pillar score)

By Ped Zone: MI &lt; 10
\Welghts derived using expert judgment &amp; AHP (nati Herarcy Process)

6&amp;6 Metrics don’t replace judgment — they inform it. Use them to build simple, stable and evolvable software.

@ Measure atthe right layer forthe right purpose

@ Balance coupling, cohesion and abstraction,

© Good metrics drive better design decisions.

Monolith
Focus on internal
structure &amp; modules.

&amp; SOA
Focus on servict
contracts &amp; integration.
i)

Microservices
Focus on loose coupling,
independence &amp; resilience.</pre>

