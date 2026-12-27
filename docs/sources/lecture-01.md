# Lecture 1 · Source reference

**Source:** Lecture 1. [Introduction into software maintenance] (2026).pdf. **Pages:** 40.

[Read the textbook chapter](../lectures/lecture-01.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Technical Debt &amp; Need for Software Maintenance Robertas Damaševičius robertas.damasevicius@polsl.pl** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L01-001.webp" loading="lazy" alt="Lecture 1, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Technical Debt &amp; Need for 
Software Maintenance 
Robertas Damaševičius
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**The Forces That Demand Change Software must change because the world around it changes. 4 The Code D** · Extraction: ocr

<details><summary>View source slide 2</summary><img src="../../assets/slides/L01-002.webp" loading="lazy" alt="Lecture 1, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Forces That Demand Change

Software must change because the world around it changes.

4

The Code

Defects, errors, and bugs
lurking in the system that
impact reliability.

The Environment

Hardware failures, network
issues, OS updates, and
platform shifts.

The Market

Evolving business needs and
user feedback requiring
functional adaptation.</pre>

## Slide 3 {#slide-3}

**Definition of software maintenance • Process of modifying software after it has been delivered to co** · Extraction: native

<details><summary>View source slide 3</summary><img src="../../assets/slides/L01-003.webp" loading="lazy" alt="Lecture 1, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Definition of software 
maintenance
• Process of modifying software after it has been delivered to 
correct faults, improve performance, or adapt it to a 
changing environment.
• Important part of the software development life cycle and 
involves ongoing work to ensure that software remains 
effective and efficient over time.
• Software maintenance can include activities such as bug 
fixing, patching, updating, and upgrading.
• The goal is to ensure that software continues to meet the 
needs of its users and to address any issues that arise over 
time of its use.</pre>

## Slide 4 {#slide-4}

**Problems that Demand Software Maintenance • Address problems that impact software performance, relia** · Extraction: native

<details><summary>View source slide 4</summary><img src="../../assets/slides/L01-004.webp" loading="lazy" alt="Lecture 1, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Problems that Demand Software 
Maintenance
• Address problems that impact software performance, 
reliability, or functionality
• Causes: defects, errors, and bugs in the code, as well 
as changes in system requirements or technologies.
• Environment factors, such as hardware failures or 
network issue
• User feedback and evolving business needs to adapt 
to changing user requirements and market conditions.</pre>

## Slide 5 {#slide-5}

**No, thanks! We&#x27;re really busy right now! Round wheels are more efficient... We&#x27;ve got to move really** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L01-005.webp" loading="lazy" alt="Lecture 1, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">No, thanks!
We&#x27;re really busy
right now!

Round wheels
are more
efficient...

We&#x27;ve got
to move really

Problems of
modern

software
development</pre>

## Slide 6 {#slide-6}

**Reasons for poor software quality • Software systems are developed with • significant pressure to me** · Extraction: native

<details><summary>View source slide 6</summary><img src="../../assets/slides/L01-006.webp" loading="lazy" alt="Lecture 1, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reasons 
for poor 
software 
quality
• Software systems are developed with 
• significant pressure to meet deadlines, 
• an emphasis on performance, reliability 
and usability but not maintainability
• Although the code formally meets the 
functional specifications and user 
requirements, it may be poorly designed in 
terms of maintenance and poorly documented 
• Developers may ignore future maintainability 
in order to meet code delivery deadlines
• The systems may not well adapted for future 
maintenance and changes
• The result is: Technical Debt</pre>

## Slide 7 {#slide-7}

**Te h 3 l ¢ Proposed by W. Cunningham, the ecnnica co-author of the Manifesto for De bt on Software D** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L01-007.webp" loading="lazy" alt="Lecture 1, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Te h 3 l ¢ Proposed by W. Cunningham, the
ecnnica co-author of the Manifesto for
De bt on Software Development

t’s a“

shortcuts” —

¢ All necessary works you don’t
do now,

Technical Debt ¢ Intentionally or

unintentionally,
¢ Will add time and cost
¢ to future development
* because of being deferred.</pre>

## Slide 8 {#slide-8}

**Definition Technical debt: • Cost of additional work in software engineering (including in software ** · Extraction: native

<details><summary>View source slide 8</summary><img src="../../assets/slides/L01-008.webp" loading="lazy" alt="Lecture 1, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Definition
Technical debt:
• Cost of additional work in software engineering 
(including in software maintenance) caused by 
• poor software development practices 
and
•  ignoring the need for software evolution and 
software maintainability 
such as 
• choosing an easy but limited solution now instead 
of using a better approach that would take longer.
Result: 
• Waste of time
• increased need for software maintenance in future</pre>

## Slide 9 {#slide-9}

**THE GAP BETWEEN &quot;NOW&quot; AND &quot;RIGHT&quot; DEFINITION: Technical debt is the implied cost of additional futur** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L01-009.webp" loading="lazy" alt="Lecture 1, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE GAP BETWEEN &quot;NOW&quot; AND &quot;RIGHT&quot;

DEFINITION:

Technical debt is the implied
cost of additional future work
caused by choosing an easy
(limited) solution now
instead of using a better
approach that would take
longer.

THE CAUSE:

Poor development practices
+ Ignoring software
evolution.

THE RESULT:

A massive waste of time
in the long run.

Quality / Capability

Time

Desired Product
(The Right Way)

Technical Debt

Actual Product
(The Quick Way)</pre>

## Slide 10 {#slide-10}

**IF YOU DON&#x27;T PAY THE PRINCIPAL, YOU DROWN IN INTEREST Interest Payments Clean Feature Code Work etio** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L01-010.webp" loading="lazy" alt="Lecture 1, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">IF YOU DON&#x27;T PAY THE PRINCIPAL,
YOU DROWN IN INTEREST

Interest

Payments
Clean Feature
Code Work

etiomr Tor
Debt-Ridden Code

Effort for t
Change: Low

THE METAPHOR:

PRINCIPAL: The skipped work
(design, testing, docs) you
“borrowed” to ship early.

INTEREST: The extra effort required
for *every* future change because
the code is fragile.

WARNING: Every minute spent
navigating bad code is an interest
payment. Eventually, the interest
exceeds your capacity to ship
anything new.</pre>

## Slide 11 {#slide-11}

**The Cost of Technical Debt Technical debt incurred during development (rushed deadlines, poor y+ -T ** · Extraction: ocr

<details><summary>View source slide 11</summary><img src="../../assets/slides/L01-011.webp" loading="lazy" alt="Lecture 1, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Cost of Technical Debt

Technical debt
incurred during
development (rushed
deadlines, poor
y+ -T Design documentation) pays

: suas las out negative dividends
: later, making
iheoes maintenance the most

+-:Debt —- expensive phase.

Cost

Development Production Maintenance</pre>

## Slide 12 {#slide-12}

**THE ORIGINS OF DEBT: INTENTIONAL VS. ACCIDENTAL COST DEADLINE XY —— PRESSURE QUALITY &lt;—————_&gt; TIME P** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L01-012.webp" loading="lazy" alt="Lecture 1, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE ORIGINS OF DEBT: INTENTIONAL VS. ACCIDENTAL

COST

DEADLINE
XY —— PRESSURE

QUALITY &lt;—————_&gt; TIME

PLANNED DEBT UNINTENTIONAL DEBT UNAVOIDABLE DEBT
A calculated business decision. Caused by lack of experience, Caused by external shifts in
Releasing ‘good enough’ code poor design patterns, or technology or business

to capture market share. sloppy coding practices. requirements mid-project.</pre>

## Slide 13 {#slide-13}

**Factors of technical debt • ‘Golden Triangle’ of project management: • Time required to complete the** · Extraction: native

<details><summary>View source slide 13</summary><img src="../../assets/slides/L01-013.webp" loading="lazy" alt="Lecture 1, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Factors of technical debt
• ‘Golden Triangle’ of 
project management:
• Time required to 
complete the project 
• Cost (budget or 
resources) allocated to 
project
• Scope: features and 
requirements of project 
• You can have only 2/3 
good (desired) things</pre>

## Slide 14 {#slide-14}

**A model of technical debt 1.Deadline pressure. pressure . 2.Technical debt. N . ¢ ¢** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L01-014.webp" loading="lazy" alt="Lecture 1, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">A model of technical debt

1.Deadline pressure.
pressure .
2.Technical debt.

N

. ¢

¢</pre>

## Slide 15 {#slide-15}

**Vicious cycle of technical debt Pressure to increase productivity High technical Low morale and Lowe** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L01-015.webp" loading="lazy" alt="Lecture 1, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Vicious cycle of technical debt

Pressure to
increase productivity

High technical Low morale and Lower
debt motivation productivity

Low code quality</pre>

## Slide 16 {#slide-16}

**Levels of Technical Debt • Design (architecture) debt • Caused by bad architecture. • Reasons: • cod** · Extraction: native

<details><summary>View source slide 16</summary><img src="../../assets/slides/L01-016.webp" loading="lazy" alt="Lecture 1, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Levels of 
Technical 
Debt
• Design (architecture) debt
• Caused by bad architecture.
• Reasons: 
• code duplication, 
• lack of design templates, 
• non-compliance with standards.
• Testing debt
• Occurs due to lack of system testing or
• insufficient test quality.
• Documentation debt
• Not done
• Outdated
• Error debt
• Low-priority un-fixed errors</pre>

## Slide 17 {#slide-17}

**Architectural technical debt • Most commonly encountered • Huge impact and leverage • Examples: • In** · Extraction: native

<details><summary>View source slide 17</summary><img src="../../assets/slides/L01-017.webp" loading="lazy" alt="Lecture 1, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Architectural technical debt
• Most commonly encountered 
• Huge impact and leverage
• Examples:
• Inappropriate design pattern 
used
• Unnecessary dependencies
• Concerns not separated
• Poor scalability</pre>

## Slide 18 {#slide-18}

**Warning Signs of . a Technical Debt T _ IF YOU HiT N * Code smells YOU WILL HIT THAT BRIDGE My, High** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L01-018.webp" loading="lazy" alt="Lecture 1, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Warning Signs of . a
Technical Debt T _ IF YOU HiT N

* Code smells

YOU WILL HIT THAT BRIDGE My,

High complexity is =F oie —
Product bugs
Bad style of coding

No testing

Difficult to reuse

Difficult to modify

Hard to understand</pre>

## Slide 19 {#slide-19}

**Maintenance is Not Just Repair; It ls Sustenance Software maintenance is the process of modifying so** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L01-019.webp" loading="lazy" alt="Lecture 1, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Maintenance is Not Just
Repair; It ls Sustenance

Software maintenance is the process of
modifying software after delivery. It is often
mistaken for simple bug fixing, but its true
scope is much broader.

@ - Correcting faults
@ - Improving performance
@® - Adapting to environmental change

Goal: Ensuring software remains effective
and meets user needs over time.</pre>

## Slide 20 {#slide-20}

**Virtuous Improve cycle of debt quality repayment Payback some technical debt Automate some stuff Red** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L01-020.webp" loading="lazy" alt="Lecture 1, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Virtuous Improve
cycle of debt

quality

repayment

Payback
some
technical
debt

Automate
some stuff

Reduce
Incidents

Free up
people’s
time</pre>

## Slide 21 {#slide-21}

**We start with video g — ~~ - . age: Due a &#91;eredle ot ile ence Fes Hecke eee Ter Ce Adagio @a-Nieyari** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L01-021.webp" loading="lazy" alt="Lecture 1, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">We start
with
video g —

~~

-

.
age: Due

a

&#91;eredle ot ile ence
Fes Hecke eee Ter Ce
Adagio @a-Nieyarir

Maintenance - Georgia Tech
* https://www.youtube.com/watch?v=0Y8YLMJ3ERw</pre>

## Slide 22 {#slide-22}

**According to IEEE 14764 standard Software Maintenance types: Correction | Enhancement Proactive Prev** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L01-022.webp" loading="lazy" alt="Lecture 1, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">According to IEEE 14764 standard

Software Maintenance types:

Correction | Enhancement
Proactive Preventive Perfective

Reactive Corrective Adaptive</pre>

## Slide 23 {#slide-23}

**Modifying the system to cope with changes in the : software Adaptive environment Diagnosing and fixi** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L01-023.webp" loading="lazy" alt="Lecture 1, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Modifying the
system to cope with
changes in the
: software
Adaptive environment

Diagnosing and
fixing errors

Implementing

Increasing software \ Preventive ff Perfective é cucticval
maintainability or — \
enhancements

reliability to prevent
problems in the future to the software

Corrective maintenance</pre>

## Slide 24 {#slide-24}

**Diagnosing and fixing errors Increasing software | maintainability or \ reliability to prevent probl** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L01-024.webp" loading="lazy" alt="Lecture 1, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Diagnosing and
fixing errors

Increasing software |
maintainability or \
reliability to prevent
problems in the future

Modifying the
system to cope with
changes in the
software
environment

Implementing
functional
enhancements
to the software

Preventive ff Perfective

Adaptive maintenance</pre>

## Slide 25 {#slide-25}

**Reactive Maintenance: Responding to Failure &amp; Change Corrective Adaptive # CG Diagnosing and fixing ** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L01-025.webp" loading="lazy" alt="Lecture 1, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reactive Maintenance: Responding to Failure &amp; Change

Corrective Adaptive

# CG

Diagnosing and fixing errors after Modifying the system to cope with

detection. changes in the software
environment.

Resolving blocking issues and bugs. New operating systems, hardware
shifts, or platform updates.

Characteristics: Triggered by user reports or system alerts. Often involves unscheduled downtime.</pre>

## Slide 26 {#slide-26}

**Modifying the system to cope with changes in the software Corrective Adaptive environment Diagnosing** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L01-026.webp" loading="lazy" alt="Lecture 1, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Modifying the
system to cope with
changes in the
software
Corrective Adaptive environment

Diagnosing and
fixing errors

Implementing

Increasing software | P
functional

maintainability or
enhancements

reliability to prevent
problems in the future to the software

Perfective maintenance</pre>

## Slide 27 {#slide-27}

**Modifying the system to cope with changes in the software Corrective Adaptive environment Diagnosing** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L01-027.webp" loading="lazy" alt="Lecture 1, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Modifying the
system to cope with
changes in the
software
Corrective Adaptive environment

Diagnosing and
fixing errors

“
( : : Implementin
Increasing software V Perfective Acedia .
maintainability or enhancements

reliability to prevent
problems in the future to the software

———

Preventive maintenance</pre>

## Slide 28 {#slide-28}

**Reactive maintenance Combines Corrective and Adaptive maintenance Responding to maintenance issues a** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L01-028.webp" loading="lazy" alt="Lecture 1, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reactive maintenance

Combines Corrective and Adaptive maintenance

Responding to maintenance issues as they arise, in
response to user reports or system alerts.

Can be costly and disruptive, as it often involves
unscheduled downtime or emergency repairs.

Can be necessary in situations where issues cannot
be predicted or prevented through proactive or
predictive measures.

@
v

| Monitor performance of software «&lt;——-

v
Did a breakdown or unusual activity occur? &gt;
Yes

v

| Perform reactive maintenance A</pre>

## Slide 29 {#slide-29}

**Proactive maintenance * Combines preventive and perfective maintenance * Taking preemptive measures ** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L01-029.webp" loading="lazy" alt="Lecture 1, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Proactive maintenance

* Combines preventive and perfective maintenance

* Taking preemptive measures to prevent maintenance
issues from occurring.

* Activities such as code refactoring, performance
optimization, and proactive testing.

¢ Reduce the risk of unexpected downtime or
performance issues, and improve system reliability.

* Beneficial for mission-critical systems or systems that

are expected to operate for extended periods of time.

@
Y

Monitor performance of software «—

v
Is routine maintenance scheduled? &gt;
Yes
v

Y

Perform proactive maintenance A</pre>

## Slide 30 {#slide-30}

**| Types of proactive software maintenance *Periodic Maintenance: Performed on a fixed schedule to ap** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L01-030.webp" loading="lazy" alt="Lecture 1, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">| Types of proactive software maintenance

*Periodic Maintenance: Performed on a fixed schedule to apply updates and

optimizations regularly.
*Condition-Based Maintenance: Triggered by real-time performance to address issues

before failure.
«Planned Corrective Maintenance: Proactively fixes issues to prevent future problems.

&lt;6 ©

Periodic Condition-Based Planned Corrective
Maintenance Maintenance Maintenance</pre>

## Slide 31 {#slide-31}

**&quot; Reactive vs Proactive Maintenance Reactive Strategy Proactive Strategy ¢ Timing: After failure has** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L01-031.webp" loading="lazy" alt="Lecture 1, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">&quot; Reactive vs Proactive Maintenance

Reactive Strategy Proactive Strategy

¢ Timing: After failure has ¢ Timing: Before failure
occurred. (routine inspections).

¢ Cost: Low short-term, but ¢ Cost: Upfront investment in

high long-term due to tools, but cost-effective over
disruption. time.
¢ Risk: Shortens system e Risk: Reduces expensive
lifespan. repairs and improves
reliability.</pre>

## Slide 32 {#slide-32}

**Other types of maintenance • Autonomous - performed by the AI tools and not by maintenance staff • P** · Extraction: native

<details><summary>View source slide 32</summary><img src="../../assets/slides/L01-032.webp" loading="lazy" alt="Lecture 1, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Other types 
of 
maintenance 
• Autonomous - performed by the AI tools 
and not by maintenance staff
• Predictive - monitoring systems to predict 
future problems
• Prescriptive - intelligent systems collect and 
analyze information about their status and 
decide when to carry out maintenance 
works</pre>

## Slide 33 {#slide-33}

**Predictive software maintenance ¢ Use of data analytics and machine learning techniques to predict w** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L01-033.webp" loading="lazy" alt="Lecture 1, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Predictive software maintenance

¢ Use of data analytics and machine learning techniques
to predict when and where software failures or
performance issues are likely to occur.

Predictive Maintenance
Software

* By analyzing data from various sources, such as system
logs, user behavior, and sensor data, identify patterns

and anomalies that indicate potential (future) issues.

* Address issues before they cause significant downtime
or disruption

impending maintenance and carry it out before the
equipment in service actually wears or breaks down.

* Help optimize maintenance schedules and resource
allocation.

33</pre>

## Slide 34 {#slide-34}

**Autonomous software maintenance • Uses artificial intelligence (AI) techniques to automate aspects o** · Extraction: native

<details><summary>View source slide 34</summary><img src="../../assets/slides/L01-034.webp" loading="lazy" alt="Lecture 1, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Autonomous software maintenance
• Uses artificial intelligence (AI) techniques to automate aspects of the 
software maintenance process.
• Software can self-diagnose problems, identify potential areas for 
improvement, and even make changes to its own code to address issues.
• Reduce the need for human intervention in the maintenance process, 
improve the speed and accuracy of maintenance tasks, and minimize 
the risk of human error.
• Can be applied for bug fixing, patching, upgrading, and performance 
optimization.</pre>

## Slide 35 {#slide-35}

**~ Prescriptive maintenance « * 4% * Aims to streamline asset maintenance and reduce downtime by reco** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L01-035.webp" loading="lazy" alt="Lecture 1, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">~ Prescriptive maintenance
«

*

4% * Aims to streamline asset maintenance and
reduce downtime by recommending
maintenance only when required.

ee ~=—* SyStems can identify the root causes of issues
and recommend the most appropriate solutions.
¢ Enables organizations to address issues ina
&#x27; targeted and efficient manner, reducing the risk
‘ of unintended consequences or wasted effort.

&#93;

35</pre>

## Slide 36 {#slide-36}

**The Evolution of Inteligent Maintenance Reactive Predictive Prescriptive (RM) (PdM) (RxM) What happe** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L01-036.webp" loading="lazy" alt="Lecture 1, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Evolution of Inteligent
Maintenance

Reactive Predictive Prescriptive
(RM) (PdM) (RxM)

What happened? Why did it happen? What will happen? What should | do?
(Past) (Prevention) (Anticipation via (Al Recommendation)
Data/ML)</pre>

## Slide 37 {#slide-37}

**The Future is Autonomous Autonomous Maintenance: Performed by Al tools, not staff. - Self-diagnosis ** · Extraction: ocr

<details><summary>View source slide 37</summary><img src="../../assets/slides/L01-037.webp" loading="lazy" alt="Lecture 1, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Future is Autonomous

Autonomous Maintenance:

Performed by Al tools, not staff.

- Self-diagnosis of problems

- Self-healing (identifying improvements
and patching own code)

- Automated upgrading

Removes human bottlenecks.
Minimizes error.
Maximizes speed.</pre>

## Slide 38 {#slide-38}

**THE NEW ERA: Al-AUGMENTED MAINTENANCE AUTOMATION PREDICTION Routine patching Forecasting &amp; upgrading** · Extraction: ocr

<details><summary>View source slide 38</summary><img src="../../assets/slides/L01-038.webp" loading="lazy" alt="Lecture 1, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE NEW ERA: Al-AUGMENTED MAINTENANCE

AUTOMATION PREDICTION
Routine patching Forecasting
&amp; upgrading. failures.

AI CORE
REPAIR wh RESOLUTION
Self-diagnosis &amp; Vulnerability
correction. detection.

Moving from manual, reactive fixes to autonomous, predictive health.</pre>

## Slide 39 {#slide-39}

**AUTOMATED DETECTION AND REFACTORING z DETECTION Tools: CodeQL, SonarQube, DeepCode Function: Automat** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L01-039.webp" loading="lazy" alt="Lecture 1, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">AUTOMATED DETECTION AND REFACTORING

z

DETECTION

Tools: CodeQL,
SonarQube, DeepCode

Function: Automatically
analyze code to identify
security vulnerabilities.

Impact: Microsoft uses
CodeQL to detect zero-day
vulnerabilities.

&gt; Result: 30% fewer

security incidents.

/
da

° CORRECTION

Tools: OpenAl Codex,
GPT-4, IBM Watson

Function: Optimizing
legacy code and generating
efficient versions.

© Example: IBM Watson Al

modernizing legacy
systems.</pre>

## Slide 40 {#slide-40}

**Questions?** · Extraction: ocr · **Review: sparse text**

<details><summary>View source slide 40</summary><img src="../../assets/slides/L01-040.webp" loading="lazy" alt="Lecture 1, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Questions?</pre>

