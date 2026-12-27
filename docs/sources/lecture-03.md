# Lecture 3 · Source reference

**Source:** Lecture 3. Software evolution (2026).pdf. **Pages:** 44.

[Read the textbook chapter](../lectures/lecture-03.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Software evolution and Lehman’s laws Prof. Robertas Damaševičius robertas.damasevicius@polsl.pl** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L03-001.webp" loading="lazy" alt="Lecture 3, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software 
evolution and 
Lehman’s laws
Prof. Robertas Damaševičius
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**What is depicted in the videos? https://www.youtube.com/watch?v=OOayJ6p5GQI https://vimeo.com/113082** · Extraction: native

<details><summary>View source slide 2</summary><img src="../../assets/slides/L03-002.webp" loading="lazy" alt="Lecture 3, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">What is depicted in 
the videos?
https://www.youtube.com/watch?v=OOayJ6p5GQI
https://vimeo.com/1130828
https://www.youtube.com/watch?v=zRjTyRly5WA
https://www.youtube.com/watch?v=ZftpLVmQ-rk
https://www.youtube.com/watch?v=MkJxlKD2bjk
https://www.youtube.com/watch?v=t5LiGMAR9Ag
https://www.youtube.com/watch?v=OOayJ6p5GQI
https://vimeo.com/1130828
https://www.youtube.com/watch?v=zRjTyRly5WA
https://www.youtube.com/watch?v=ZftpLVmQ-rk
https://www.youtube.com/watch?v=MkJxlKD2bjk
https://www.youtube.com/watch?v=t5LiGMAR9Ag</pre>

## Slide 3 {#slide-3}

**Distinguishing Change from Evolution Change Defined as any specific, discrete modification aimed at ** · Extraction: ocr

<details><summary>View source slide 3</summary><img src="../../assets/slides/L03-003.webp" loading="lazy" alt="Lecture 3, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Distinguishing Change

from Evolution

Change

Defined as any specific,
discrete modification aimed at
three immediate goals:

1. Correcting errors.

2. Improving performance.

3. Adapting to external
requirements.

Evolution

Defined as the gradual,
macro-level process of
continuous software changes
leading to a desired state.

An evolving system changes
over its entire life cycle
specifically to survive and
remain useful.</pre>

## Slide 4 {#slide-4}

**The Inevitability of Change “Software embedded in the real world become part of it, changing it &amp; ev** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L03-004.webp" loading="lazy" alt="Lecture 3, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Inevitability of Change

“Software embedded in the real
world become part of it, changing
it &amp; evolving in concert.”

— Meir M. Lehman

1. Emerging 2. Hardwaret
requirements advanement

ast

é aw

1. Emerging 2. Hardware 3. Mandatory 4. Speed and 5. User interface 6. Shifting
requirements advancements error reliability improvements business
corrections demands environments

®

mm
Eos
010
Fil</pre>

## Slide 5 {#slide-5}

**The Pacing of Evolutionary Processes The Process: A slow, gradual progres- Break Points: Transition ** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L03-005.webp" loading="lazy" alt="Lecture 3, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Pacing of Evolutionary Processes

The Process: A slow, gradual progres- Break Points: Transition moments between
sion punctuated by distinct stages. stages reflect significant systemic changes.
&lt;a

Size

Vi V2 V3 V4 V5 V6 V7 V8 V9 VIO Vi1 Vi2 V13 V14 V15 V16 VI7 V18 V19 V20

Equilibrium: The flat periods ———! iby Dual Forces: Driven by processes that increase

between break points represent variability (system variants) and processes that
relative stability. reduce variability (strict standards).</pre>

## Slide 6 {#slide-6}

**Software Archaeology f= bab The Study of the Past Softwa relech : Analyzing legacy software systems ** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L03-006.webp" loading="lazy" alt="Lecture 3, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software Archaeology

f= bab The Study of the Past
Softwa relech : Analyzing legacy software systems to

extract knowledge engineering data.
Codebases serve as historical records
of structural decision-making.

Open-Source Excavation

Using modern open-source
repositories as primary data sources to
map long-term evolutionary processes
and development trends across
decentralized communities.</pre>

## Slide 7 {#slide-7}

**Engineering for Anticipation and Change Tightly coupled systems break when environments change. Surv** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L03-007.webp" loading="lazy" alt="Lecture 3, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Engineering for Anticipation and Change

Tightly coupled systems break when environments change. Survival requires continuous analysis,
monitoring, and Agile frameworks focused on small, incremental improvements.

A &lt;I WOT

Encapsulation Abstraction

Hidden internal details; Separating implementation
well-defined el from functionality.

Modularity

Independent module
collections.

Open-Closed
Principle
Open for extension,
closed for modification.

Separation of
Concerns
Single responsibilities

per module.

Loose Coupling

Insulating modules from
collateral changes.</pre>

## Slide 8 {#slide-8}

**Evolution of open source • Open source systems are developed according to a more free software devel** · Extraction: native

<details><summary>View source slide 8</summary><img src="../../assets/slides/L03-008.webp" loading="lazy" alt="Lecture 3, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Evolution of open source
• Open source systems are developed according 
to a more free software development model
• Started by one developer who solves a problem 
and makes solution public to others for free
• Solution attracts others who contribute to the 
expansion and improvement of original system
• System evolution – starts as a response to 
changing user requirements
• Spontaneous collaboration is supported by 
decentralized developer communities and 
online open source code platforms 
8</pre>

## Slide 9 {#slide-9}

**Two Styles of Evolution: The Cathedral Model The Bazaar Model (Open Source) ¢ Exclusive to a limited** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L03-009.webp" loading="lazy" alt="Lecture 3, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Two Styles of Evolution:

The Cathedral Model The Bazaar Model (Open Source)
¢ Exclusive to a limited group of developers. © Created jointly by a decentralized, open community.
© Slow, carefully planned evolution. Spontaneous collaboration driven by changing user
© Strict, rigid management models. requirements.

® Characterized by lots of continuous, minor, unplanned
fixes and improvements.</pre>

## Slide 10 {#slide-10}

**The Dynamics of Software Evolution Origin Proposed by M. Lehman in the 1980s-1990s. The Framework Co** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L03-010.webp" loading="lazy" alt="Lecture 3, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Dynamics of
Software Evolution

Origin
Proposed by M. Lehman in the 1980s-1990s.

The Framework

Comprises 8 empirical laws specifying observed,
recurring trends in software lifecycles.

The Scope

While applicable universally, these dynamics are
most pronounced and suitable for large systems
developed by large organizations.</pre>

## Slide 11 {#slide-11}

**Lehman’s S-P-E Program Typology (1980) S-Type (Specifiable) Formal problem formulation and clear spe** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L03-011.webp" loading="lazy" alt="Lecture 3, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s S-P-E Program

Typology (1980)

S-Type
(Specifiable)

Formal problem
formulation and clear
specifications.

P-Type
(Problem-Solving)
Implicit coordination

with the real world and
user evaluation.

E-Type
(Environment/
Evolutionary)
Deeply integrated into
real-world operating
environments.</pre>

## Slide 12 {#slide-12}

**Specifiable vs. Problem-Solving Systems S-Type Programs ¢ Definition: The program is correct solely ** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L03-012.webp" loading="lazy" alt="Lecture 3, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Specifiable vs. Problem-Solving Systems

S-Type Programs

¢ Definition: The program is correct solely because its result formally
meets a rigid specification.

¢ Lifecycle: Everything is clear; these systems change very rarely.

¢ Example: Libraries of mathematical functions.

P-Type Programs

¢ Definition: Solves practical real-world problems. Correctness is not a
mathematical proof, but a decision made by the user based on
compliance with requirements.

¢ Lifecycle: Changes occur specifically when a better solution or
algorithm emerges.</pre>

## Slide 13 {#slide-13}

**Specifiable vs. Problem-Solving Systems S-Type Programs ¢ Definition: The program is correct solely ** · Extraction: ocr

<details><summary>View source slide 13</summary><img src="../../assets/slides/L03-013.webp" loading="lazy" alt="Lecture 3, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Specifiable vs. Problem-Solving Systems

S-Type Programs

¢ Definition: The program is correct solely because its result formally
meets a rigid specification.

¢ Lifecycle: Everything is clear; these systems change very rarely.

¢ Example: Libraries of mathematical functions.

P-Type Programs

¢ Definition: Solves practical real-world problems. Correctness is not a
mathematical proof, but a decision made by the user based on
compliance with requirements.

¢ Lifecycle: Changes occur specifically when a better solution or
algorithm emerges.</pre>

## Slide 14 {#slide-14}

**The E-Type Paradigm = Definition: Solves fluid real-world problems (e.g., banking systems). = The Cr** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L03-014.webp" loading="lazy" alt="Lecture 3, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The E-Type Paradigm

= Definition: Solves fluid real-world problems
(e.g., banking systems).

= The Crux: The system is literally a part of
its operating environment. The
environment determines the program’s

performance.
= The Rule of Evolution: As the external = Unpredictability: Because the result
environment changes, the program always depends on real-world application,

must change. performance can be inherently unpredictable.</pre>

## Slide 15 {#slide-15}

**Lehman’s Laws of Evolution (I - IV) 1. Continuing Change A program used in a real-world environment ** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L03-015.webp" loading="lazy" alt="Lecture 3, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of
Evolution (I - IV)

1. Continuing Change

A program used in a real-world environment
must necessarily change or become
progressively less useful.

Ill. Large Program Evolution
Evolution is a self-regulating process. System
attributes (size, time between releases, bug
counts) remain approximately invariant across
versions.

ll. Increasing Complexity

As an evolving program changes, its structure
degrades and becomes more complex. Extra
resources must be devoted to preserving and
simplifying it.

IV. Organizational Stability

Over a program’s lifetime, its rate of
development is approximately constant,
entirely independent of the resources devoted
to it.</pre>

## Slide 16 {#slide-16}

**Lehman’s Laws of Evolution (I - IV) 1. Continuing Change A program used in a real-world environment ** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L03-016.webp" loading="lazy" alt="Lecture 3, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of
Evolution (I - IV)

1. Continuing Change

A program used in a real-world environment
must necessarily change or become
progressively less useful.

Ill. Large Program Evolution
Evolution is a self-regulating process. System
attributes (size, time between releases, bug
counts) remain approximately invariant across
versions.

ll. Increasing Complexity

As an evolving program changes, its structure
degrades and becomes more complex. Extra
resources must be devoted to preserving and
simplifying it.

IV. Organizational Stability

Over a program’s lifetime, its rate of
development is approximately constant,
entirely independent of the resources devoted
to it.</pre>

## Slide 17 {#slide-17}

**Lehman’s Laws of Evolution (I - IV) 1. Continuing Change A program used in a real-world environment ** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L03-017.webp" loading="lazy" alt="Lecture 3, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of
Evolution (I - IV)

1. Continuing Change

A program used in a real-world environment
must necessarily change or become
progressively less useful.

Ill. Large Program Evolution
Evolution is a self-regulating process. System
attributes (size, time between releases, bug
counts) remain approximately invariant across
versions.

ll. Increasing Complexity

As an evolving program changes, its structure
degrades and becomes more complex. Extra
resources must be devoted to preserving and
simplifying it.

IV. Organizational Stability

Over a program’s lifetime, its rate of
development is approximately constant,
entirely independent of the resources devoted
to it.</pre>

## Slide 18 {#slide-18}

**Lehman’s Laws of Evolution (I - IV) 1. Continuing Change A program used in a real-world environment ** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L03-018.webp" loading="lazy" alt="Lecture 3, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of
Evolution (I - IV)

1. Continuing Change

A program used in a real-world environment
must necessarily change or become
progressively less useful.

Ill. Large Program Evolution
Evolution is a self-regulating process. System
attributes (size, time between releases, bug
counts) remain approximately invariant across
versions.

ll. Increasing Complexity

As an evolving program changes, its structure
degrades and becomes more complex. Extra
resources must be devoted to preserving and
simplifying it.

IV. Organizational Stability

Over a program’s lifetime, its rate of
development is approximately constant,
entirely independent of the resources devoted
to it.</pre>

## Slide 19 {#slide-19}

**Lehman’s Laws of Evolution (V - VIII) V. Conservation of Familiarity Over the lifetime of a system, ** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L03-019.webp" loading="lazy" alt="Lecture 3, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of Evolution (V - VIII)

V. Conservation of Familiarity

Over the lifetime of a system, the incremental
change introduced in each new release is
approximately constant.

VII. Declining Quality

Unless rigorously adapted to account for changes
in the operational environment, the quality of
E-type systems will appear to decline.

VI. Continuing Growth

E-type systems inevitably grow over time to
accommodate pressure for new requirements,
meaning maintenance costs inevitably rise.

Vill. Feedback Law

E-type evolution processes are complex multi-
level, multi-loop, and multi-agent feedback
systems.</pre>

## Slide 20 {#slide-20}

**Lehman’s Laws of Evolution (V - VIII) V. Conservation of Familiarity Over the lifetime of a system, ** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L03-020.webp" loading="lazy" alt="Lecture 3, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of Evolution (V - VIII)

V. Conservation of Familiarity

Over the lifetime of a system, the incremental
change introduced in each new release is
approximately constant.

VII. Declining Quality

Unless rigorously adapted to account for changes
in the operational environment, the quality of
E-type systems will appear to decline.

VI. Continuing Growth

E-type systems inevitably grow over time to
accommodate pressure for new requirements,
meaning maintenance costs inevitably rise.

Vill. Feedback Law

E-type evolution processes are complex multi-
level, multi-loop, and multi-agent feedback
systems.</pre>

## Slide 21 {#slide-21}

**Lehman’s Laws of Evolution (V - VIII) V. Conservation of Familiarity Over the lifetime of a system, ** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L03-021.webp" loading="lazy" alt="Lecture 3, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of Evolution (V - VIII)

V. Conservation of Familiarity

Over the lifetime of a system, the incremental
change introduced in each new release is
approximately constant.

VII. Declining Quality

Unless rigorously adapted to account for changes
in the operational environment, the quality of
E-type systems will appear to decline.

VI. Continuing Growth

E-type systems inevitably grow over time to
accommodate pressure for new requirements,
meaning maintenance costs inevitably rise.

Vill. Feedback Law

E-type evolution processes are complex multi-
level, multi-loop, and multi-agent feedback
systems.</pre>

## Slide 22 {#slide-22}

**Lehman’s Laws of Evolution (V - VIII) V. Conservation of Familiarity Over the lifetime of a system, ** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L03-022.webp" loading="lazy" alt="Lecture 3, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lehman’s Laws of Evolution (V - VIII)

V. Conservation of Familiarity

Over the lifetime of a system, the incremental
change introduced in each new release is
approximately constant.

VII. Declining Quality

Unless rigorously adapted to account for changes
in the operational environment, the quality of
E-type systems will appear to decline.

VI. Continuing Growth

E-type systems inevitably grow over time to
accommodate pressure for new requirements,
meaning maintenance costs inevitably rise.

Vill. Feedback Law

E-type evolution processes are complex multi-
level, multi-loop, and multi-agent feedback
systems.</pre>

## Slide 23 {#slide-23}

**The Evolutionary Ecosystem | Continuing Change ll Increasing Complexity Vill Feedback System vi Hl C** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L03-023.webp" loading="lazy" alt="Lecture 3, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Evolutionary
Ecosystem

|
Continuing
Change

ll
Increasing
Complexity

Vill
Feedback
System

vi Hl
Continuing Self
Growth Regulation

Vil IV
Declining Conservation of Conservation of
Quality Organisational Stability Familiarity

Evolution is not a linear path, but a self-regulating, multi-agent feedback loop.</pre>

## Slide 24 {#slide-24}

**Empirical research in Lehman laws • The most commonly studied are open source systems, the source co** · Extraction: native

<details><summary>View source slide 24</summary><img src="../../assets/slides/L03-024.webp" loading="lazy" alt="Lecture 3, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Empirical 
research in 
Lehman laws
• The most commonly studied are open source 
systems, the source code of which is stored in 
open source repositories
• Linux operating system
• The first version was in 1994
• More than 800 versions
• x.0, x.2, x.4 ... - stable
• x.1, x.3, x.5 ... - test versions
• Several thousand programmers
• Implemented in C language
• Example of an E-type program
24
A. Israel, D.G. Feitelson. The Linux kernel as a case study in software 
evolution. Journal of Systems and Software, 83(3), 2010, 485–501.</pre>

## Slide 25 {#slide-25}

**Observing the Organism: Linux as an E-Type Ecosystem e First version: 1994 ¢ Scale: 800+ versions, s** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L03-025.webp" loading="lazy" alt="Lecture 3, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Observing the
Organism:
Linux as an
E-Type

Ecosystem

e First version: 1994

¢ Scale: 800+ versions,
several thousand
programmers,
implemented in C.

e Versioning rhythm:
x.0, x.2, x.4 (Stable)
vs. X.1, x.3, x.5 (Test).

E-Type Program:
Defined by continuous,
massive evolutionary
growth over time.

os All Dirs

Beceer Arch and Drivers Dirs

20000

15000

10000

5000

194 95 96 97 98 99 00 01 02 03 04 05 O06 OF 08</pre>

## Slide 26 {#slide-26}

**Adapt or Die: The Inevitability of Increasing Complexity Incremental Change in Number of Files 700 6** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L03-026.webp" loading="lazy" alt="Lecture 3, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Adapt or Die: The Inevitability of Increasing Complexity

Incremental Change in Number of Files

700

600 / Constant Exchange: A
steady heartbeat of

incremental file changes
500 required for survival.

400
300
200

100

j
J,

McCabe Cyclomatic Complexity
718000

Increasing Complexity:
Every change inherently
makes the system harder i)

660000

to maintain.

489000

360000

299000

190000

19000
94 95 96 97 98 99 00 01 02 03 04 05 06 07 08</pre>

## Slide 27 {#slide-27}

**Adapt or Die: The Inevitability of Increasing Complexity Incremental Change in Number of Files 700 6** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L03-027.webp" loading="lazy" alt="Lecture 3, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Adapt or Die: The Inevitability of Increasing Complexity

Incremental Change in Number of Files

700

600 / Constant Exchange: A
steady heartbeat of

incremental file changes
500 required for survival.

400
300
200

100

j
J,

McCabe Cyclomatic Complexity
718000

Increasing Complexity:
Every change inherently
makes the system harder i)

660000

to maintain.

489000

360000

299000

190000

19000
94 95 96 97 98 99 00 01 02 03 04 05 06 07 08</pre>

## Slide 28 {#slide-28}

**The System’s Pulse: Self-Regulation Despite Massive Scale Effort Stability: Configuration and system** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L03-028.webp" loading="lazy" alt="Lecture 3, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The System’s Pulse: Self-Regulation Despite Massive Scale

Effort Stability: Configuration and system

Self-Regulation: Ecosystems maintain a ‘
calls adapt systematically without breaking

rhythmic stability over time.

1200), ,__ Files Added 0 ‘Number of System Calis
10007 vit Evid v2 iv23
8004! ; H t
8 eoofi ; i i | ed i
&amp; i004! | cevges ue
&quot;08 95 96 97 98 99 ©6000 Oo 02 03 250 Je a2
0). , _ Files Deleted a &lt;0
; jit iis ied ® : al - Effort Stability:
oe tt Self-Regulation: Cree Configuration
|: us i Ecosystems ‘ie and system
498 86 «87 % 99 «400 01 02 +~«03 maintain a 84 95 9 97 96 99 GO OF Oz OS OH 05 0 OF 0 Calis adapt
3000), Files Grew rhythmic stability 7000 Number of Configuration Options -» systematically
cre : i Jeet
e2mofit its 24 2 over time. = =~ without
= fo00 |: as =» _ breaking the
500 H i 5000: ge&quot; —® underlying
97 98 699 00 4500: Pa architecture.
Files Shrunk = eK
i : ooo

the underlying architecture.</pre>

## Slide 29 {#slide-29}

**The System’s Pulse: Self-Regulation Despite Massive Scale Effort Stability: Configuration and system** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L03-029.webp" loading="lazy" alt="Lecture 3, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The System’s Pulse: Self-Regulation Despite Massive Scale

Effort Stability: Configuration and system

Self-Regulation: Ecosystems maintain a ‘
calls adapt systematically without breaking

rhythmic stability over time.

1200), ,__ Files Added 0 ‘Number of System Calis
10007 vit Evid v2 iv23
8004! ; H t
8 eoofi ; i i | ed i
&amp; i004! | cevges ue
&quot;08 95 96 97 98 99 ©6000 Oo 02 03 250 Je a2
0). , _ Files Deleted a &lt;0
; jit iis ied ® : al - Effort Stability:
oe tt Self-Regulation: Cree Configuration
|: us i Ecosystems ‘ie and system
498 86 «87 % 99 «400 01 02 +~«03 maintain a 84 95 9 97 96 99 GO OF Oz OS OH 05 0 OF 0 Calis adapt
3000), Files Grew rhythmic stability 7000 Number of Configuration Options -» systematically
cre : i Jeet
e2mofit its 24 2 over time. = =~ without
= fo00 |: as =» _ breaking the
500 H i 5000: ge&quot; —® underlying
97 98 699 00 4500: Pa architecture.
Files Shrunk = eK
i : ooo

the underlying architecture.</pre>

## Slide 30 {#slide-30}

**The Cost of Scale: Continuous Growth Drives Declining Quality 5e+006 LOC - All Directories Oman&#x27;s Ma** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L03-030.webp" loading="lazy" alt="Lecture 3, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Cost of Scale: Continuous Growth
Drives Declining Quality

5e+006 LOC - All Directories Oman&#x27;s Maintainability Index - All Directories
.56+006 4 1154 aos
‘ + aon
41008) Continuous : om
35006) Exponential Growth -*
seo | (LOC) ce
2.5e+006 4 rt fo.
110 A
sees ; Declining Quality
1 7 : : . 1
ia A ; 10 (Flattening Maintainability Index)
fap 105 do ep se pp tp a a a
94 95 96 97 98 99 00 Of 02 03 04 05 06 O7 08 94 #95 96 97 98 99 00 01 02 03 04 05 06 O7 08

&gt; witha</pre>

## Slide 31 {#slide-31}

**The Cost of Scale: Continuous Growth Drives Declining Quality 5e+006 LOC - All Directories Oman&#x27;s Ma** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L03-031.webp" loading="lazy" alt="Lecture 3, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Cost of Scale: Continuous Growth
Drives Declining Quality

5e+006 LOC - All Directories Oman&#x27;s Maintainability Index - All Directories
.56+006 4 1154 aos
‘ + aon
41008) Continuous : om
35006) Exponential Growth -*
seo | (LOC) ce
2.5e+006 4 rt fo.
110 A
sees ; Declining Quality
1 7 : : . 1
ia A ; 10 (Flattening Maintainability Index)
fap 105 do ep se pp tp a a a
94 95 96 97 98 99 00 Of 02 03 04 05 06 O7 08 94 #95 96 97 98 99 00 01 02 03 04 05 06 O7 08

&gt; witha</pre>

## Slide 32 {#slide-32}

**Environmental Friction: Network Density Slows Potential Growth if Nodes = functions/classes Links = ** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L03-032.webp" loading="lazy" alt="Lecture 3, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Environmental Friction: Network Density Slows Potential Growth if

Nodes = functions/classes
Links = calls, inheritance

As a system grows and becomes more interconnected, its
potential for future growth inherently slows down.

&quot; BM ff
Turski Model: yj41 = ys + E/y?
YY.</pre>

## Slide 33 {#slide-33}

**The Unpredictable Environment: Wegner’s Lemma and The Red Queen Effect Oy Wegner’s Lemma The Red Que** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L03-033.webp" loading="lazy" alt="Lecture 3, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Unpredictable Environment:
Wegner’s Lemma and The Red Queen Effect

Oy

Wegner’s Lemma

The Red Queen Effect

Complete specification of an
interactive (E-type) system is
impossible. We can only specify
interfaces; correct behavior for
all possible modes of use
remains unspecifiable.

Survival requires maximum
adaptability. The organism must
run just to stay in place against
the pace of rival technologies.

——~ Business ecosystems that survive are not the strongest or

largest, but the most adaptive to their environment.</pre>

## Slide 34 {#slide-34}

**The Unpredictable Environment: Wegner’s Lemma and The Red Queen Effect Oy Wegner’s Lemma The Red Que** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L03-034.webp" loading="lazy" alt="Lecture 3, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Unpredictable Environment:
Wegner’s Lemma and The Red Queen Effect

Oy

Wegner’s Lemma

The Red Queen Effect

Complete specification of an
interactive (E-type) system is
impossible. We can only specify
interfaces; correct behavior for
all possible modes of use
remains unspecifiable.

Survival requires maximum
adaptability. The organism must
run just to stay in place against
the pace of rival technologies.

——~ Business ecosystems that survive are not the strongest or

largest, but the most adaptive to their environment.</pre>

## Slide 35 {#slide-35}

**Structural Constraints: Organizational Intent vs. Unintended Consequences Conway&#x27;s Law Hutber’s Law ** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L03-035.webp" loading="lazy" alt="Lecture 3, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Structural Constraints:
Organizational Intent vs. Unintended Consequences

Conway&#x27;s Law Hutber’s Law

g a = we 3 ing Subsystem 1
ke
¢ Getctoreh

g iol rol iol o, —e pubsyeteni2
a
&lt; Ggte¥on
g é f3 f4 benaaig&gt; Subsystem 3
=

The structure of the organization will inevitably be Any well-intentioned improvement leads to a decrease

embedded directly in the code. in quality (new bugs, reduced performance, or
increased maintenance difficulty). A direct catalyst
for Lehman&#x27;s 2nd Law.</pre>

## Slide 36 {#slide-36}

**Structural Constraints: Organizational Intent vs. Unintended Consequences Conway&#x27;s Law Hutber’s Law ** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L03-036.webp" loading="lazy" alt="Lecture 3, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Structural Constraints:
Organizational Intent vs. Unintended Consequences

Conway&#x27;s Law Hutber’s Law

g a = we 3 ing Subsystem 1
ke
¢ Getctoreh

g iol rol iol o, —e pubsyeteni2
a
&lt; Ggte¥on
g é f3 f4 benaaig&gt; Subsystem 3
=

The structure of the organization will inevitably be Any well-intentioned improvement leads to a decrease

embedded directly in the code. in quality (new bugs, reduced performance, or
increased maintenance difficulty). A direct catalyst
for Lehman&#x27;s 2nd Law.</pre>

## Slide 37 {#slide-37}

**(7 i Extreme Volatility: Actual effort or scope can swing from 4x to 1/4 of the initial estimate wit** · Extraction: ocr

<details><summary>View source slide 37</summary><img src="../../assets/slides/L03-037.webp" loading="lazy" alt="Lecture 3, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">(7 i
Extreme Volatility:
Actual effort or
scope can swing

from 4x to 1/4
of the initial
estimate without

active management.

Estimate Variability

Taming the Chaos: The software business is volatile.
Forcing Predictability Over Time actively and continuously reduce

External pressure forces projects to

uncertainty levels over time.

4x
Cone of Uncertainty
2x

1.5x
1.25x
1.0x
0.8x
0.67x

0.5x

0.25x
Initial Approved Requirements User Interface Detailed Design Softwa
Concept Product Complete Design Complete Complete Complet
Definition

Time a</pre>

## Slide 38 {#slide-38}

**Instruments of Observation: The Need for Evolutionary Telemetry Anatomy of a Living Ecosystem: Monit** · Extraction: ocr

<details><summary>View source slide 38</summary><img src="../../assets/slides/L03-038.webp" loading="lazy" alt="Lecture 3, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Instruments of Observation: The Need for Evolutionary Telemetry

Anatomy of a Living Ecosystem: Monitoring Software Health and Growth Target Audience

! Software and evolution ince!
* evolution | enhancement model visualization)

Release Managers

(evaluate readiness)
Update

Architects
Entity metrics: Calculated for a specific software entity. (guide code
reconstruction)

Version metrics: Evaluating the quality/maintainability of a specific system version.

Developers

(understand
Evolution metrics: Values calculated across the time axis. development history)</pre>

## Slide 39 {#slide-39}

**The matrix of evolution one snapshot a \ metric history METRICS m1l mi2 . ./. min m2zl m22 . .. m2n ** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L03-039.webp" loading="lazy" alt="Lecture 3, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The matrix of

evolution

one snapshot a
\ metric history
METRICS m1l mi2 . ./. min
m2zl m22 . .. m2n Evolution
m31 e1 metric
mklmk2 . . .mkn fF = Ld a _.
ee | ee =
Ma metric
TIME Entities Version

metric

39</pre>

## Slide 40 {#slide-40}

**! eee eae eeeere eee &#x27; a Lhe eS SS ee 1 Matrix of , ToImininme:! ‘| ° + (ECT CLI software . ial in S** · Extraction: ocr

<details><summary>View source slide 40</summary><img src="../../assets/slides/L03-040.webp" loading="lazy" alt="Lecture 3, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">! eee eae eeeere eee &#x27;
a Lhe
eS SS ee 1

Matrix of , ToImininme:! ‘| °

+ (ECT CLI
software . ial in SY °
evolution Dee ces | -

!</pre>

## Slide 41 {#slide-41}

**Isolating Cellular Churn: Spatial Mapping via Tree Maps HeBaoeE eaee | Color encodes change status (** · Extraction: ocr

<details><summary>View source slide 41</summary><img src="../../assets/slides/L03-041.webp" loading="lazy" alt="Lecture 3, slide 41; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Isolating Cellular Churn: Spatial Mapping via Tree Maps

HeBaoeE eaee |

Color encodes change
status (Gray = no change,
Green = added, Red = age (Green = old changes,
deleted, Yellow = changed). Blue = new changes).</pre>

## Slide 42 {#slide-42}

**iT BG e Multidimensional Health Tracking with Radar Diagrams 4 Software metric values. n ; : aA |\ V** · Extraction: ocr

<details><summary>View source slide 42</summary><img src="../../assets/slides/L03-042.webp" loading="lazy" alt="Lecture 3, slide 42; machine-readable transcription follows below."></details>

<pre class="slide-transcript">iT BG

e

Multidimensional Health Tracking with Radar Diagrams

4

Software metric values.

n ; :
aA |\ Ve Color-coded versions of
| the program.

Edge thickness denotes
logical linkages between
system components.</pre>

## Slide 43 {#slide-43}

**The Open-Source Exception: Survival Through Adaptability and Telemetry Lehman&#x27;s original laws were d** · Extraction: ocr

<details><summary>View source slide 43</summary><img src="../../assets/slides/L03-043.webp" loading="lazy" alt="Lecture 3, slide 43; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Open-Source Exception: Survival Through Adaptability and Telemetry

Lehman&#x27;s original laws were designed for large, closed, well-managed
software projects. Open-source systems like Linux break these rules.

Exponential
Scale

Open-source
systems can grow
significantly faster
than closed
systems despite
almost
non-existent
traditional
management.

The Red Queen
Reality

Surviving this
unmanaged growth
requires constant,
rapid adaptation to
the environment.

iT S

6

The Necessity of
Telemetry

Without formal
management, robust
software evolution
visualization tools are
the only way to
understand and guide
the evolutionary
process.

‘A\ NotebookLM</pre>

## Slide 44 {#slide-44}

**Evolutionary animation (with Gource) • Git version control system: http://www.youtube.com/watch?v=GT** · Extraction: native

<details><summary>View source slide 44</summary><img src="../../assets/slides/L03-044.webp" loading="lazy" alt="Lecture 3, slide 44; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Evolutionary 
animation 
(with Gource)
• Git version control system:
http://www.youtube.com/watch?v=GTMC3g2Xy8c
• Python programming language:
http://www.youtube.com/watch?v=cNBtDstOTmA
• Symphony2: PHP framework
http://www.youtube.com/watch?v=164Z1gyqk6M
• GNU compiler
https://www.youtube.com/watch?v=ZEAlhVOZ8qQ 
• LINUX operating system
https://www.youtube.com/watch?v=pOSqctHH9vY 
44</pre>

