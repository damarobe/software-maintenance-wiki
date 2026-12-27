# Lecture 6 · Source reference

**Source:** Lecture 6. Software Smells (2026).pdf. **Pages:** 37.

[Read the textbook chapter](../lectures/lecture-06.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**atl Peelection at the end -adé »_ob.select= 1 ~ lected” + str(modifier, ‘Weirror_ob.select = @ ® bpy** · Extraction: ocr

<details><summary>View source slide 1</summary><img src="../../assets/slides/L06-001.webp" loading="lazy" alt="Lecture 6, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">atl

Peelection at the end
-adé
»_ob.select= 1 ~

lected” + str(modifier,
‘Weirror_ob.select = @
® bpy.context.selected_obi
a.objects&#91;one.name&#93; . se!

@rint(“please select exactly

~- OPERATOR CLASSES

Code Smells &amp;
Refactorings

Robertas DamaSevicius
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**Motivation • How to know that software code needs maintenance? – Check the quality • Issues with cod** · Extraction: native

<details><summary>View source slide 2</summary><img src="../../assets/slides/L06-002.webp" loading="lazy" alt="Lecture 6, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Motivation
• How to know that software code needs maintenance? – Check the quality
• Issues with code quality leading to a maintenance problems
• But, software metrics are difficult to analyze and interpret
||
• Code smell – a metaphor of poor code
• Anti-pattern – a metaphor of poor design decisions
||
• Better understanding what to do than software metrics
• Refactoring strategies to eliminate them, 
• Overall improvement in software evolution process</pre>

## Slide 3 {#slide-3}

**Code smell – “bad” code • A code smell is a surface indication that usually corresponds to a deeper ** · Extraction: native

<details><summary>View source slide 3</summary><img src="../../assets/slides/L06-003.webp" loading="lazy" alt="Lecture 6, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Code smell – “bad” code
• A code smell is a surface indication that usually 
corresponds to a deeper problem in software 
system.
• —Martin Fowler
• Related to bad program structure and poor 
programming practices
• Code Smells are signals that code should be 
refactored in to improve extendability, readability, 
and supportability, and maintainability</pre>

## Slide 4 {#slide-4}

**Warning Signs of System Decay System Dashboard Frequent — Overly Failures I Complex High incidence o** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L06-004.webp" loading="lazy" alt="Lecture 6, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Warning Signs of System Decay

System Dashboard

Frequent — Overly

Failures I Complex

High incidence of e ren Structure

critical bugs and acy Deep inheritance

system crashes. e hierarchies and

tangled dependencies.

Deficient @-% High Personnel

Documentation ee Turnover

Ga GR Frequent loss of domain

KY knowledge and team

instability.

Outdated or missing code
comments and API guides.

Too Large 2
a
Components =
Monolithic modules =|
exceeding z
recommended 2
size limits. “WIE

Fragmented
Tech Stack

Inconsistent use of multiple
languages and frameworks.

ee

Insight: Code smells are the micro-level surface indications of these macro-level structural failures.</pre>

## Slide 5 {#slide-5}

**The Pathology of Technical Debt Path A: The Right Way &gt; Action: Use best practices, develop best des** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L06-005.webp" loading="lazy" alt="Lecture 6, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Pathology of Technical Debt

Path A: The Right Way

&gt; Action: Use best practices,
develop best design.

&gt; Short-term: Takes longer
to implement.

=&gt; Long-term: Maintainable,
extensible system.
JetBrains Mono

Path B: The Fast Way
(Technical Debt)

4 Action: Rush the design,
ignore crucial decisions to
save time.

A Short-term: Immediate
delivery.

A Long-term: Introduces
code smells. Forces future
re-work.</pre>

## Slide 6 {#slide-6}

**The Systemic Ripple Effect Maintainability O| Effort/Cost on software product 4 Reliability 0&#93; Chang** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L06-006.webp" loading="lazy" alt="Lecture 6, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Systemic Ripple Effect

Maintainability

O| Effort/Cost

on software product 4 Reliability

0&#93; Change proneness

Testability

Software \
Smell

Performance

on software development processes

Smells are not
isolated aesthetic
flaws; they act as
a drag

coefficient on
product reliability

and team velocity.</pre>

## Slide 7 {#slide-7}

**Early Warning Systems Metrics Machine learning O O &#91;History }O Mathods O | Rules/Heuristics i! Optim** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L06-007.webp" loading="lazy" alt="Lecture 6, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Early Warning Systems

Metrics

Machine learning

O
O

&#91;History }O Mathods
O |

Rules/Heuristics

i!

Optimization | CE

Detection requires a multi-layered approach, combining rigid heuristic rules with

historical repository analysis to catch degrading quality before it ossifies.</pre>

## Slide 8 {#slide-8}

**Triage: The Smell Detection Matrix Smell Smell Introduced As TRONS, No action _ ; It is infeasible t** · Extraction: ocr

<details><summary>View source slide 8</summary><img src="../../assets/slides/L06-008.webp" loading="lazy" alt="Lecture 6, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Triage: The Smell Detection Matrix

Smell Smell
Introduced As TRONS, No action _ ;
It is infeasible
to refactor
SN. score &lt;
The detection
was wrong

Refactor it

Note: Software metrics are rigid and difficult to interpret. Smells
provide a qualitative, pragmatic heuristic for when to intervene.</pre>

## Slide 9 {#slide-9}

**The Prime Directive of Refactoring Reengineering Pipeline A set of transformations guaranteed to pre** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L06-009.webp" loading="lazy" alt="Lecture 6, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Prime Directive of Refactoring

Reengineering Pipeline

A set of transformations

guaranteed to preserve
program behavior while
removing bad smells.

XCUSE ME BUT...YOUR COD</pre>

## Slide 10 {#slide-10}

**Taxonomy of Code Pathologies (© Main Groups of Bad Code Smells = 0 the *Bleaters SS eee grown too la** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L06-010.webp" loading="lazy" alt="Lecture 6, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Taxonomy of Code Pathologies

(© Main Groups of Bad Code Smells

= 0 the *Bleaters SS eee grown too large to

(9 /Object-Orientation Abusers Incorrect application of OOP principles.

i:

&gt; (D /The Change Preventers Smells that hinder software evolution.
ize (D /The Dispensables Unnecessary code that should be deleted.
&gt; (D /The Couplers Issues with tight system coupling.

A) NotebookLM</pre>

## Slide 11 {#slide-11}

**Bloaters • Bloaters are code, methods and classes that have increased so much that they are hard to ** · Extraction: native

<details><summary>View source slide 11</summary><img src="../../assets/slides/L06-011.webp" loading="lazy" alt="Lecture 6, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Bloaters
• Bloaters are code, methods and classes 
that have increased so much that they 
are hard to work with
• Accumulate over time as the program 
evolves (remember Lehman’s 6th law)
• Long Method
• Large Class
• Primitive Obsession
• Long Parameter List
• Data Clumps</pre>

## Slide 12 {#slide-12}

**Diagnostic: Long Method | Vitals ¢ Category: Bloater e Rule of Thumb: Method exceeds 20-30 Lines of ** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L06-012.webp" loading="lazy" alt="Lecture 6, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Long Method

| Vitals

¢ Category: Bloater
e Rule of Thumb: Method exceeds 20-30 Lines
of Code (doesn&#x27;t fit on one screen).

Anatomical Diagram

—— a

Prescription: Extract Method

function printOwing(invoice) {
printBanner();
let outstanding = calculateQutstanding();
//print details
console.log(*name: ${invoice.customer} &gt;);
console.log(*amount: ${outstanding}*);

y

function printOwing(invoice) {
printDetails (outstanding) ;
function printDetails(outstanding) {

console.log(*name: ${invoice.customer}*);
console.log(*amount: ${outstanding} &gt;);</pre>

## Slide 13 {#slide-13}

**Diagnostic: Long Parameter List Vitals Category: Bloater Rule of Thumb: More than 5 parameters in a ** · Extraction: ocr

<details><summary>View source slide 13</summary><img src="../../assets/slides/L06-013.webp" loading="lazy" alt="Lecture 6, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Long Parameter List

Vitals
Category: Bloater

Rule of Thumb: More than 5 parameters in a
method signature.

Anatomical Diagram

rmae)} &gt; &#91;@&#93;

Prescription: Introduce Parameter Object

Before

function amountInvoiced(startDate, endDate) {...}
function amountReceived(start0ate, enddate) {...}
function amountOverdue(start0ate, enddate) {..}

Vv

After

function amountInvoiced(aDateRange) {...}
function amountReceived(aDateRange) {...}
function amountOverdue(aDateRange) {...}</pre>

## Slide 14 {#slide-14}

**Diagnostic: Data Clumps Vitals Prescription: Extract Class Category: Bloater Before class Person { D** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L06-014.webp" loading="lazy" alt="Lecture 6, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Data Clumps

Vitals Prescription: Extract Class

Category: Bloater Before
class Person {

Diagnosis: Several variables are always used
together (&gt; 5 variables).

w

“4

Anatomical Diagram

After
class Person {</pre>

## Slide 15 {#slide-15}

**Diagnostic: Primitive Obsession Vitals Prescription: Replace Data Value with Category: Bloater Objec** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L06-015.webp" loading="lazy" alt="Lecture 6, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Primitive Obsession

Vitals Prescription: Replace Data Value with

Category: Bloater Object

Diagnosis: Relying on primitive data types (strings, Before

ints) for complex concepts (e.g., zip codes, A ewe .o.

priorities) instead of dedicated objects. orders.filter(o =&gt; high === o.priority ||
rush === o.priority);

Anatomical Diagram al

After

orders.filter(o =&gt; o.priority.
higherThan(new Priority(&quot;normal&quot;)));</pre>

## Slide 16 {#slide-16}

**Diagnostic: Large Class The Pathology The Prescriptions 1. Extract Class: Split into components. 2. ** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L06-016.webp" loading="lazy" alt="Lecture 6, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Large Class

The Pathology The Prescriptions

1. Extract Class: Split into
components.

2. Extract Subclass: Isolate
specific behaviors.

Vitals
e More than 10 methods/fields. 3. Duplicate Observed Data:
e Accumulates slowly over time Decouple domain data from UI.

(Lehman’s 6th Law).</pre>

## Slide 17 {#slide-17}

**Object-Orientation Abusers • Incomplete or incorrect application of object-oriented programming prin** · Extraction: native

<details><summary>View source slide 17</summary><img src="../../assets/slides/L06-017.webp" loading="lazy" alt="Lecture 6, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Object-Orientation Abusers
• Incomplete or incorrect application of 
object-oriented programming principles.
• Data Class
• Switch Statements
• Parallel Inheritance Heararchies
• Alternative Classes with Different 
Interfaces
• Temporary Field
• Refused Bequest</pre>

## Slide 18 {#slide-18}

**Diagnostic: Alternative Classes, Different Interfaces Vitals Prescriptions Category: OO Abuser Renam** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L06-018.webp" loading="lazy" alt="Lecture 6, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Alternative Classes, Different Interfaces

Vitals Prescriptions

Category: OO Abuser Rename Method
Diagnosis: Two classes perform highly similar class Organization {
responsibilities but have completely different Bret } lini a?

4

class Organization {

method names or interfaces.

Anatomical Diagram CM get title’) 1...

Move Method

class Account {

Lou Before get overdraftCharge() {...}
}

class AccountType {
After get overdraftCharge() {
be

‘A\ NotebookLM</pre>

## Slide 19 {#slide-19}

**Diagnostic: Refused Bequest Vitals Category: OO Abuser Diagnosis: A subclass inherits methods/data i** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L06-019.webp" loading="lazy" alt="Lecture 6, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Refused Bequest

Vitals

Category: OO Abuser

Diagnosis: A subclass inherits methods/data it
doesn&#x27;t need. Violates the Liskov Substitution
Principle.

Anatomical Diagram

Prescription: Replace Inheritance with Delegation

Before

@UASS &#91;LIS te ao}
Class Stack extends List {...}

M4

class Stack {
constructor() {
this._storage = new List();
}
}
class List {...}</pre>

## Slide 20 {#slide-20}

**Diagnostic: Temporary Field Vitals Category: 00 Abuser Diagnosis: Fields in a class that are only us** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L06-020.webp" loading="lazy" alt="Lecture 6, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnostic: Temporary Field

Vitals
Category: 00 Abuser

Diagnosis: Fields in a class that are only used
by one specific method, floating pointlessly the
rest of the time.

Anatomical Diagram

a &gt;
f(M)

Prescription: Replace Method with Object
Before

function score(candidate, medicalExam, scoringGuide) {
let result = 0;
let healthLevel = 0;
// long body code

Class Scorer {
constructor(candidate, medicalExam, scoringGuide) {
this._candidate = candidate;
this._medicalExam = medicalExam;

this._scoringGuide = scoringGuide;

execute() {
this._result = 0;
this._healthLevel = 0;
// long body code

A) NotebookLM</pre>

## Slide 21 {#slide-21}

**The Refactoring Toolkit Symptom (Sme11) Long Method Long Parameter List Data Clumps Primitive Obsess** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L06-021.webp" loading="lazy" alt="Lecture 6, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Refactoring Toolkit

Symptom (Sme11)
Long Method

Long Parameter List
Data Clumps
Primitive Obsession
Large Class
Alternative Classes
Refused Bequest
Temporary Field

Category
Bloater
Bloater
Bloater
Bloater
Bloater
00 Abuser
00 Abuser
00 Abuser

Prescribed Transformation

Extract Method / Decompose Conditional
Introduce Parameter Object

Extract Class

Replace Data Value with Object

Extract Class / Subclass

Rename / Move Method

Replace Inheritance with Delegation

Replace Method with Object

Code smells are not failures; they are signals. Diagnose accurately. Refactor cleanly. Preserve behavior.

A) NotebookLM</pre>

## Slide 22 {#slide-22}

**Family I: Change Preventers If you need to change something in one place, you are forced to make cas** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L06-022.webp" loading="lazy" alt="Lecture 6, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Family I: Change
Preventers

If you need to change
something in one place,
you are forced to make
cascading changes in
many other places.

Known Variants:

v ‘Divergent Change”

¥ ~Parallel Inheritance Hierarchies”
¥ “Shotgun Surgery”</pre>

## Slide 23 {#slide-23}

**Divergent Change Symptom: Any single modification The Antidote: Extract Class / Extract requires cha** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L06-023.webp" loading="lazy" alt="Lecture 6, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Divergent Change

Symptom: Any single modification The Antidote: Extract Class / Extract

requires changes across several SubClass / Extract SuperClass. By

unrelated methods within the same class. — actively splitting the entity, we isolate
+ reasons to change.

Before After

CS</pre>

## Slide 24 {#slide-24}

**Parallel Inheritance Hierarchies Symptom: Before Creating a subclass for one class necessitates crea** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L06-024.webp" loading="lazy" alt="Lecture 6, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Parallel Inheritance Hierarchies

Symptom: Before

Creating a subclass for one
class necessitates creating a
matching subclass for
another. Incorrect subclassing
leads to duplicated
structures.

The Antidote:

Move Method / Move Field
Move Method / Move Field.
Consolidate the parallel
branches to eliminate the After
mirrored duplication.</pre>

## Slide 25 {#slide-25}

**Family Il: Dispensables Pointless and unneeded code whose absence would render the codebase cleaner,** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L06-025.webp" loading="lazy" alt="Lecture 6, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Family Il:
Dispensables

Pointless and unneeded
code whose absence would
render the codebase
cleaner, more efficient, and
easier to comprehend.

Known Variants:

v¥ “Comments” Vv “Dead Code”
v “Duplicate Code Vv “Lazy Class”
v “Data Class~ Vv “Speculative Generality</pre>

## Slide 26 {#slide-26}

**‘Curing Duplication &amp; Toxic Comments Symptom: Code requires extensive comments to be understood, or ** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L06-026.webp" loading="lazy" alt="Lecture 6, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">‘Curing Duplication &amp; Toxic Comments

Symptom: Code requires extensive comments to be understood, or identical logic is repeated.

function foundPerson(people) {
for(let i = 0; i &lt; people.length; it+) {

| ff Vs if (people&#91;i&#93; === &#x27;Don&#x27;) return &#x27;Don&#x27;;

&#91;nm | if (people&#91;i&#93; === ‘John&#x27;) return ‘John&#x27;;
name if (people&#91;i&#93; === &#x27;Kent&#x27;) return ‘Kent&#x27;;
}
return &#x27;&#x27;;
}
function foundPerson(people) { The Antidote: Rename
const candidates = &#91;&#x27;Don&#x27;, ‘John&#x27;, ‘Kent&#x27;&#93;; variables for meaning. —
return people.find(p =&gt; candidates.includes(p)) || &#x27;&#x27;; Substitute manual algorithms
} with modern built-in methods.</pre>

## Slide 27 {#slide-27}

**Pruning Dead &amp; Lazy Code Lazy Class Remove Dead Code outright. No mercy. if(false) { doSomethingThat** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L06-027.webp" loading="lazy" alt="Lecture 6, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Pruning Dead &amp; Lazy Code Lazy Class

Remove Dead Code outright. No mercy.

if(false) {
doSomethingThatUsedToMatter () ;

Collapse Hierarchy. Merge useless subclasses.

Before

class Employee {...}
class Salesman extends Employee {...}

After ae

class Employee {...}

‘A\ NotebookLM</pre>

## Slide 28 {#slide-28}

**Family Ill: Couplers Core Definition Excessive, inappropriate coupling between classes. When distinc** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L06-028.webp" loading="lazy" alt="Lecture 6, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Family Ill: Couplers

Core Definition

Excessive, inappropriate
coupling between classes.
When distinct modules
become dangerously
entangled, boundesed,
boundaries dissolve.

Known Variants:

‘Feature Envy”
“Inappropriate Intimacy”
“Incomplete Library Class*
“Message Chains~

*Middle Man~

NIN NS</pre>

## Slide 29 {#slide-29}

**Feature Envy &amp; Intimacy Symptom: A method accesses data of another object more than its own, or a cl** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L06-029.webp" loading="lazy" alt="Lecture 6, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Feature Envy &amp; Intimacy

Symptom: A method accesses data of another object more than its
own, or a class deeply uses internal fields of another.

The Antidote: Extract Class / Move Method. Pull envious logic out and
sever inappropriate ties.

|

mT

ON

ii
He</pre>

## Slide 30 {#slide-30}

**The Diagnostic Matrix Intimacy classes PRIMARY PRESCRIPTION FAMILY SPECIFIC PATHOLOGY | DEFINING SYM** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L06-030.webp" loading="lazy" alt="Lecture 6, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Diagnostic Matrix

Intimacy

classes

PRIMARY PRESCRIPTION
FAMILY SPECIFIC PATHOLOGY | DEFINING SYMPTOM (REFACTORING)
, 1 change requires
Divergent Change / ; Extract Class / Move
Granger Teverieys Paralliel Inheritance eeervalt uy Method
methods
; Duplicate Code / Pointless code Extract Method /
Dispensables Dead Code / dragging system Remove / Collapse
Lazy Class efficiency Hierarchy
Feature Envy / Excessive tangling
Couplers : ree Move Method /
Inappropriate between distinct Extract Class</pre>

## Slide 31 {#slide-31}

**The Underlying Pathology All software smells, regardless of their family, are ultimately failures of** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L06-031.webp" loading="lazy" alt="Lecture 6, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Underlying Pathology

All software smells, regardless of their family,
are ultimately failures of basic design physics.

Low Cohesion High Coupling
41 &#91;-

Change Preventers and Couplers occur when
Dispensables occur when elements that should be
elements that belong together isolated become fused.
are torn apart or bloated.</pre>

## Slide 32 {#slide-32}

**Daily Developer Hygiene (Deodorants) Steps to ensure smells do not surface unexpectedly. ss ae . Sin** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L06-032.webp" loading="lazy" alt="Lecture 6, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Daily Developer Hygiene (Deodorants)

Steps to ensure smells do not surface unexpectedly.

ss ae . Single

Keep it Simple Use Abstraction Resnorieibalty

(KISS) Separate (SRP)

Clear, concise, easily functionality 7 5

understandable. into distinct modules. One defined behavior
per module.
Refactor

Gry __ Don&#x27;t Repeat Keep It Small - Regularly
Yourself (DRY) A Focused classes are A sl
is ‘ ; ow the rot through
Reuse functionality. \) easier to modify. constant pruning.</pre>

## Slide 33 {#slide-33}

**The Ultimate Antidote: Separation by Interface v Prevent relationship-based smells before they form.** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L06-033.webp" loading="lazy" alt="Lecture 6, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Ultimate Antidote:
Separation by Interface

v Prevent relationship-based
smells before they form.

¥ Separate objects by a
well-defined interface.

Y Direct all interactions through
these strict boundaries.

Once strict boundaries are implemented and respected, ongoing

maintenance ceases to be surgery and becomes simple assembly.</pre>

## Slide 34 {#slide-34}

**Reduce technical debt of your software * Software design quality assessment tool. e e * Analyzes C# ** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L06-034.webp" loading="lazy" alt="Lecture 6, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reduce technical debt

of your software

* Software design quality assessment tool.
e e * Analyzes C# codebase
Designite * Detection of 7 architecture, 19 design, and 11
implementation smells.
* Computes &gt; 30 source code metrics

* https://www.designite-tools.com</pre>

## Slide 35 {#slide-35}

**mod.use_y = False _mod.use_z = True Weelection at the end -ad ob.select= 1 _ob.select=1 ext. scene. ** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L06-035.webp" loading="lazy" alt="Lecture 6, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">mod.use_y = False

_mod.use_z = True

Weelection at the end -ad
ob.select= 1
_ob.select=1
ext. scene. objects. activt
&#x27;Selected” + str(modifier gy
@eirror_ob.select = 0
= bpy.context.selected_obji
@ata.objects&#91;one.name&#93;.se!

@rint(“please select exacthy @

Installation

https://www.designite-tools.com

C# and Java (DesigniteJava) versions
* Apply for Academic license

Visual Studio:

* Install extension from Marketplace

Designite

Designite | +, 135 installs | (0) | Trial

Designite is a software design quality assessment tool. It analyzes C# codebase and help you
analyze the software quality. It detects a comprehensive set of architecture, design, and
implementation smells and provides mechanisms such as detailed metrics analysis, Dependency
St.</pre>

## Slide 36 {#slide-36}

**Video lessons • Code Smells and Feels (54 min) • https://www.youtube.com/watch? v=IzRn-QnOhug** · Extraction: native

<details><summary>View source slide 36</summary><img src="../../assets/slides/L06-036.webp" loading="lazy" alt="Lecture 6, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Video lessons
• Code Smells and Feels (54 min)
• https://www.youtube.com/watch?
v=IzRn-QnOhug</pre>

## Slide 37 {#slide-37}

**Questions?** · Extraction: ocr · **Review: sparse text**

<details><summary>View source slide 37</summary><img src="../../assets/slides/L06-037.webp" loading="lazy" alt="Lecture 6, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Questions?</pre>

