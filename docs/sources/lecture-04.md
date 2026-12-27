# Lecture 4 · Source reference

**Source:** Lecture 4. Software quality evaluation and metrics (2025).pdf. **Pages:** 33.

[Read the textbook chapter](../lectures/lecture-04.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Software quality and quality metrics Robertas Damaševičius robertas.damasevicius@polsl.pl 1** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L04-001.webp" loading="lazy" alt="Lecture 4, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software quality and 
quality metrics
Robertas Damaševičius 
robertas.damasevicius@polsl.pl
1</pre>

## Slide 2 {#slide-2}

**ISO 9001: Definition of Quality • ‘The totality of characteristics of an entity that bear on its abi** · Extraction: native

<details><summary>View source slide 2</summary><img src="../../assets/slides/L04-002.webp" loading="lazy" alt="Lecture 4, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">ISO 9001: Definition of Quality
• ‘The totality of characteristics of an entity that bear 
on its ability to satisfy stated and implied needs’ 
Software Product
Should fullfill
has
characteristics
requirements
Is related to
(contributes to the fulfillments)</pre>

## Slide 3 {#slide-3}

**The Motivation for Measurement Objective Assessment Moving from subjective developer Optimization op** · Extraction: ocr

<details><summary>View source slide 3</summary><img src="../../assets/slides/L04-003.webp" loading="lazy" alt="Lecture 4, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Motivation for Measurement

Objective Assessment
Moving from subjective developer

Optimization opinions to verifiable, quantitative data.

Highlighting exact architectural
bottlenecks to focus engineering
refactoring efforts.

Benchmarking

Calibrating internal codebases
against external industry standards
and past projects.

Quality Control

Active, continuous monitoring
throughout the entire software
development lifecycle.

Predictability

Analyzing historical code data to
mathematically forecast future
system outcomes.</pre>

## Slide 4 {#slide-4}

**The Macro Standard: Evolution of ISO Frameworks Legacy: ISO 9126 Modern: SQuaRE (ISO 25010) Efficien** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L04-004.webp" loading="lazy" alt="Lecture 4, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Macro Standard: Evolution of ISO Frameworks

Legacy: ISO 9126 Modern: SQuaRE (ISO 25010)

Efficiency
Portability

SQuaRE Framew</pre>

## Slide 5 {#slide-5}

**The Macro Standard: Evolution of ISO Frameworks Legacy: ISO 9126 Modern: SQuaRE (ISO 25010) Efficien** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L04-005.webp" loading="lazy" alt="Lecture 4, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Macro Standard: Evolution of ISO Frameworks

Legacy: ISO 9126 Modern: SQuaRE (ISO 25010)

Efficiency
Portability

SQuaRE Framew</pre>

## Slide 6 {#slide-6}

**source code measurements product properties ay | bu pication —\X Analysability ®t XL a TB ent size d** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L04-006.webp" loading="lazy" alt="Lecture 4, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">source code measurements product properties

ay | bu pication —\X Analysability ®t
XL
a TB ent size donot (So Wok
eg : qa
TE &gt;| Mocsie counting Reusability koko

* Systems and Software Quality Requirements and

ISO / IEC 25010: Evaluation (SQuaRE)

* Quality in use model: 5 characteristics that depend

20 1 1 (SQua Re) on the performance of the product

© Product quality model: 8 characharacteristics that
link static and dynamic characteristics of systems</pre>

## Slide 7 {#slide-7}

**Quality Characteristics • A quality characteristic is a measurable or verifiable feature of a system** · Extraction: native

<details><summary>View source slide 7</summary><img src="../../assets/slides/L04-007.webp" loading="lazy" alt="Lecture 4, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Quality 
Characteristics
• A quality characteristic is a measurable or verifiable 
feature of a system that is used to assess how well 
the system meets the needs of stakeholders.
• Functionality: software provides functions that meet stated 
and implied needs when used under specified conditions.
• Reliability: ability to maintain its level of performance under 
stated conditions for a stated period of time.
• Usability: effort needed for use, and on the individual 
assessment of such use.
• Efficiency: relationship between software performance and 
the amount of resources used
• Maintainability: software can be modified to correct faults, 
improve performance, or adapt to a changed environment.
• Portability: ability to be transferred to another environment
• A quality requirement is a specification of acceptable 
values of a quality attribute.
• Quality attributes should be:
• Objective
• Sufficiently detailed</pre>

## Slide 8 {#slide-8}

**Quality Attributes 8 Attribute Description Performance How fast does it respond or execute? Availabi** · Extraction: native

<details><summary>View source slide 8</summary><img src="../../assets/slides/L04-008.webp" loading="lazy" alt="Lecture 4, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Quality 
Attributes
8
Attribute
Description
Performance
How fast does it respond or execute?
Availability
Is it available when and where I need to use it?
Safety
How well does it protect against damage?
Usability
How easy it is for people to learn and use?
Interoperability
How easily does it interconnect with other 
systems?
Integrity
Does it protect against unauthorized access and 
data loss?
Installability
How easy is it to correctly install the product?
Robustness
How well does it respond to unexpected operating 
conditions?
Reliability
How long does it run before experiencing a failure?
Recoverability
How quickly can the user recover from a failure?</pre>

## Slide 9 {#slide-9}

**Quality Attributes 9 Attribute Description Efficiency How well does it utilize processor capacity, d** · Extraction: native

<details><summary>View source slide 9</summary><img src="../../assets/slides/L04-009.webp" loading="lazy" alt="Lecture 4, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Quality 
Attributes
9
Attribute
Description
Efficiency
How well does it utilize processor capacity, disk 
space, memory, bandwidth, and other resources?
Flexibility
How easily is it to modify functionality / UI?
Maintainability
How easy is it to correct defects or make changes?
Portability
How easily can it be made to work on other 
platforms?
Reusability
How easily can we use components in other 
systems?
Scalability
How easily can I add more users, servers, or other 
extensions?
Supportability
How easy will it be support after installation?
Testability
Can I verify that it is implemented correctly?</pre>

## Slide 10 {#slide-10}

**Fenton&#x27;s Principle: The Internal/External Bridge Quality of Use Structural Properties (Visible) (Inv** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L04-010.webp" loading="lazy" alt="Lecture 4, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Fenton&#x27;s Principle:
The Internal/External Bridge

Quality of Use Structural Properties
(Visible) (Invisible)

Maintainability Depth of inheritance
Reliability Cyclomatic complexity
Reusability Lines of Code

Usability

Fenton&#x27;s Principle: Good internal structure
provides good external quality.</pre>

## Slide 11 {#slide-11}

**External quality attributes Internal attributes: — Depth of inheritance tree ‘Cyclomatic complensity** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L04-011.webp" loading="lazy" alt="Lecture 4, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">External quality attributes Internal attributes:

— Depth of inheritance tree

‘Cyclomatic complensity

Quality

racteristics

Program sine in lines
of code

Humber of error
messages

Length of user marual

7 j \ j / &#93;</pre>

## Slide 12 {#slide-12}

**The Causality Chain of Quality ISO Characteristic (The Standard) Maintainability (Changeability) inf** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L04-012.webp" loading="lazy" alt="Lecture 4, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Causality Chain of Quality

ISO Characteristic (The Standard)
Maintainability (Changeability)

influences Caused by

Source Property (The Abstract Concept)
Complexity

Could be measured with indicates

Code Metric (The Execution)
Cyclomatic Complexity

Traceability: Counting complexity is not pedantic—it is mathematically
linked to the overarching ISO standard of maintainability.</pre>

## Slide 13 {#slide-13}

**The Architecture of a Valid Metric Objective Based on strict criteria, not subjective developer opin** · Extraction: ocr

<details><summary>View source slide 13</summary><img src="../../assets/slides/L04-013.webp" loading="lazy" alt="Lecture 4, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Architecture of a Valid Metric

Objective

Based on strict criteria, not
subjective developer opinion.

Comprehensive

Covers all relevant aspects
of structural performance.

Contextual

Accounts for the specific
operating environment of the
system.

aa

Consistent

Stable across different
system parts and over time.

Standardized

Buiit on industry-recognized
methods and tooling.

Repeatable
Yields the exact same result on

multiple sequential runs.

THEORY-BACKED:
Metrics must
draw upon valid
valid basic design
concepts and
established
structural theory
prior to data
collection.</pre>

## Slide 14 {#slide-14}

**Categories of Software Measurement Process Metrics The Factory Indicators evaluating the quality, ef** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L04-014.webp" loading="lazy" alt="Lecture 4, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Categories of Software

Measurement

Process Metrics
The Factory

Indicators evaluating the
quality, efficiency, and
safety of the
engineering and
development lifecycle
itself.

Project Metrics
The Resources

Economical constraints,
labor mapping, resource
utilization, and overall
cost tracking.

Product Metrics
The Artifact

Direct measurement of
the software itself.

Size:
LOC, classes,
components, functions.

Quality:
Defect density, code
complexity, correctness.</pre>

## Slide 15 {#slide-15}

**Deconstructing Uptime: The RAM Matrix Availability The probability the system is operating as design** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L04-015.webp" loading="lazy" alt="Lecture 4, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Deconstructing Uptime: The RAM Matrix

Availability The probability the system is

operating as designed when needed.

_ MTBF
~ MTBF + MTTR

Maintainability

Speed and ease of repair post-failure.

Reliability
Probability of

functioning without failure over time.
MTBF (Mean Time Between Failures) MTTR (Mean Time To Repair)

Low MTTR = High Maintainability</pre>

## Slide 16 {#slide-16}

**Reliability metrics —= — Failure ——— Availability** · Extraction: ocr · **Review: sparse text**

<details><summary>View source slide 16</summary><img src="../../assets/slides/L04-016.webp" loading="lazy" alt="Lecture 4, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reliability metrics

—=
—
Failure

——— Availability</pre>

## Slide 17 {#slide-17}

**Reliability, Availability and Maintainability (RAM) • Reliability is probability that a system will ** · Extraction: native

<details><summary>View source slide 17</summary><img src="../../assets/slides/L04-017.webp" loading="lazy" alt="Lecture 4, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reliability, Availability and Maintainability (RAM)
• Reliability is probability that a system will consistently perform its intended 
function without failure for a given period of time. 
• MTBF, MTTF and failure rate are used
• Availability is the probability that a system is operating as designed when it 
needs to be used. 
• A = MTBF / (MTBF + MTTR)
• Maintainability describes the ease and speed with which a system and its parts 
can be repaired or replaced, then restored to full operation after a failure. 
• Uses MTTR (Mean Time to Repair)
• Low MTTR shows high maintainability
17</pre>

## Slide 18 {#slide-18}

**Software availability Availability of a system/module is the percentage of time when it is operation** · Extraction: native

<details><summary>View source slide 18</summary><img src="../../assets/slides/L04-018.webp" loading="lazy" alt="Lecture 4, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software 
availability
Availability of a system/module is the 
percentage of time when it is operational. 
•  Mean Time Between Failures (MTBF)
•  Number of hours that pass before a 
component fails
• Mean Time To Repair (MTTR)
• average time it takes to repair a software 
failure or defect.</pre>

## Slide 19 {#slide-19}

**The Asymptote of Availability 90% (1-nine) | 36.5 days/year | 99% (2-nines) | 99.99% (4- 99.999% 3.6** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L04-019.webp" loading="lazy" alt="Lecture 4, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Asymptote of
Availability

90% (1-nine) | 36.5 days/year

| 99% (2-nines) | 99.99% (4- 99.999%
3.65 days/year ‘ nines) | (5-nines) |
9 vines) 52 minutes/year 5 minutes/year
99.9999% (6-nines) |
31 seconds/year

Each subsequent &#x27;nine&#x27; requires an exponentially greater investment in architectural redundancy and automated failover.</pre>

## Slide 20 {#slide-20}

**Internal Product Attributes: Dissecting Complexity Problem Complexity Algorithmic Complexity Measure** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L04-020.webp" loading="lazy" alt="Lecture 4, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Internal Product Attributes:

Dissecting Complexity

Problem Complexity

Algorithmic Complexity

Measures the inherent

(|| difficulty and scope of the
domain problem being
solved.

zi

Measures the efficiency
and logic structure of the
specific algorithm
implemented.

O(n Log n)
a

or
Tiwe vs. Space

Structural Complexity

Measures the software
|| architecture, modules,

and interfaces used to
house the algorithm.

Cognitive Complexity

Measures the actual Cyctonet ic Coaptexity
human mental effort
required for a developer to PJ C3
read and understand the

codebase.

+ Length: Physical size of the product. tLoe, ers)

+ Functionality: Count of functions

sunctionas supplied to @ the USEF. trinction Points}</pre>

## Slide 21 {#slide-21}

**Morphology Diagnostics: Size, Depth, Width High Depth: Deep inheritance trees make class behavior un** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L04-021.webp" loading="lazy" alt="Lecture 4, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Morphology Diagnostics: Size, Depth, Width

High Depth: Deep inheritance trees
make class behavior unpredictable
due to long dependency chains.

Max Depth = 4

for mai

erocoess

weeny

High Width: Wide systems
require parallel
understanding, complicating

cross-module resolutions.

Max Width = 3
(at level 1)

Width

High Size (Size = n + a): Over-
interconnected systems isolate poorly

intenance, testing, or extension.

-
eg</pre>

## Slide 22 {#slide-22}

**Morphology Diagnostics: Size, Depth, Width High Depth: Deep inheritance trees make class behavior un** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L04-022.webp" loading="lazy" alt="Lecture 4, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Morphology Diagnostics: Size, Depth, Width

High Depth: Deep inheritance trees
make class behavior unpredictable
due to long dependency chains.

Max Depth = 4

for mai

erocoess

weeny

High Width: Wide systems
require parallel
understanding, complicating

cross-module resolutions.

Max Width = 3
(at level 1)

Width

High Size (Size = n + a): Over-
interconnected systems isolate poorly

intenance, testing, or extension.

-
eg</pre>

## Slide 23 {#slide-23}

**Static Metrics &amp; Cognitive Load Identifier Length Average length of identifiers. Longer, semantic na** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L04-023.webp" loading="lazy" alt="Lecture 4, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Static Metrics &amp; Cognitive Load

Identifier Length
Average length of identifiers. Longer, semantic names heavily increase
program understandability. Avoid single-letter variables.

Depth of Conditional Nesting

Depth of nesting of if-statements. Deep structures are
hard to trace and highly error-prone.

Fog Index
Average length of words/sentences in docs. A high Fog index indicates
impenetrable documentation.</pre>

## Slide 24 {#slide-24}

**The Architecture of Quality Requires Multi-Layer Measurement Software quality is not a single number** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L04-024.webp" loading="lazy" alt="Lecture 4, slide 24; machine-readable transcription follows below."></details>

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

## Slide 25 {#slide-25}

**Lines of Code (LoC) • Number of lines of code (LOC) - &quot;number of lines of program code, excluding bl** · Extraction: native

<details><summary>View source slide 25</summary><img src="../../assets/slides/L04-025.webp" loading="lazy" alt="Lecture 4, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lines of Code 
(LoC)
• Number of lines of code (LOC) - &quot;number of 
lines of program code, excluding blank lines 
and comments &quot; 
• Easy to count
• Depends on the programming 
environment
• Little to do with cost and productivity
• Does not take into account code 
redundancy and repetition (reuse)
• In maintenance, the LOC variant is used, 
ΔLOC: 
• Number of code lines changed or added 
during the maintenance process
25</pre>

## Slide 26 {#slide-26}

**LOC Definition Structural Constraints: LOC Thresholds Nee weg et Dropeco Code Files LOC &gt; 600 Classe** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L04-026.webp" loading="lazy" alt="Lecture 4, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">LOC Definition

Structural Constraints: LOC Thresholds Nee weg et Dropeco

Code Files LOC &gt; 600

Classes Loc &gt; 1900
(excluding auto-generated code)

Procedures/Methods/Functions LOC &gt; 100

Properties/Attributes LOC &gt; 30

Maintenance Metric: ALOC
Measures the number of code lines changed or added during the maintenance process, preventing structural bloat over time.</pre>

## Slide 27 {#slide-27}

**Functional complexity Function points (FP) * Number of user inputs: * Number of user outputs. * Numb** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L04-027.webp" loading="lazy" alt="Lecture 4, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Functional

complexity

Function points (FP)

* Number of user inputs:
* Number of user outputs.
* Number of user inquiries.

¢ Number of files

¢ Number of external interfaces.

Measurement parameter Count

Number of user inputs Ly x
Number of user outputs | x
Number of user inquiries LJ x
Number of files Ly x
Number of external interfaces | x

Count total

Weighting factor
Simple Average Complex

3 4 6

4 5 7

3 4 6

7 10 15

5 7 10

Uooooo

27</pre>

## Slide 28 {#slide-28}

**Layer 1| Psychological Complexity: McCabe’s Cyclomatic Metric - Measures the number of v(F) =e-n+2 i** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L04-028.webp" loading="lazy" alt="Lecture 4, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 1| Psychological Complexity:
McCabe’s Cyclomatic Metric

- Measures the number of v(F) =e-n+2
independent program
execution paths. e=7 (edges)
n = 6 (nodes)
- Complexity has the same v(F) = 3 (independent paths)
predictive ability for
defects as lines of code.
- Functions with the
highest complexity tend TRIPWIRE: v(F) &gt;10

to contain the most
defects.

Above this threshold, a program is considered

complex. International standards (ISO 26262)
mandate guidelines to keep this score low.</pre>

## Slide 29 {#slide-29}

**McCabe Cyclomatic complexity • Number of independent program execution paths • Shows the psychologic** · Extraction: native

<details><summary>View source slide 29</summary><img src="../../assets/slides/L04-029.webp" loading="lazy" alt="Lecture 4, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">McCabe 
Cyclomatic 
complexity
• Number of independent program execution 
paths
• Shows the psychological complexity of the 
program
• If &gt; 10, the program is considered complex
• Calculated using elements of graph theory
• Program is represented as a directional graph
• Program sentences - graph nodes
• Execution of sentences - graph edges
• Then the cyclomatic complexity:
 v (F) = e-n + 2
Here: n = number of nodes, 
e = number of edges,</pre>

## Slide 30 {#slide-30}

**Correlationof Cyclomatic Complexity to number of defects • Positive correlation between cyclomatic c** · Extraction: native

<details><summary>View source slide 30</summary><img src="../../assets/slides/L04-030.webp" loading="lazy" alt="Lecture 4, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Correlationof 
Cyclomatic 
Complexity 
to number of 
defects
• Positive correlation between cyclomatic 
complexity and defects: functions and 
methods that have the highest complexity 
tend to also contain the most defects. 
• Complexity has the same predictive ability 
as lines of code. 
• Larger programs tend to be more complex 
and have more defects. 
• Reducing the cyclomatic complexity of code 
is not proven to reduce the number of errors 
or bugs in that code. 
• International standards like ISO 26262, 
however, mandate coding guidelines that 
enforce low code complexity</pre>

## Slide 31 {#slide-31}

**Layer 1| The Syntax Weight: Halstead Complexity Metrics { main() int a,b; ¢, ave: scanf(&quot;%d %d %d&quot;, ** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L04-031.webp" loading="lazy" alt="Lecture 4, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Layer 1| The Syntax Weight: Halstead Complexity Metrics

{

main()

int a,b; ¢, ave:
scanf(&quot;%d %d %d&quot;, &amp;a, &amp;b, &amp;c);-

avg = (a+ b+c) / 3;
printf(&quot;avg = %d&quot;, avg);

Vocabulary (n)

Unique Operators (n,)
+
Unique Operands (n,)

E=D*V

Estimates comprehensibility
and physical time required
to program.

Difficulty (D)

Unique
Operators Operators
{n,) (N)

Total Unique
Operands Operands
()

Np
Nz

I=v/D

The level of insight needed
to write the program.

n= 12, n,=7, n= 19
N, = 27, Ny = 15, N= 42

Catculated Estimated Program Length: fl = 62.67
Volume: V = 178.4

Difficulty: D = 12.85

Effort: E = 2292.44

Tine required to program: T = 127.357 seconds
Number of delivered bugs: B = 0.05</pre>

## Slide 32 {#slide-32}

**Halstead: example main() { scant ( » &amp;a, &amp;b, &amp;c); avg = (a+ b+ec) / 3; printf( » avg); The unique op** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L04-032.webp" loading="lazy" alt="Lecture 4, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Halstead: example

main()

{

scant ( » &amp;a, &amp;b, &amp;c);
avg = (a+ b+ec) / 3;
printf( » avg);

The unique operators are: main, (), {}, int, scanf, &amp;, =, +, /, printf, ,,

The unique operands are: a, b, c, avg, &quot;%d %d %d&quot;, 3, “avg = %d&quot;
om =12.m =7.n=19
+ My = 27, Np = 15, N = 42
* Calculated Estimated Program Length: N = 12 x log.12 + 7 x logo7 = 62.67

«Volume: V = 42 x log.19 = 178.4

12 15
« Difficulty: D = — x — = 12.
ifficulty: 2 x 7 85

« Effort: B = 12.85 x 178.4 = 2292.44

Time required to program: T’ = = = 127.357 seconds
2
2292.443
« Number of delivered bugs: B = —ana 0.05

32</pre>

## Slide 33 {#slide-33}

**System Optimal: The Quality Framework J &gt; MEASURE INTENT: Adhere to ISO 25010 to define what quality** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L04-033.webp" loading="lazy" alt="Lecture 4, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">System Optimal: The Quality Framework

J &gt; MEASURE INTENT: Adhere to ISO 25010 to define what quality
actually means for the specific domain problem.
I for th ific domai bl

&gt; MEASURE UPTIME: Balance MTBF and MTTR to achieve the
Vv mathematically required operational Availability.

to protect cognitive load and maintainability.

&gt; MEASURE STRUCTURE: Enforce strict Morphology and LOC constraints</pre>

