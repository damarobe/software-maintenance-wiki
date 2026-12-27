# Lecture 10 · Source reference

**Source:** Lecture 10. Program understanding (2026).pdf. **Pages:** 42.

[Read the textbook chapter](../lectures/lecture-10.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Program Understanding Robertas Damaševičius robertas.damasevicius@polsl.pl** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L10-001.webp" loading="lazy" alt="Lecture 10, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Program 
Understanding
Robertas Damaševičius 
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**The Maintenance Imperative Maintenance is the primary cost of software. The fundamental hurdle in ma** · Extraction: ocr

<details><summary>View source slide 2</summary><img src="../../assets/slides/L10-002.webp" loading="lazy" alt="Lecture 10, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Maintenance
Imperative

Maintenance is the primary cost of software.
The fundamental hurdle in maintenance is
comprehension. Existing tools are ineffective,
documentation is unreliable, and the
developer&#x27;s mind remains the primary engine
of understanding.

Software
Maintenance

wore Initial Development

WATER LINE

Unavoidable friction
Costly adaptations

Cognitive load</pre>

## Slide 3 {#slide-3}

**The Maintenance Mandate The Tasks The Challenges = Adaptive: Modifying existing systems to accommoda** · Extraction: ocr

<details><summary>View source slide 3</summary><img src="../../assets/slides/L10-003.webp" loading="lazy" alt="Lecture 10, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Maintenance Mandate

The Tasks The Challenges

= Adaptive: Modifying existing systems to
accommodate changing requirements.

Confusing code and different
programming styles
® Perfective: Diagnosing and implementing Inconsistent naming and glossaries

erformance improvements. , . .
P r Poor layout and insufficient commenting

= Corrective: Generating hypotheses and Deep inheritance hierarchies
repairing defective code.

, Code duplication (‘bad Ils’
m@ Reuse &amp; Leverage: Understanding a ede duplication \badtemell=

problem to integrate predefined
components.

rPRPPRPPRPPR &amp;

‘Dead’ or unexecuted code</pre>

## Slide 4 {#slide-4}

**Defining Program Comprehension Existing Knowledge « Languages * Environment Principles * Architectur** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L10-004.webp" loading="lazy" alt="Lecture 10, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Defining Program Comprehension

Existing Knowledge

« Languages

* Environment
Principles

* Architectures

New Knowledge

* Code Functionality
« Algorithm Details
* Data &amp; Control Flows

Integration Process

age

Current
Understanding

Hypothesis ern
Generation Verification
y J
Nw y 4

Segmentation

Comprehension is the continuous cognitive cycle of hypothesis generation,
verification, and segmentation to build an updated mental model.</pre>

## Slide 5 {#slide-5}

**The Hidden Cost of Code Awareness 50% Niition of all program maintenance costs are tied directly to ** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L10-005.webp" loading="lazy" alt="Lecture 10, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Hidden Cost of Code Awareness

50% Niition

of all program maintenance costs

are tied directly to awareness and estimated annual cost for Hewlett

comprehension. Packard alone simply to understand
existing programs.

Costs multiply exponentially when maintaining someone else&#x27;s code, when
documentation is missing, or when “quick fixes” degrade structural integrity.</pre>

## Slide 6 {#slide-6}

**Where Do Developers Look for Answers? Other People (81.6% Often/Usually) The Internet (70.1% Often/U** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L10-006.webp" loading="lazy" alt="Lecture 10, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Where Do Developers Look for
Answers?

Other People (81.6% Often/Usually)

The Internet (70.1% Often/Usually)

Gato) &#91;-xele(=¥\Vilar-le|-lgainjerssystems (Never consulted by over 30% of developers)

Despite heavy corporate investment in internal wikis and intranets, developers overwhelmingly
rely on peer networks and external internet searches to build their mental models.

Source: Maalej, W., Tiarks, R., Roehm, T., &amp; Koschke, R. (2014). On the comprehension of program comprehension. ACM
Transactions on Software Engineering and Methodology, 23(4), 1-37. doi:10.1145/2622669</pre>

## Slide 7 {#slide-7}

**The Anatomy of Comprehension Understanding code requires marrying existing domain knowledge with new** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L10-007.webp" loading="lazy" alt="Lecture 10, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Anatomy of Comprehension

Understanding code requires marrying existing domain knowledge
with new programmatic input to simulate the system internally.

Existing Knowledge
¢ Programming languages
¢ Environments

¢ Architectural models

¢ Problem domain

New Input

* Code functionality

¢ Specific architectures
¢ Algorithms

* Data flows

Assimilation
Process

L \

The Mental Model</pre>

## Slide 8 {#slide-8}

**Constructing the Internal Simulation Static Elements _———— Text structure, grammar, conditional sent** · Extraction: ocr

<details><summary>View source slide 8</summary><img src="../../assets/slides/L10-008.webp" loading="lazy" alt="Lecture 10, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Constructing the Internal Simulation

Static
Elements
_————
Text structure,
grammar,
conditional
sentences,
variable
declarations.

Mechanism:
Micro to
Macrostructure

Dynamic
Elements
“1
Control flows,
sequential
actions, causal
relationships.

Mechanism:
Chunking &amp;
Cross-indexing

rH“

Low-level
(loops),
Medium-Level
(search/sort),
High-level
(object roles).

Mechanism:
Structural
expectations</pre>

## Slide 9 {#slide-9}

**Program Comprehension Process / Programmer = yo : Knowledge | | Mental Base \ Model Mental Model: An** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L10-009.webp" loading="lazy" alt="Lecture 10, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Program Comprehension
Process

/ Programmer =
yo : Knowledge |
| Mental Base
\ Model

Mental Model: An internal,
evolving view of how the

program works in the
developer&#x27;s mind. Assimilation

Assimilation: The active, Process

continuous cognitive process of
acquiring external knowledge to
update and refine the mental model.

External
Representation
(The Code)</pre>

## Slide 10 {#slide-10}

**Two Paths to Understanding Top-Down Strategy Bottom-Up Strategy** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L10-010.webp" loading="lazy" alt="Lecture 10, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Two Paths to Understanding

Top-Down Strategy Bottom-Up Strategy</pre>

## Slide 11 {#slide-11}

**Two Paths to the Mental Model Top-Down Approach Bottom-Up Comprehension Problem Domain High-level Se** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L10-011.webp" loading="lazy" alt="Lecture 10, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Two Paths to the Mental Model

Top-Down Approach Bottom-Up Comprehension

Problem Domain
High-level Semantics

Architecture High-order Chunks

(Modules )

Low-order
Chunks

(Statements )

Situation Model
Code Model</pre>

## Slide 12 {#slide-12}

**The Reality is Opportunistic Expectation-Based The programmer holds a preconceived hypothesis of wha** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L10-012.webp" loading="lazy" alt="Lecture 10, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Reality is Opportunistic

Expectation-Based

The programmer holds a
preconceived hypothesis
of what the code
should do, and scans to
verify it.

Top-Down
(Theory)

immediate need

Bottom-Up
(Practice)

Opportunistic Y/i7-N
Concurrent use based on

Inference-Based

The programmer derives
meaning directly from

unexpected or novel
patterns discovered in
the syntax.</pre>

## Slide 13 {#slide-13}

**Anatomy of a Mental Model fk2 Static Elements (What we know) ¢ Text Structure: Iterations, sequences** · Extraction: ocr

<details><summary>View source slide 13</summary><img src="../../assets/slides/L10-013.webp" loading="lazy" alt="Lecture 10, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Anatomy of a Mental Model

fk2 Static Elements

(What we know)

¢ Text Structure: Iterations, sequences,
and conditional sentences.

¢ Plans: Low-level loops, medium-level
sorting algorithms, and high-level
system rules.

¢ Chunks: Distinct, memorable snippets
of code.

Op Dynamic Elements
(What we do)

¢ Chunking: The active fragmentation of
code into higher levels of abstraction.
abstraction.

¢ Cross-Indexing: Linking fragmented
code abstractions directly to their
functional descriptions.</pre>

## Slide 14 {#slide-14}

**Anatomy of a Mental Model fk2 Static Elements (What we know) ¢ Text Structure: Iterations, sequences** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L10-014.webp" loading="lazy" alt="Lecture 10, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Anatomy of a Mental Model

fk2 Static Elements

(What we know)

¢ Text Structure: Iterations, sequences,
and conditional sentences.

¢ Plans: Low-level loops, medium-level
sorting algorithms, and high-level
system rules.

¢ Chunks: Distinct, memorable snippets
of code.

Op Dynamic Elements
(What we do)

¢ Chunking: The active fragmentation of
code into higher levels of abstraction.
abstraction.

¢ Cross-Indexing: Linking fragmented
code abstractions directly to their
functional descriptions.</pre>

## Slide 15 {#slide-15}

**Beacons &amp; Discourse a (fe Beacons (The Landmarks) Discourse (The Unwritten Rules) Highly recognizabl** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L10-015.webp" loading="lazy" alt="Lecture 10, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Beacons &amp; Discourse

a (fe
Beacons (The Landmarks) Discourse (The Unwritten Rules)
Highly recognizable features that anchor a The established agreements between
developer&#x27;s understanding. programmers that allow rapid top-down

understanding.

e Internal: Meaningful variable names,
well-placed comments, and specific e Coding standards, known design
indentations. patterns, and industry best practices.

e External: Flow charts, user guides, and
architecture listings.</pre>

## Slide 16 {#slide-16}

**Program Beacons: Cues That Shortcut Cognition Comments aes = Internal Variable/Procedure names Beaco** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L10-016.webp" loading="lazy" alt="Lecture 10, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Program Beacons:
Cues That Shortcut Cognition

Comments aes =
Internal Variable/Procedure names
Beacons Data declarations —{/

Pretty-printing (indents) ey

User guides ao
External Flow charts &lt;1&quot;
Beacons Printed listings — ae

Algorithm descriptions il

Signal vs. Noise

// Initialize safety protocols

class FireSafetyDepartment {

High-Signal
Beacons

for (int i = 0; i &lt; 10; i++) {
pas (temperature &lt; MAX_TEMP) {

}
}

Mea&#93;</pre>

## Slide 17 {#slide-17}

**The Applied Toolkit Syntax Highlighting Instant visual grouping of concepts to reduce cognitive load** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L10-017.webp" loading="lazy" alt="Lecture 10, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Applied Toolkit

Syntax Highlighting
Instant visual grouping of concepts to
reduce cognitive load

Call Graphs

Mapping static (possible) vs. dynamic
(execution) operational relationships

Decomposition

Breaking monolithic, legacy programs
into digestible, isolated modules

°
fe)

&gt;

Cross-Indexing

Connecting and bridging references
across multiple programming languages

Impact Analysis

Detecting the ripple effects and
dependencies of proposed code changes</pre>

## Slide 18 {#slide-18}

**The Applied Toolkit Syntax Highlighting Instant visual grouping of concepts to reduce cognitive load** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L10-018.webp" loading="lazy" alt="Lecture 10, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Applied Toolkit

Syntax Highlighting
Instant visual grouping of concepts to
reduce cognitive load

Call Graphs

Mapping static (possible) vs. dynamic
(execution) operational relationships

Decomposition

Breaking monolithic, legacy programs
into digestible, isolated modules

°
fe)

&gt;

Cross-Indexing

Connecting and bridging references
across multiple programming languages

Impact Analysis

Detecting the ripple effects and
dependencies of proposed code changes</pre>

## Slide 19 {#slide-19}

**Deep Dive: Program Slicing ---- get (n1, n2); The Concept: A simplification method max := nl; ------** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L10-019.webp" loading="lazy" alt="Lecture 10, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Deep Dive: Program Slicing

---- get (n1, n2);
The Concept: A simplification method

max := nl; -------------,

that radically reduces the sheer volume Loman f=: a= sas i
of code a human must read while laf ni &lt; n2 then-- |
retaining the exact semantic meaning. max := n2; Pind |
; ; else i

The Mechanism: Traces variable | min t= n2se- 1!
dependencies to map out cause-and- tty edna: i it
&#x27; ’ it

effect relationships, instantly isolating

--&gt; put (min) 3 &lt;-------=---!
relevant logic for debugging. put (min)

put (max) ; &lt;-------------!

Dashed terracotta red arrow: data dependence
Dashed slate blue arrow: control dependence</pre>

## Slide 20 {#slide-20}

**Slicing in Action Step 1: The Raw Loop sum := Q; prod := 1; y= while i &lt;= n do sum := sum + A&#91;i&#93;; pr** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L10-020.webp" loading="lazy" alt="Lecture 10, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Slicing in Action

Step 1: The Raw Loop

sum := Q;
prod := 1;
y=

while i &lt;= n do
sum := sum + A&#91;i&#93;;
prod := prod x A&#91;i&#93;;
i := 1+ 1 0d;
PRINT(&quot;sum = &quot;, sum);
PRINT(&quot;prod = &quot;, prod)

Step 2: Isolate *prod°
sum—=-8;

?
prod := 1;
1 s= 1;
while i &lt;= n do
—sum+=—sum—+- ALi

prod := prod * A&#91;i&#93;;
i := i+ 1 od;

PRINT(&quot;prod = &quot;, prod

Step 3: The Sliced Result

prod := 1;
i :=1;
while i &lt;= n do
prod := prod * A&#91;i&#93;;
i= it Lod:
PRINT(&quot;prod = &quot;, prod)

By identifying the single variable ‘prod’, the algorithm is simplified, eliminating cognitive load.</pre>

## Slide 21 {#slide-21}

**The Comprehension Blueprint The Stakes ¢ Consumes 50% of all software maintenance costs. ¢ Demanded ** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L10-021.webp" loading="lazy" alt="Lecture 10, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Comprehension Blueprint

The Stakes

¢ Consumes 50% of all
software maintenance
costs.

¢ Demanded continuously
by adaptive, perfective,
and corrective tasks.

e Failing to comprehend
code exponentially

increases technical debt.

The Mind

¢ Relies on assimilating
external code into existing
internal mental models.

¢ Employs opportunistic
switching between Top-
Down (goals) and Bottom-
Up (patterns).

e Requires active
fragmentation (chunking)
of low-level data.

The Practice

¢ Navigated primarily via
Beacons and established
Discourse.

¢ Supported by tools like
Call Graphs and Impact
Analysis.

¢ Optimized by precise
Program Slicing to isolate
cause-and-effect.</pre>

## Slide 22 {#slide-22}

**Diagnostic Matrix: Methods of Assimilation Strategy Core Mechanism Primary Focus Tracking usage acro** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L10-022.webp" loading="lazy" alt="Lecture 10, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic Matrix:
Methods of Assimilation

Strategy Core Mechanism

Primary Focus

Tracking usage across the

Abstraction-based
system

Identifying critical, high-
impact program functions

ee Targeted scavenger hunts
Cheeklist based using a predefined list
Scripted hunts tailored to

Defect-based
known error classes

Isolating specific aspects of
the problem per reader

Locating inadequate or
missing functionality

Role-playing (Tester,

Perspective-based Designer, User)

Isolating specific views to
find blind spots</pre>

## Slide 23 {#slide-23}

**Methods of Attack Abstraction-Based Tracking critical functions through their entire lifecycle and u** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L10-023.webp" loading="lazy" alt="Lecture 10, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Methods of Attack

Abstraction-Based

Tracking critical functions through their entire
lifecycle and usage footprint within the
program.

Checklist-Based

Scanning code systematically against a
predefined list of architectural aspects or
common pitfalls.

Defect-Based
Creating specific scripts or scenarios designed
exclusively to hunt for known classes of failure,
such as missing functionality.

Perspective-Based

Role-playing the system reading process from
the distinct viewpoint of a tester, system
designer, or end-user.</pre>

## Slide 24 {#slide-24}

**The landscape of comprehension categorizes models by their cognitive approach Decades of research ha** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L10-024.webp" loading="lazy" alt="Lecture 10, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The landscape of comprehension categorizes
models by their cognitive approach

Decades of research have yielded distinct models for how programmers maintain and
understand code. These frameworks generally divide into specific processing types:

Control Flow &amp; Functional

* Pennington (Understanding)

Top-Down

* Soloway, Adelson, and Ehrlich
(Understanding)

Integrated

¢ von Mayrhauser and Vans (Understanding,
Correction, Adjustment, Improvement)

Other (Mixed/Opportunistic)

¢ Letovsky, Brooks, Shneiderman and Mayer
(Improvement, Understanding)</pre>

## Slide 25 {#slide-25}

**Letovsky maps comprehension across three distinct mental layers Letovsky’s model relies on an assimi** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L10-025.webp" loading="lazy" alt="Lecture 10, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Letovsky maps comprehension across three
distinct mental layers

Letovsky’s model relies on an assimilation process
(top-down or bottom-up) driven by a Knowledge

Base. The resulting mental model contains three | KnoWleage base ered looks oe
specific layers: Programming expertise 4. Assimilation
Goals process Documentation
cae = Plans (top-down or Code
1. Specification layer: Characterizes the program Problem domain bottom-up) Manuals

goals. Rules of discourse
2. Implementation layer: The lowest level
abstractions, housing data structures and
functions.
3. Annotation layer: The vital bridge that links 3. Mental representation

goals to implementation. layers ’
5. say in | 1. Specification
Key Concept: The “Dangling-purpose unit” | 2. Implementation

represents unresolved or incomplete links. ge ot</pre>

## Slide 26 {#slide-26}

**Shneiderman and Mayer define comprehension as amemory chunking process This model transforms a progr** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L10-026.webp" loading="lazy" alt="Lecture 10, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Shneiderman and Mayer define comprehension
as amemory chunking process

This model transforms a program held in short-term memory into internal semantic knowledge
through a process of fragmentation (chunking).

+ Syntactic Knowledge:

Task-specific knowledge heavily Problem
dependent on the specific Statement Program
programming language. Short-term Internal Semantics
Stored in long-term memory. Memory Working Memory il
Program Problem
+ Semantic Knowledge: Statement

General, language-independent
programming knowledge.
Includes both high-level
program goals and low-level
algorithms.

The programmer constantly bridges
the Problem Statement and the
Program to construct an Internal
Semantics Working Memory.</pre>

## Slide 27 {#slide-27}

**Brooks posits that understanding requires matching hypotheses against beacons external representatio** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L10-027.webp" loading="lazy" alt="Lecture 10, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Brooks posits that understanding requires
matching hypotheses against beacons

external representation

The Brooks model revolves around three
key elements: problem A

1. Mappings: Creating bridges froma
problem domain to the programming

domain. design requirement program
document documentation code
2. Hypotheses: Programmers attempt
to reconstruct these mappings
conceptually. beacons beacons beacons
3. Internal Representations:

Hypotheses and subgoals are verified

against external representations. Syne ale verify internal schema vs external representation
2 knowledge jowledge

Key Concept: t t t

Programmers look for &quot;beacons&quot; within
internal representation - hypotheses and subgoals

the external documentation and code
to verify their internal schemas.</pre>

## Slide 28 {#slide-28}

**Soloway frames code comprehension as a natural language process Based on natural language text Roles** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L10-028.webp" loading="lazy" alt="Lecture 10, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Soloway frames code comprehension as
a natural language process

Based on natural language text Rolesor
comprehension research, Soloway Discourse
argues that a computer program
fundamentally consists of “plans”&quot;—ge-
neric program fragments representing
stereotypical action sequences.

These plans are composed and parsed
using “rules of programming External Understanding
discourse” (conventions). Representation Process

* Good Conventions: Govern the
composition of plans, resulting in
easily comprehensible chunks.

¢ Bad Conventions: Atypical plans and inteniall
poor conventions break the rules of Representation
discourse, making the program (Plans/Schemas)
difficult to comprehend.

Programming
Plans
(Schemas)</pre>

## Slide 29 {#slide-29}

**Pennington divides the mind into a Program Model and a Situation Model Developers construct understa** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L10-029.webp" loading="lazy" alt="Lecture 10, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Pennington divides the mind into a Program Model
and a Situation Model

Developers construct understanding from External

the bottom up, integrating elementary eee

External
Representation
(Document Code)

Text
Structure
Knowledge

blocks into macrostructures. Plan

Knowledge

¢ Program Model: Tracks program
execution flow. Built using text structure

knowledge. Match
Comprehension

¢ Situation Model: Depicts the real-world Process
problem. Built using plan knowledge.

Match
Comprehension
Process

Mental
Representation

¢ The Textbase: The final mental
representation. The programmer cross- Mental
references the textbase and the situation Representation

model continually to refine and update t

their understanding of the system. Nee

Map</pre>

## Slide 30 {#slide-30}

**The von Mayrhauser and Vans meta-model integrates all prior approaches Programmers do not strictly r** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L10-030.webp" loading="lazy" alt="Lecture 10, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The von Mayrhauser and Vans meta-model integrates all prior approaches

Programmers do not strictly read top-down or Opportunistic
bottom-up; they are “opportunistic.” They Top-Down
simultaneously build and navigate three distinct
models, interacting through a shared Knowledge Base:

1. Top-Down Model: Represents domain
knowledge, programming plans, and rules of
discourse.

2. Program Model: Text-structure and plan
knowledge reflecting what the code is actively
doing.

3. Situation Model: Built from control flow and Top-Down
data flow information in a bottom-up manner. Structures

By updating the central Knowledge Base, the
programmer fluidly shifts between strategies.

Program Model Situation Model
Structures Structures

Opportunistic or
Systematic Bottom-up
Bottom-Up Systematic</pre>

## Slide 31 {#slide-31}

**Tracing the evolutionary lineage of cognitive programming theories The integrated metamodel did not ** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L10-031.webp" loading="lazy" alt="Lecture 10, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Tracing the evolutionary lineage of cognitive
programming theories

The integrated metamodel did not
emerge in a vacuum. It is the direct
synthesis of parallel research tracks:

¢ The Bottom-Up Track:
Shneiderman &amp; Mayer&#x27;s chunking
directly informed Pennington&#x27;s

¢ The Top-Down Track: Brooks’
comprehension models fed into

Soloway &amp; Ehrlich&#x27;s Schema theory.

¢ The Opportunistic Shift:

Letovsky introduced the idea of
blending top-down and bottom-up
strategies as needed. All of these
Mayrhauser &amp; Vans are
integrated for Program trvortrans
vs. object models.

All of these conceptual threads

ultimately converged in the Mayrhauser

&amp; Vans integrated metamodel.

&#91;Littman et al. 1986&#93;
Systematic vs.
as-needed strategies

&#91;Brooks 1983&#93;
Top-down

comprehension

a/b &#91;Soloway &amp; Ehrlich 1984&#93;
ation Schema theory
Up) (top-down)

&#91;Mayrhauser &amp; Vans 1995&#93;
Integrated metamodel</pre>

## Slide 32 {#slide-32}

**The Schulte Block Model matrices comprehension across structure and function Schulte (2008) provides** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L10-032.webp" loading="lazy" alt="Lecture 10, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Schulte Block Model matrices comprehension across structure and function

Schulte (2008) provides a grid-based duality to measure comprehension, balancing the physical Structure against the
conceptual Function across four scales of code:
« Atoms: Language elements / Statement operations / Statement function.
« Blocks: Regions of Interest (ROI) / Method operations / Block subgoals.
¢ Relations: References between blocks / Sequence of calls / How subgoals relate to primary goals.
¢ Macrostructure: Overall text structure / Program algorithm / The overarching purpose.

Understanding the overall

Understanding the “algorithm”

Understanding the goal/ the

Macrostructure structure of the program text of the program purpose of the program (in its
context)
References between blocks, Understanding how subgoals are
Relations e.g.: method calls, object eat Seance gene: related to goals, how function is
creation, accessing data, ... achieved by subfunctions
“Regions of Interests” (ROI) that Operation of a block, a method, i
Blocks syntactically or semantically of a ROI (as sequence of Function of a block, maybe
4 seen as subgoal
build a unit statements)
; Function of a statement. Goal
Atoms Language elements Operation of a statement only understandable in context
Text surface Program execution Functions (as means or as
(data flow and control flow) purpose), goals of the program
Duality | Structure | Function |</pre>

## Slide 33 {#slide-33}

**The universal paradigm of software comprehension Regardless of the specific psychological framework,** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L10-033.webp" loading="lazy" alt="Lecture 10, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The universal paradigm of software comprehension

Regardless of the specific psychological framework, all cognitive models of programming reduce to a continuous, bidirectional
transfer of information.
The World: Contains the External Representations (source code, UML diagrams, debuggers, program outputs, and specifications).

The Programmer: Drives the Assimilation Process to build and update a Cognitive Structure (prior knowledge, domain knowledge,
and active mental representation).

World

External representation (e.g. code, uml diagram, debugger, program output, object inspector, specification ...)

Programmer

Assimilation process

* top-down

* bottom-up

« integrated (combined) model

out programming</pre>

## Slide 34 {#slide-34}

**Elevating Abstraction: From Text to Visual 1D Sequential Processing class OrderProcessingService { p** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L10-034.webp" loading="lazy" alt="Lecture 10, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Elevating Abstraction:
From Text to Visual

1D Sequential Processing

class OrderProcessingService {
private CustowerRepo customerRepo;
private PsyoentGateway payrentGatenay;
public veld processOrder(String orderid, String userId, PeymentDetails payeent) {
Custoner custoner = customerRepo. findByld(userid);
if (custoner == null) {
throw new NotFoundException(*Customer not found&quot;);

}
Order order = orderRepo. findById(orderId);
if (order == null) { chips ies :
throw new KotFoundException(“Order not found”);

if (lorder .canBeProcessed()) {
throw new InvalldStateException(&quot;Order cannot be processed’);

try €
PaypentStatus status = paymentGateway.authorize(payment);
iF (statos.{ssoccessfol)s ‘ =
order.setStatuslOrderStatus.PAIO);
orderRepo. save(erder);
‘ cestenar.netlfy{WetLFlcatlonType. ORDER PAID, order);
else
throw new PaynentFailedException(&quot;Paywent authorization failed: “ + status.getNessage());

¥ catch (PaysentGatewsyExceptien €) (~ a, a
; throw new SystenException( &quot;Payment gateway error”, ¢);
}
public void processOrder(String order, userId, PaynentDetals payment) {
Custoner customers = custewerRepo. findByld(user1d);
if (status. isSuccessful()) {
order. setStatus(OrderStatus. PAID);
orderkepe. save (order);
customaer .save(order);
} catch (PaymentSatewayException e) {
‘throw new WystemException( ‘Paywent gateway error”, e);

}
// Raw, unparsed logic flow

The Spatial Shift

2D Spatial Representation

+ customerid: String
+name: String

+ email: String
+ notify{type: NotificationType, order: Order): void

places

Payment

+ paymentid: String
+ amount: BigDecimal
+ currency: Currency

+ authorize(); PaymentStatus

+ orderid: String
+ status: OrderStatus
+ items: List&lt;Orderitem&gt;

+ canBeProcessed(): boolean
+ setStatus(status: OrderStatus): void

// Napped relationships and structure

processes

The Complexity Catch: Visual languages
natively map relationships, but introduce a

new risk. A poorly drawn diagram creates
perceptual friction worse than raw code.</pre>

## Slide 35 {#slide-35}

**Gestalt Theory &amp; Perceptual Friction Diagram comprehension is strictly governed by the Gestalt laws ** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L10-035.webp" loading="lazy" alt="Lecture 10, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Gestalt Theory &amp;
Perceptual Friction

Diagram comprehension is strictly
governed by the Gestalt laws of

human perception.

The Law of Good Figure dictates
that a simpler, more stable chart is

always a better chart.

Closure Similarity
ssn. Be 0000000
; Tex C00@e@e00
1 tof oN ooe oo
! ciate eee
1 1 (oye) @0o
Hemicres i 00e@ee00

O000000
Proximity Continuity
e@ @ @e00

© eee
mee HEB a 711 X
Hee HEE

We see this...but not this</pre>

## Slide 36 {#slide-36}

**Laws of Organization: Grouping Elements Law of Proximity Law of Similarity Right vs. Wrong Right vs.** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L10-036.webp" loading="lazy" alt="Lecture 10, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Laws of Organization: Grouping Elements

Law of Proximity Law of Similarity
Right vs. Wrong Right vs. Wrong

x v

Child Al Child A2

Parent B

Child B1

Safetyinspection

SafetylnspectianDefec
t Defect</pre>

## Slide 37 {#slide-37}

**Laws of Flow: The Eye&#x27;s Journey Law of Continuity: ’ Avoid Intersections** · Extraction: ocr

<details><summary>View source slide 37</summary><img src="../../assets/slides/L10-037.webp" loading="lazy" alt="Lecture 10, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Laws of Flow: The Eye&#x27;s Journey

Law of Continuity:
’ Avoid Intersections</pre>

## Slide 38 {#slide-38}

**Laws of Recognition: Geometric Expectations Law of Familiarity Law of Symmetry Law of Orientation Pa** · Extraction: ocr

<details><summary>View source slide 38</summary><img src="../../assets/slides/L10-038.webp" loading="lazy" alt="Lecture 10, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Laws of Recognition: Geometric Expectations

Law of Familiarity Law of Symmetry Law of Orientation

Parent

V
|</pre>

## Slide 39 {#slide-39}

**Theory into Practice: Layout Pragmatics Refactoring the Reservation Lifecycle State Machine Poor Lay** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L10-039.webp" loading="lazy" alt="Lecture 10, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Theory into Practice: Layout Pragmatics

Refactoring the Reservation Lifecycle State Machine

Poor Layout Practice

NS
egal use would be aban othe wer
have made the reservation

Good Layout Practice

Not ready for
pick up

Make reservation &#91;Medium state = Damaged, Misplaced, Not lendable}

Legal user deletes reservation

Medium can not be lest state
‘marks m

Libraric
for pick up

Ready for
pick up

Reader, which have made the reservation, loans medium

Reservation
terminated

7 days threshold exceeded</pre>

## Slide 40 {#slide-40}

**The Unified Goal of Software Architecture Clean Code: Strategic Textual Beacons Clean Diagrams: Gest** · Extraction: ocr

<details><summary>View source slide 40</summary><img src="../../assets/slides/L10-040.webp" loading="lazy" alt="Lecture 10, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Unified Goal of Software Architecture

Clean Code: Strategic Textual Beacons Clean Diagrams: Gestalt Layout Principles

class CleanCode { &#91;Gestalt Layout&#93;

public function process() { Maximum
const strategicBeacon = true; a is ‘
Assimilation Miva Fowl

// Minimize cognitive load

} return strategicBeacon; Speed

&#91;Structure&#93;

Whether writing a variable name in an IDE or drawing an inheritance arrow in a diagram, you
are performing the exact same task: Guiding human perception to reduce cognitive friction.</pre>

## Slide 41 {#slide-41}

**The Maintainer’s Cognitive Checklist The Code (Textual Framework) The Blueprint (Visual Framework) &#91;** · Extraction: ocr

<details><summary>View source slide 41</summary><img src="../../assets/slides/L10-041.webp" loading="lazy" alt="Lecture 10, slide 41; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Maintainer’s Cognitive Checklist

The Code (Textual Framework) The Blueprint (Visual Framework)

&#91; &#93; Did | leave explicit internal beacons? &#91; &#93; Does my visual documentation follow
(Clear naming, consistent indents, the Law of Good Figure? (As simple
descriptive comments). as possible).

&#91; &#93; Ils my microstructure organized into &#91; &#93; Are elements logically grouped by
recognizable high-order chunks? Proximity and meaningfully colored by

Similarity?

&#91; &#93; Am| using the correct reading strategy

for this specific maintenance task? &#91; &#93; Arealllines strictly orthogonal,
non-overlapping, and flowing
continuously?

“Great software isn&#x27;t just written for machines to execute; it is engineered for humans to comprehend.”</pre>

## Slide 42 {#slide-42}

**Educational video (tutorial) Program comprehension https://www.youtube.com/watch?v=aFy_1jeivMA (20 m** · Extraction: native

<details><summary>View source slide 42</summary><img src="../../assets/slides/L10-042.webp" loading="lazy" alt="Lecture 10, slide 42; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Educational 
video 
(tutorial)
Program comprehension
https://www.youtube.com/watch?v=aFy_1jeivMA
(20 min)
42</pre>

