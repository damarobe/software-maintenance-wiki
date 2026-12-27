# Lecture 7 · Source reference

**Source:** Lecture 7. Anti-patterns (2026).pdf. **Pages:** 45.

[Read the textbook chapter](../lectures/lecture-07.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Anti-Patterns and Their Refactorings • Robertas Damaševičius robertas.damasevicius@polsl.pl** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L07-001.webp" loading="lazy" alt="Lecture 7, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Anti-Patterns and 
Their 
Refactorings
• Robertas Damaševičius 
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**THE TRUE COST OF ARCHITECTURE Architecture is the art of how to waste space. - Phillip Johnson Softw** · Extraction: ocr

<details><summary>View source slide 2</summary><img src="../../assets/slides/L07-002.webp" loading="lazy" alt="Lecture 7, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE TRUE COST OF ARCHITECTURE

Architecture is the art of how to waste space.
- Phillip Johnson

Software complexity is the ultimate
design force. The difference between a
programmer and an architect is the
recognition of cost. Every ad hoc fix,
bypassed requirement, and cloned
component exacts a silent toll on the
future of the system.

An unpoliced architecture will always
default to its most entropic state. By
m recognizing the pathology of
AntiPatterns early, we cease merely
writing code, and begin engineering
sustainable systems.</pre>

## Slide 3 {#slide-3}

**Software design patterns A general, reusable and proven solution to a common problem Formalized best** · Extraction: ocr

<details><summary>View source slide 3</summary><img src="../../assets/slides/L07-003.webp" loading="lazy" alt="Lecture 7, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software design
patterns

A general, reusable and proven
solution to a common problem

Formalized best practices that
programmers use to solve problems

A structured approach to computer
programming above an algorithm

Show relationships and interactions
between classes or objects, without
specifying implementation details

Positive effect of design patterns on
program comprehension, and
therefore, maintainability.

Heeeeeee

Abstract Factory
Adapter

Bridge

Builder

Chain of Responsibility
Command

Composite

Decorator

EEE EE eee

Facade
Factory Method
Flyweight
Interpreter
Iterator
Mediator
Memento

Prototype</pre>

## Slide 4 {#slide-4}

**The Study of Negative Solutions | r = il Refactored Solution (=) Key Takeaway: Fira Code We must ack** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L07-004.webp" loading="lazy" alt="Lecture 7, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Study of Negative Solutions
|

r =
il Refactored Solution
(=) Key Takeaway: Fira Code
We must acknowledge the negative to build positive architecture. It maps general failures to specific, actionable cures.</pre>

## Slide 5 {#slide-5}

**The Silent Architecture Killer System Lifecycle Initial Architecture The Reality During maintenance ** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L07-005.webp" loading="lazy" alt="Lecture 7, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Silent Architecture Killer

System Lifecycle

Initial Architecture

The Reality

During maintenance and evolution, systems
naturally degrade over time.

The Consequence

Systems become impossible to understand, reuse,
or adapt without introducing catastrophic bugs.

Maintenance and Evolution

Technical Debt &amp; Degradation

o s.8 a
s =) 8
Cs ee w —--

G o&amp; N id

The Threat (Anti-Patterns)

Well-known, poorly detailed design features that
actively destroy maintainability.

The Mandate

Awareness is critical for reengineering projects.
You cannot fix what you cannot identify.</pre>

## Slide 6 {#slide-6}

**An antipattern is a solution that initially looks like an attractive wey + road lined with flowers..** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L07-006.webp" loading="lazy" alt="Lecture 7, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">An antipattern is a solution that
initially looks like an attractive wey +
road lined with flowers... . etme
of i®y YY
. e ‘a 4 °
° 1
TO Mont Anti-patterns
i i ae ar
; )- ,
cf

Negative solutions that present more
problems than they address

Natural extension to design patterns

¢ Bridge the gap between architectural
concepts and real-world
implementations

Provide the knowledge to prevent or
recover from bad solutions</pre>

## Slide 7 {#slide-7}

**THE DESIGN CONTINUUM ~ Formalized best practices and ANTI-PATTERNS Recurring, suboptimal practices a** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L07-007.webp" loading="lazy" alt="Lecture 7, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE DESIGN CONTINUUM ~

Formalized best practices and

ANTI-PATTERNS

Recurring, suboptimal practices and

programming above an algorithm.

outa applied design experience. short-term fixes.
A solution that bridges the gap between
TRAJECTORY PUGS gy Proaen 0 Con utr concepts and real-world failure, leading

to more problems.

Positive effect on program
CORE OUTCOME comprehension and maintainability
(Software, Code, and Design reuse).

Counterproductive outcomes, increased
technical debt, and system degradation.

PURPOSE OF

THE CONCEPT Tools for building.

A vocabulary to provide the knowledge
to prevent or recover from bad solutions.</pre>

## Slide 8 {#slide-8}

**FIRA CODE: THE LIFECYCLE SCHEMATIC DESIGN PATTERNS: PROBLEM &gt; SOLUTION FLOW ANTIPATTERNS: THE RECOVE** · Extraction: ocr

<details><summary>View source slide 8</summary><img src="../../assets/slides/L07-008.webp" loading="lazy" alt="Lecture 7, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">FIRA CODE: THE LIFECYCLE SCHEMATIC

DESIGN PATTERNS: PROBLEM &gt; SOLUTION FLOW ANTIPATTERNS: THE RECOVERY LIFECYCLE

ew)

&#91;Wy v\ Contextual Causes

Pei, sane comme WY

Related Patterns Related Patterns &amp; AntiPatterns

Patterns resolve from Problem to Solution. Anti-patterns require a secondary lifecycle: diagnosing the Symptoms to engineer a Refactored Solution.</pre>

## Slide 9 {#slide-9}

**The Intent The AntiPattern MODULE A fae MODULE B CORE SERVICE MODULE C Hl MODULE D A seemingly logic** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L07-009.webp" loading="lazy" alt="Lecture 7, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Intent The AntiPattern

MODULE A fae MODULE B

CORE

SERVICE

MODULE C Hl MODULE D

A seemingly logical solution to an immediate problem.

This Field Guide diagnoses architectural disease across three domains: Enterprise Structure, Technology Strategy, and Human/Process Dynamics.

An AntiPattern is not just “bad code.” It is a recurring, systemic failure masquerading as a

solution. It forces systems to degrade, inhibits change, and multiplies complexity.</pre>

## Slide 10 {#slide-10}

**The AntiPattern Lifecycle (LIFECYCLE_FLOW&#93; (DIAGNOSTIC_PHASE&#93; &#91;Fira Code&#93; &#91;Fira Code&#93; &#91;Fira Code} St** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L07-010.webp" loading="lazy" alt="Lecture 7, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The AntiPattern Lifecycle

(LIFECYCLE_FLOW&#93;

(DIAGNOSTIC_PHASE&#93;

&#91;Fira Code&#93;

&#91;Fira Code&#93;

&#91;Fira Code}
Step1: -= Step 2: Step 3:
~~ Detect &#x27; Contextualize _ Document
\ Map the Primal Forces — &quot;Utilize the formal dual- ’
Root Sins in the and SDLM Scale. solution Template. \
legacy system. \

f &#91;Fira Code&#93; / (Fira Code&#93;
+ Step5: + Step 4:
g + Transform + Intervene

Apply Peeling the Onion
without assigning
blame.

Execute formal
software eo ,
+ _
ay &gt;

&#91;TRANSFORNATION_PHASE &#93;

CINTERVENTION_PHASE&#93;</pre>

## Slide 11 {#slide-11}

**Anatomy of a Diagnostic Template Firs Code Fes Code| |The Malady The Cure Fira Code Fira Code Name (** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L07-011.webp" loading="lazy" alt="Lecture 7, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Anatomy of a Diagnostic Template

Firs Code

Fes Code|

|The Malady The Cure

Fira Code
Fira Code

Name (Pejorative) 3-9)
“ | &lt; » Refactored Solution
Root (Name &amp; Type)

Root Causes (l----e1-4 &gt; _
N » Known Exceptions
Fira Cot
Unbalanced Forces © -+-+:¥++--}-2 3

Fira Code

Variations

Anecdotal Evidence i

= ; ..gy Code Examples
(Before/After)

Symptoms &amp; pgp.............4. &gt;
Consequences

Fira Code! —

Takeaway: Templates enforce a strict technical line of reasoning. Without this
structure, an AntiPattern is just somebody’s unstructured prose.</pre>

## Slide 12 {#slide-12}

**The Art of Formal Refactoring Concept: Altering structure to support long-term maintenance before at** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L07-012.webp" loading="lazy" alt="Lecture 7, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Art of Formal Refactoring

Concept: Altering structure to support long-term maintenance before attempting performance optimization.

Fire Code
Transformation 1:
Superclass Abstraction
Merging common implementations

of muitiple similar classes into a
single new abstract superclass.

Fira cota |
Transformation 2:
Conditional Elimination

Replacing heavy, complex
conditional statements with

dedicated new subclasses for each | |

condition. Oo | II | __, &#91; Soictass0

=a = = = =
Fire Code f — —
Transformation 3: ——s —
Aggregate Abstraction 0 a Fr ae ie

Reorganizing class relationships by os
converting brittle inheritance into a

adaptable aggregate relationships. —— |

=e
|
|</pre>

## Slide 13 {#slide-13}

**ANTI-PATTERN EVOLUTION &amp; REFACTORING STRATEGY INITIAL ATTRACTIVE SOLUTION Seems beneficial, straight** · Extraction: ocr

<details><summary>View source slide 13</summary><img src="../../assets/slides/L07-013.webp" loading="lazy" alt="Lecture 7, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">ANTI-PATTERN EVOLUTION &amp; REFACTORING STRATEGY

INITIAL
ATTRACTIVE
SOLUTION

Seems beneficial,
straightforward
implementation

|

eee

’ THE REFACTORED PATH

DEFINITION

Coined in 1995 by Andrew Koenig, an Anti-pattern is a commonly used but bad solution to a problem.
They initially appear beneficial, but ultimately present more problems than they address.

Structured, scalable,
maintainable architecture</pre>

## Slide 14 {#slide-14}

**Reframing the Rot: The Role in Software Maintenance Recognizing anti-patterns helps pinpoint structu** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L07-014.webp" loading="lazy" alt="Lecture 7, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reframing the Rot: The Role in Software Maintenance

Recognizing anti-patterns
helps pinpoint structural
weaknesses and areas for
improvement.

Eliminating anti-patterns
enhances software
evolvability, flexibility, and
developer productivity for

long-term scalability.

Healthy Acts as an educational tool,
System Core teaching developers what to
avoid and fostering better
design practices.

r
Proactive correction prevents
code degradation and limits

the growth of technical debt.

Guides refactoring efforts,
3, Refactot &lt;———— correcting the architecture
before problems escalate.

Technical debt is inevitable. An explicit vocabulary of Anti-patterns provides
the standardized toolkit required for continuous recovery and evolution.</pre>

## Slide 15 {#slide-15}

**THE PATHOLOGY OF SYSTEM DECAY Human nature drives architectural failure. AntiPatterns are not merely** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L07-015.webp" loading="lazy" alt="Lecture 7, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE PATHOLOGY OF SYSTEM DECAY

Human nature drives architectural failure. AntiPatterns are not merely technical glitches; they are documented pathologies
resulting from specific human behaviors and managerial missteps during development.

The Blueprint Reality: The difference between a programmer and an architect is that the architect calculates the cost of
decisions. Without design enforcement, systems naturally drift toward entropy.

AXTHE BLOB
AX SPAGHETTI CODE

A CUT-AND-PASTE
PROGRAMMING

POLTERGEISTS A\

FUNCTIONAL ea
DECOMPOSITION

GOLDEN HAMMER A,</pre>

## Slide 16 {#slide-16}

**ANATOMY OF AN ANTI-PATTERN Intended to provide a solution, Represents the easier or more but typical** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L07-016.webp" loading="lazy" alt="Lecture 7, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">ANATOMY OF AN ANTI-PATTERN

Intended to provide a solution, Represents the easier or more
but typically results in negative = familiar fix that fails to effectively
outcomes that impede progress. address the underlying issues.

Indicators of
Deeper Issues

Offers a quick fix yielding
Common across many projects immediate relief, but causes severe
and organizations, indicating a long-term detriments.
recurring behavioral pattern.

These traits do not exist in isolation. A short-term focus guarantees a
suboptimal result, which becomes repetitive when organizations fail to
address underlying process failures.</pre>

## Slide 17 {#slide-17}

**Isolated Anti-Patterns Concept: Stand-alone negative practices that do not immediately trigger other** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L07-017.webp" loading="lazy" alt="Lecture 7, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Isolated Anti-Patterns

Concept: Stand-alone
negative practices that do not
immediately trigger other
structural failures.

E-mail is
Dangerous

Throw It Over
the Wall

Interacting Anti-Patterns

Concept: One problem inevitably
leads to another,

compounding technical debt

and organizational dysfunction.

Death March
Projects

Analysis
Paralysis
Death by
Planning

Project
Mismanagement

The Feud

Intellectual
Violence</pre>

## Slide 18 {#slide-18}

**THE ANTI-PATTERN TAXONOMY Development Scope: Code level. Architecture Scope: System level. Managemen** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L07-018.webp" loading="lazy" alt="Lecture 7, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE ANTI-PATTERN

TAXONOMY

Development

Scope: Code level.

Architecture

Scope: System level.

Management

| Scope: Organizational level.

Technical problems and
solutions encountered directly
by programmers.

Key Examples:
e Spaghetti Code
¢ Golden Hammer
¢ Copy Paste Programming

Flawed patterns of action in
how systems are structured,
creation, and implementation.

Key Examples:
e Vendor Lock-In
¢ Stovepipe Enterprise
e The Big Ball of Mud

Problems in software
processes and development
organizations.

Key Examples:
e Micromanagement
e Analysis Paralysis
e Mushroom Management

Note: Anti-patterns can be Isolated (stand-alone) or Interacting (one problem cascading into another).</pre>

## Slide 19 {#slide-19}

**&#91;TAXONOMY: MANAGEMENT&#93; Case Study: Project Mismanagement The Breakdown Symptoms &amp; Consequences Gener** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L07-019.webp" loading="lazy" alt="Lecture 7, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&#91;TAXONOMY: MANAGEMENT&#93;
Case Study: Project Mismanagement

The Breakdown Symptoms &amp; Consequences

General Form: Mistakes made in the day-to-day running of a f
project where key activities are overlooked or minimized. Design:
Difficult to implement due to lack of an architectural
strategy.

The Project

Review:

Code inspections happen infrequently and add minimal
value.

Execution:

i &#x27; Testing requires extra effort; integration and system
| ral testing phases are plagued by defects.

Technical
Planning
Medi sBac Adequate
Quality Control pea Coverage The Refactored Solution:

(Inspection/Test) Sufficient
Code Review Implementation of rigorous, formalized Risk Management.</pre>

## Slide 20 {#slide-20}

**Architecture Anti-Patterns Common problems and mistakes in creation, implementation, and management ** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L07-020.webp" loading="lazy" alt="Lecture 7, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Architecture
Anti-Patterns

Common problems and
mistakes in creation,
implementation, and
management of software
architecture

Well... It certainly is
complicated! I&#x27;m sure our clients
will be very, very impressed!

197M Wagan

Well done, Jenkins!</pre>

## Slide 21 {#slide-21}

**THE ARCHITECTURAL HAZARD LANDSCAPE AntiPatterns emerge at distinct altitudes and lifecycles. Effecti** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L07-021.webp" loading="lazy" alt="Lecture 7, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE ARCHITECTURAL HAZARD LANDSCAPE

AntiPatterns emerge at distinct altitudes and lifecycles. Effective diagnosis requires pinpointing not just the defective

code, but the phase and scale at which the failure occurred.

PLANNING &amp;
REQUIREMENTS

MANAGEMENT

CODING &amp;
IMPLEMENTATION

SYSTEM
MAINTENANCE

a

7

APPLICATION

ARCHITECTURE</pre>

## Slide 22 {#slide-22}

**&lt;----------&gt; t The Architect&#x27;s Blueprint &amp; Hazard Manual CLINICAL PROFILE: POLTERGEISTS THE POLTERGE** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L07-022.webp" loading="lazy" alt="Lecture 7, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&lt;----------&gt;

t The Architect&#x27;s Blueprint &amp; Hazard Manual

CLINICAL PROFILE: POLTERGEISTS

THE POLTERGEIST LIFECYCLE

SCALE: APPLICATION | ROOT CAUSES:
IGNORANCE, SLOTH

GYPSY WAGON CLASS
APPERING

ALIAS: GYPSY, BIG DOIT
CONTROLLER

PEACH_CANNER_SYSTEM

O Classes with extremely limited

roles and fleeting life cycles. WASHER

RAW
aN
PEELER CONTROLLER MACHINE
-

CHOPPER

0 Stateless objects existing
purely to invoke methods in
other classes.

0 Names heavily suffixed with
_Manager or _controller.

FLAWED, OVERLY COMPLEX CONTROLLER STRUCTURE

Eradicate the transient class. Reallocate the invoking, controlling actions permanently into the associated classes they were Ly
previously directing.

a

=</pre>

## Slide 23 {#slide-23}

**&#91;TAXONOMY : . DEV&#93; Case Study: Poltergeists | Symptoms &amp; Diagnosis * Profile: Small classes with lim** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L07-023.webp" loading="lazy" alt="Lecture 7, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&#91;TAXONOMY : . DEV&#93;

Case Study: Poltergeists |

Symptoms &amp; Diagnosis

* Profile: Small classes with limited
responsibilities and a short life cycle (e.g.,
manager_, controller_, supervisor).

¢ Pathology: They are optional, uselessly spend
resources, and interfere with proper object-
oriented design.

Ghost 1

ft Ip Ghost 2
k
A y\
&gt;| Ghost 3 J Y

P| Ghost 4

Primary
Class

Destination
Class

The Refactored Solution

¢ Action: Remove them from the class hierarchy.

¢ Method: Transfer the control actions of the
poltergeist into the classes whose methods it
calls. Delete the class and insert its functionality
into the invoked class.

Primary Class Re
(Allocate Destination

responsibility to Class
larger objects)</pre>

## Slide 24 {#slide-24}

**&#91;TAXONOMY : . DEV&#93; Case Study: Poltergeists | Symptoms &amp; Diagnosis * Profile: Small classes with lim** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L07-024.webp" loading="lazy" alt="Lecture 7, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&#91;TAXONOMY : . DEV&#93;

Case Study: Poltergeists |

Symptoms &amp; Diagnosis

* Profile: Small classes with limited
responsibilities and a short life cycle (e.g.,
manager_, controller_, supervisor).

¢ Pathology: They are optional, uselessly spend
resources, and interfere with proper object-
oriented design.

Ghost 1

ft Ip Ghost 2
k
A y\
&gt;| Ghost 3 J Y

P| Ghost 4

Primary
Class

Destination
Class

The Refactored Solution

¢ Action: Remove them from the class hierarchy.

¢ Method: Transfer the control actions of the
poltergeist into the classes whose methods it
calls. Delete the class and insert its functionality
into the invoked class.

Primary Class Re
(Allocate Destination

responsibility to Class
larger objects)</pre>

## Slide 25 {#slide-25}

**&quot; “&#91;ETAXONOMY:’ ARCHITECTURE&#93; | Case Study: The Swiss Army Knife 9 ‘Symptoms &amp; Diagnosis: ------.-++** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L07-025.webp" loading="lazy" alt="Lecture 7, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&quot; “&#91;ETAXONOMY:’ ARCHITECTURE&#93; |

Case Study: The Swiss Army Knife 9

‘Symptoms &amp; Diagnosis: ------.-+++.. +... | -The- Refactored Solution -
+ Profile: An excessively complex class interface where the : | « Methodology: Provide guidelines for complicated standards,
designer attempts to provide for all possible uses. : : templates for exception handling, and define a “Software

Profile” (a documented convention explaining how to use

« Pathology: Results in a complicated interface with many
complex technology).

overloaded names.

Contract
Interfaces</pre>

## Slide 26 {#slide-26}

**CLINICAL PROFILE: FUNCTIONAL DECOMPOSITION BEFORE &amp; AFTER SPATIAL MAP ALIAS: NO 00 ANTIPATTERN SCALE** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L07-026.webp" loading="lazy" alt="Lecture 7, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">CLINICAL PROFILE: FUNCTIONAL DECOMPOSITION

BEFORE &amp; AFTER SPATIAL MAP

ALIAS: NO 00 ANTIPATTERN

SCALE: APPLICATION | ROOT CAUSES:
SLOTH, GREED | |

Change Financial Status j
Customer Loan
CLASSES POSSESS FUNCTION NAMES Same Change Financial Status Rape Calculate Loan
(E.G., CALCULATE_INTEREST) . Add Customer Calculate Loan Payment
ule
kx&#93; ALL ATTRIBUTES ARE PRIVATE

Add Customer ‘Loan Calculate Interest
AND ONLY USED INSIDE A SINGLE &#93; J
EXECUTION. Update Address Calculate Interest —

Update Address
x&#93; ZERO LEVERAGING OF INHERITANCE Aix Dement
OR POLYMORPHISM.

Customer Payment Loan Payment

Payment

Calculate Payment Schedule

IN ¢ Alter Payment Schedule

PRESCRIPTION: OBJECT-ORIENTED REENGINEERING

Formulate a design model from the user&#x27;s viewpoint. Consolidate single-method
helper classes into broader domain concepts. Rewrite purely stateless classes
as global functions if necessary.</pre>

## Slide 27 {#slide-27}

**&#91;TAXONOMY: ARCHITECTURE&#93; Case Study: Reinvent the Wheel The Deceptive Origin Mindset: “Our problem i** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L07-027.webp" loading="lazy" alt="Lecture 7, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&#91;TAXONOMY: ARCHITECTURE&#93;

Case Study: Reinvent the Wheel

The Deceptive Origin

Mindset: “Our problem is unique.” Developers have
minimal knowledge of each other&#x27;s code.

Action: Building systems from the ground up while
ignoring related legacy systems and reusable assets.

invent

Symptoms

* Closed system architectures with no provision for reuse,
interoperability, or change management.

¢ Replication of commercial off-the-shelf (COTS)
components.

« Inability to deliver desired features on time/budget.

¢ Corporate knowledge is left un-leveraged.

Refactored Solution

¢ Action 1: Take advantage of existing,
tested, and available systems.

Action 2: Perform Architecture Mining to
discover and integrate reusable corporate
assets.</pre>

## Slide 28 {#slide-28}

**The Cure: Architecture Mining module Legacy1 { struct GeoCoords { double lat, 41. Model Representati** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L07-028.webp" loading="lazy" alt="Lecture 7, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Cure: Architecture Mining

module Legacy1 {
struct GeoCoords {
double lat,

41. Model Representative Tech

Extract interfaces from legacy
systems and products using ISO IDL
to ensure language independence.

2. Generalize to Best-of-Breed 3. Refine the Design

Don&#x27;t settle for the lowest common Incorporate top-down design
denominator. Create a generalized information and refine via
“strawman” specification that architecture trade-offs.
captures common functionality.</pre>

## Slide 29 {#slide-29}

**Threat Profile: Golden Hammer Symptoms Developers lack alternative approach knowledge; new developme** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L07-029.webp" loading="lazy" alt="Lecture 7, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Threat Profile: Golden Hammer

Symptoms

Developers lack alternative approach knowledge;
new development relies heavily on a specific
vendor/technology.

Root Cause

A team gains proficiency in one tool and
applies it to every problem domain.

Consequences

Preordained solutions that leave out necessary
features; inferior performance and scalability
compared to industry standards.</pre>

## Slide 30 {#slide-30}

**Threat Profile: Spaghetti Code - STATEMENT aq va EXECUTION THREAD aN Va EXECUTION THREAD rd EXECUTIO** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L07-030.webp" loading="lazy" alt="Lecture 7, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Threat Profile: Spaghetti Code
- STATEMENT aq

va EXECUTION THREAD

aN Va EXECUTION THREAD
rd

EXECUTION
THREAD

Symptoms i

Methods are highly process-oriented; oe
methods have no parameters and rely on at DEPENDENCY |
global/class variables; predictable object \ ‘\
usage. i— ©

Root Cause

Lack of an underlying domain model;
failure to utilize object orientation.

Consequences

Code is practically impossible to maintain,
understand, or reuse.

VARIABLES

SPAGHETTT COOE STRUCTURE
~ DEVEATLON FRON OOP

&gt;</pre>

## Slide 31 {#slide-31}

**Threat Profile: The Blob Symptoms Single class with many attributes/operations; controller class wit** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L07-031.webp" loading="lazy" alt="Lecture 7, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Threat Profile: The Blob

Symptoms

Single class with many attributes/operations;
controller class with simple data-object classes.

Root Cause

Lack of architecture or its enforcement; migrated
legacy designs.

Consequences

Lost Object-Oriented advantages; excessively
expensive to load into memory.

Known Exception

Acceptable only when wrapping legacy systems.</pre>

## Slide 32 {#slide-32}

**Threat Profile: Stovepipe System Visual Evidence Symptoms Documentation does not match implementatio** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L07-032.webp" loading="lazy" alt="Lecture 7, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Threat Profile: Stovepipe System

Visual Evidence

Symptoms

Documentation does not match
implementation; users invent workarounds;
architects unfamiliar with key aspects.

Root Cause

Multiple infrastructure mechanisms; lack of
abstraction; tight coupling.

Consequences

Brittle, unmaintainable architecture with

excessive client code.</pre>

## Slide 33 {#slide-33}

**) 1 \\ ty &quot;0 K) \ SX f f Order(N x N) Complexity Subsystems integrated in an ad hoc, 7 point-to-poin** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L07-033.webp" loading="lazy" alt="Lecture 7, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">)

1

\\

ty
&quot;0
K)
\
SX
f

f Order(N x N) Complexity

Subsystems integrated in an ad hoc,
7 point-to-point manner.

aii Brittle implementation with hidden

50
TX
\\( y

ty

implicit dependencies.

aaee|| &#91;sae&#93; | &#91;ecm&#93; | eee &gt; Every new extension exponentially
Analysis Retrieval Retrie

etrieval
lient

increases system complexity.

“Every component is a stovepipe.
System modifications become
wi Ss increasingly likely to introduce
oe eee ee ae new serious bugs.”</pre>

## Slide 34 {#slide-34}

**The Cure: Component Architecture e) Order(N) Complexity P(N) = Order(N) + i.nv(ne(N)&quot; ( Order&#91;1 - ch** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L07-034.webp" loading="lazy" alt="Lecture 7, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Cure: Component Architecture

e) Order(N) Complexity
P(N) = Order(N) + i.nv(ne(N)&quot;
( Order&#91;1 - chaper&#93;)

Common Component Interface |€-- Refactoring Steps

@ Abstract: Subsystems are modeled
abstractly; hide implementation details.

2. &#93; Define: Create an Order(N) base level of
common functionality (e.g., ISO IDL).

3. &#93; Discover: Incorporate metadata via
Order (N) Naming and Trading services for dynamic
run-time binding.</pre>

## Slide 35 {#slide-35}

**The Architect&#x27;s Blueprint &amp; Hazard Manual CLINICAL PROFILE: LAVA FLOW FAUX ID BADGE THE LAVA FLOW TI** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L07-035.webp" loading="lazy" alt="Lecture 7, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Architect&#x27;s Blueprint &amp; Hazard Manual

CLINICAL PROFILE: LAVA FLOW

FAUX ID BADGE THE LAVA FLOW TIMELINE

ALIAS: DEAD CODE
SCALE: APPLICATION | ROOT CAUSES: AVARICE, GREED, SLOTH

CURRENT

&lt;———— Active R&amp;D Code

ZA A AMM MAM MEM aaa

4 SYMPTOM CHECKLIST Y

,aAM MMMM we ee ee ee A

Lead Engineer left. New
Lead had “better” approach,

% Project started ——&gt; y \ but was nervous about
ae to se “4 — is z) SS ee deleting stuff until he was
undocumented and no’ = more familiar with the code
understood by current staff. DDE leveraged ——&gt;
V : . = ZAl&lt;— Oops, DDE no longer
oe Unjustifiable variables and } JS supported - but save the
trial approaches left in SS code, Wen use Eton

production.

J) Tais class ans eritten by soosane earlier (Alest) te sxpepe the Indesing

Developers actively working 1 i gee: aa Waki —
Support for Java 1.1

1) Nee: need to add additional stoff here... USed anywhere

soper (sb);

around modules for fear of
breaking the system.

ss Support for JavaBeans

Halt active development until a clear architecture is defined. Conduct system discovery to isolate genuinely
necessary components, and aggressively delete dead code. Rely on stable, documented interfaces.</pre>

## Slide 36 {#slide-36}

**Threat Profile: Lava Flow Symptoms Undocumented complex functions; whole blocks of commented-out cod** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L07-036.webp" loading="lazy" alt="Lecture 7, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Threat Profile: Lava Flow

Symptoms

Undocumented complex functions;
whole blocks of commented-out code;
unused obsolete interfaces.

Causes

“Lone wolf” development; lack of
configuration management;
architectural scars from iterative
processes.

Consequences

Code becomes impossible to document
or safely modify.

Active Iterative
Development

Architectural Scars &amp;
Partially Used Interfaces

,

Dead, Obsolete Code
(Lone Wolf Legacy)</pre>

## Slide 37 {#slide-37}

**The Anti-Pattern Diagnostic Matrix Threat Level | Anti-Pattern Primary Symptom Macro : Large semanti** · Extraction: ocr

<details><summary>View source slide 37</summary><img src="../../assets/slides/L07-037.webp" loading="lazy" alt="Lecture 7, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Anti-Pattern Diagnostic Matrix

Threat Level | Anti-Pattern Primary Symptom

Macro : Large semantic gap
(Architecture) stovepipes System between docs and code
Macro Goldenttianmen Inferior performance;
(Architecture) forced architecture
Micro Single class controlling
(Codebase) this Bugs everything

Micro tavalElow Blocks of

(Codebase) dead/uncommented code
Micro a Highly process-oriented
(Codebase) Seenoae (Ost: methods

Root Cause

Ad hoc integration lacking
abstraction

Over-reliance on a single
known technology

Lack of Object-Oriented
architecture

Uncontrolled distribution
of unfinished code

No underlying domain
model

Business Impact

No interoperability; changes
are incredibly difficult.

Awkward/missing features;
dictated by vendor.

Lost 00 advantages; too
complex to test/reuse.

Impossible to document or
safely improve.

Code is completely locked
and difficult to reuse.</pre>

## Slide 38 {#slide-38}

**THE ARCHITECTURE DEFENSE STRATEGY Curing individual AntiPatterns is a reactive measure. True archite** · Extraction: ocr

<details><summary>View source slide 38</summary><img src="../../assets/slides/L07-038.webp" loading="lazy" alt="Lecture 7, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE ARCHITECTURE DEFENSE STRATEGY

Curing individual AntiPatterns is a reactive measure. True architectural health requires a systemic defense
strategy. The solutions to the AntiPatterns reveal four

is

Defend against The Golden
Hammer and Continuous
Obsolescence by heavily
utilizing standard interface
specifications (CORBA,
TCP/IP, IDL) rather than
proprietary hooks.

{ 3. Invest in Black-Box
Reuse: Defend against
Cut-and-Paste
Programming by hiding
implementation details and
connecting via late-binding

| interfaces.

universal ma

ndates:

é 2. Define Contracts: AN

Defend against The Blob and
Functional Decomposition by
organizing object operations
into cohesive, singular
domains rather than

_ |. procedural sequences.

4. Enforce Configuration

Management: Defend against
Lava Flow and Spaghetti
Code by actively maintaining
design models, policing the
architecture, and never

allowing R&amp;D code to quietly
solidify into production.</pre>

## Slide 39 {#slide-39}

**The Dual-Layer Refactoring Framework Strategic Refactoring (Macro) Tactical Refactoring (Micro) High** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L07-039.webp" loading="lazy" alt="Lecture 7, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Dual-Layer Refactoring Framework

Strategic Refactoring (Macro) Tactical Refactoring (Micro)

High-level changes focusing on overall Smaller changes improving the quality of
structure and design. individual components or modules.

Fix architecture-level anti-patterns Heal codebase-level rot (The Blob,
(Stovepipe, Golden Hammer). Lava Flow, Spaghetti Code).

Primary Methods Primary Methods
Microservices: Decomposing monoliths Extract Hierarchy Extract Method
Domain-Driven Design: Creating cohesive systems

Componentization: Breaking down complexity palaiie earn ees</pre>

## Slide 40 {#slide-40}

**Strategic Intervention: Separate Domain from Presentation Transitioning from a tangled 2-tier system** · Extraction: ocr

<details><summary>View source slide 40</summary><img src="../../assets/slides/L07-040.webp" loading="lazy" alt="Lecture 7, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Strategic Intervention: Separate Domain from
Presentation

Transitioning from a tangled 2-tier system to a clean 3-tier architecture (e.g., MVC or MVP).

3-Tier Clean Architecture

Database Database</pre>

## Slide 41 {#slide-41}

**Strategic Intervention: Convert Procedural to Objects Procedural Design The Approach Object Design F** · Extraction: ocr

<details><summary>View source slide 41</summary><img src="../../assets/slides/L07-041.webp" loading="lazy" alt="Lecture 7, slide 41; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Strategic Intervention:
Convert Procedural to Objects

Procedural Design The Approach Object Design

Function Function Function Object
Blocki Block2 Block3

Data
Packet

Data Function Function Function Behavior
Packet Block1 Block2 Block3

Data Entities</pre>

## Slide 42 {#slide-42}

**Tactical Intervention: Extract Hierarchy VISUAL DIAGRAM Factory Method Intermediate The Superclass &quot;** · Extraction: ocr

<details><summary>View source slide 42</summary><img src="../../assets/slides/L07-042.webp" loading="lazy" alt="Lecture 7, slide 42; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Tactical Intervention: Extract Hierarchy

VISUAL DIAGRAM

Factory Method

Intermediate

The Superclass
&quot; Classes

Subclasses

METHODOLOGY

Create specialized Build a factory method in Reroute all legacy calls Implement the Template
subclasses for distinct the superclass that from the old superclass Method pattern for
behaviors previously returns instances of the constructor to this new shared logic.

trapped in the superclass. appropriate new subclass. | | factory method.</pre>

## Slide 43 {#slide-43}

**Tactical Intervention: Use Factory Methods The Standard Mechanism Superclass Factory Method A superc** · Extraction: ocr

<details><summary>View source slide 43</summary><img src="../../assets/slides/L07-043.webp" loading="lazy" alt="Lecture 7, slide 43; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Tactical Intervention: Use Factory Methods

The Standard Mechanism

Superclass
Factory Method A superclass factory method returns an object
A defined by an interface. When subtyped, the

I factory method is overridden to return a
concrete class.

—_ Interface Object

Subtyped Class }——&gt;} Concrete Class Instance

1. Object Creation 2. Parameterized

Instantiation

3. Conditional

Avoids redundant code ETI SEN OT

scattered throughout the
codebase.

Dynamically creates objects
with different configurations
based on inputs.

Intelligently determines which
object to create at runtime.</pre>

## Slide 44 {#slide-44}

**Rules of Engagement: Using AntiPatterns Safely Warning: AntiPatterns are intellectual tools to build** · Extraction: ocr

<details><summary>View source slide 44</summary><img src="../../assets/slides/L07-044.webp" loading="lazy" alt="Lecture 7, slide 44; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Rules of Engagement: Using AntiPatterns Safely

Warning: AntiPatterns are intellectual
tools to build awareness, not weapons

to assign blame in a dysfunctional
environment. If it&#x27;s not broken, don’t
fix it.

The Peeling the Onion Intervention Technique

. N

&#91;Fira code) L. (Fira code&#93;2 &#91;Fira Code&#93;
What is the What are | What are YOU
precise others doing | | doing to
problem? doing to contribute

contribute to this

to this problem?

S| problem?
1 | &gt; Ne</pre>

## Slide 45 {#slide-45}

**Educational Video lectures Anti-Patterns in Software Engineering • https://www.youtube.com/watch?v=6** · Extraction: native

<details><summary>View source slide 45</summary><img src="../../assets/slides/L07-045.webp" loading="lazy" alt="Lecture 7, slide 45; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Educational 
Video lectures
Anti-Patterns in Software Engineering
• https://www.youtube.com/watch?v=6lO8qQp4w14
Software development Anti-Patterns
• https://www.youtube.com/watch?v=igLT2GHh-zQ 
Software Development Anti pattern: Blob - The 
god class (20 min)
• https://www.youtube.com/watch?v=uWtuXbJ-Fm8</pre>

