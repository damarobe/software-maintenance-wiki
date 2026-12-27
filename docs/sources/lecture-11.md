# Lecture 11 · Source reference

**Source:** Lecture 11. Software reviews and inspections (2026).pdf. **Pages:** 37.

[Read the textbook chapter](../lectures/lecture-11.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Software Review and Inspection R. Damaševičius, robertas.damasevicius@polsl.pl** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L11-001.webp" loading="lazy" alt="Lecture 11, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software Review
and Inspection
R. Damaševičius, 
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**Lecture Objectives Software understanding 2 Understand the purpose of software reviews and inspectio** · Extraction: native

<details><summary>View source slide 2</summary><img src="../../assets/slides/L11-002.webp" loading="lazy" alt="Lecture 11, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Lecture 
Objectives
Software understanding
2
Understand the purpose of software 
reviews and inspections
Distinguish between defects, errors, 
failures, and problems
Identify different types of software 
reviews
Explain the software inspection process 
and roles
Understand how reviews improve 
software quality</pre>

## Slide 3 {#slide-3}

**The Vocabulary of Quality te Defect An imperfection in a work product that does not meet requirement** · Extraction: ocr

<details><summary>View source slide 3</summary><img src="../../assets/slides/L11-003.webp" loading="lazy" alt="Lecture 11, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Vocabulary of Quality

te
Defect
An imperfection in a work product that does not

meet requirements and needs repair or replacement.

(Source: Project Management Institute)

IM

Failure
Termination of a product&#x27;s ability to perform a
required function within specified limits.
(Source: ISO/IEC 25000 :2005 &amp; 24765:2009)

&lt;i
Error

A human action that produces an incorrect result.
(Source: ISO/IEC 24765:2089)

Problem
Difficulty, uncertainty, or a negative situation
experienced by users resulting from an
unsatisfactory encounter with a system.
(Source: ISO/IEC 24765 :2009)</pre>

## Slide 4 {#slide-4}

**The Anatomy of a Defect Requirements Design Logical Syntactic defects defects defects (Syntax) Q | b** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L11-004.webp" loading="lazy" alt="Lecture 11, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Anatomy of a Defect

Requirements Design Logical Syntactic
defects defects defects (Syntax)

Q | be

Standards Interface Reports Comments
defects defects _ defects defects</pre>

## Slide 5 {#slide-5}

**The creator&#x27;s blind spot Code readers naturally struggle to notice their own mistakes. Software deve** · Extraction: ocr

<details><summary>View source slide 5</summary><img src="../../assets/slides/L11-005.webp" loading="lazy" alt="Lecture 11, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The creator&#x27;s
blind spot

Code readers naturally struggle to
notice their own mistakes. Software
development is an inherently
collaborative activity, and detecting
defects requires fresh perspectives.

One of the most effective code
quality assurance methods in

software engineering is having
other people spot the mistakes. Collaborative Review Vision</pre>

## Slide 6 {#slide-6}

**Modern Code Review Formats Pair Programming Real-time collaborative coding and immediate review. The** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L11-006.webp" loading="lazy" alt="Lecture 11, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Modern Code Review Formats

Pair Programming

Real-time collaborative
coding and immediate
review.

The Email Thread

Asynchronous, patch-
based discussion.

on

Over the Shoulder

Informal, desk-side
walkthroughs between
peers.

Tool Assisted

Dedicated, web-based
platform reviews.</pre>

## Slide 7 {#slide-7}

**Software review &quot;A process or meeting during which a software product is examined by a project pers** · Extraction: native

<details><summary>View source slide 7</summary><img src="../../assets/slides/L11-007.webp" loading="lazy" alt="Lecture 11, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software review
&quot;A process or meeting during which a software product is examined by 
a project personnel, managers, users, customers, user representatives, 
or other interested parties for comment or approval&quot;
One of the most effective code quality assurance methods in software 
engineering
The main purpose is to detect code defects (errors) before testing
Allows to improve the overall quality of software
7</pre>

## Slide 8 {#slide-8}

**Aspect Review Testing Type Static analysis Dynamic execution Requires running code No Yes Detects De** · Extraction: ocr

<details><summary>View source slide 8</summary><img src="../../assets/slides/L11-008.webp" loading="lazy" alt="Lecture 11, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Aspect Review Testing

Type Static analysis Dynamic execution
Requires running code No Yes

Detects Design and logic issues Runtime failures
Stage Early development Later development</pre>

## Slide 9 {#slide-9}

**Why review? Testing alone is not enough. Average Defect Detection Rates Unit Testing 25% Functional ** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L11-009.webp" loading="lazy" alt="Lecture 11, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Why review? Testing alone is not enough.

Average Defect Detection Rates
Unit Testing 25%
Functional Testing 35%
Integration Testing 45%

Project &amp; Code Review 55% - 60%

Stranger</pre>

## Slide 10 {#slide-10}

**What exactly are we reviewing? Code is just one piece of the puzzle. Effective quality assurance ins** · Extraction: ocr

<details><summary>View source slide 10</summary><img src="../../assets/slides/L11-010.webp" loading="lazy" alt="Lecture 11, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">What exactly are we reviewing?

Code is just one piece of the puzzle. Effective quality assurance inspects
artifacts across the entire development lifecycle.

JV Software systems

&amp; prototypes

Software User interface
architecture specifications &amp;
documents Interface design

i, y iS
= ay Requirements
L documents

Software
architecture
documents

Online and paper

mF 4 Functional

documentation

specifications</pre>

## Slide 11 {#slide-11}

**Code Review Checklist Are requirements correctly implemented? Are variable names meaningful? Is t** · Extraction: native

<details><summary>View source slide 11</summary><img src="../../assets/slides/L11-011.webp" loading="lazy" alt="Lecture 11, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Code Review 
Checklist
Are requirements correctly 
implemented?
Are variable names meaningful?
Is the code readable and 
maintainable?
Are error conditions handled?
Are security risks addressed?
Does the code follow coding 
standards?
11</pre>

## Slide 12 {#slide-12}

**Original Code Issues Detected Improved Version «&gt; Python «&gt; Python def ( ” + No validation for empty** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L11-012.webp" loading="lazy" alt="Lecture 11, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Original Code

Issues Detected Improved Version
«&gt; Python «&gt; Python
def ( ” + No validation for empty list (values):
e . “Return the average of a list of numbers.
fap f (en( )): * Loop unnecessarily complex :
(“List cannot be empty&quot;)
&#x27; &#91;i&#93; .
con ( ) * Lack of documentation ‘ Se

Code Review Example

jerstanding</pre>

## Slide 13 {#slide-13}

**Typical Defects Found in Code Reviews Logic errors Missing validation Incorrect variable usage S** · Extraction: native

<details><summary>View source slide 13</summary><img src="../../assets/slides/L11-013.webp" loading="lazy" alt="Lecture 11, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Typical 
Defects Found 
in Code 
Reviews
Logic errors
Missing validation
Incorrect variable usage
Security vulnerabilities
Inefficient algorithms
Poor documentation
Software understanding
13</pre>

## Slide 14 {#slide-14}

**Two approaches to software review Formal Reviews Informal Reviews Structured &amp; Systematic Continuous** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L11-014.webp" loading="lazy" alt="Lecture 11, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Two approaches to software review

Formal Reviews Informal Reviews
Structured &amp; Systematic Continuous &amp; Collaborative

e Formal inspections and e Happens from the beginning of
structured code reading. a project. Includes open monthly
Typically involves strict roles meetings to deliver status
and checklists. updates, gather feedback from

colleagues, and confirm
improvements.

Result: Improved system quality
and team communication.</pre>

## Slide 15 {#slide-15}

**The 5 Dimensions of Software Inspection A comprehensive review taxonomy to categorize the moving par** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L11-015.webp" loading="lazy" alt="Lecture 11, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The 5 Dimensions of Software Inspection

A comprehensive review taxonomy to categorize the moving parts of software quality assurance.

Technical

Dimension

Goal: Characterize
different inspection
methodological
variations

Process

Products

Team Roles, Siz
and Selection

Reading Technique

Managerial
Dimension

Goal: Characterize the
effects inspection have
on the project and vice

versa

Effort

Others

Software Inspection

Organizational
Dimension

Goal: Characterize the
effects inspection have

on the organization and
vice versa

Project Structure

Assessment
Dimension

Goal: Characterize the
qualitative and
quantitative effects
inspections have

Qualitative
Assessment

Quantitative
Assessment

Tool

Dimension

Goal: Characterize the
support for inspections
with tools

Purpose

Supported
inspection
approach</pre>

## Slide 16 {#slide-16}

**Taxonomy breakdown: Execution and Management Technical Dimension Products 5 F (Requirements, Reading** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L11-016.webp" loading="lazy" alt="Lecture 11, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Taxonomy breakdown: Execution and Management

Technical Dimension

Products

5 F (Requirements, Reading
Goal: Characterize == Design, Code, Techniques
methodological variations. Test cases)

Managerial Dimension

Goal: Characterize how inspection
results affect the project.

Project costs Project Product

(Effort) duration quality</pre>

## Slide 17 {#slide-17}

**Taxonomy breakdown: Organization, Evaluation, and Tooling Organizational Evaluation Tool Dimension D** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L11-017.webp" loading="lazy" alt="Lecture 11, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Taxonomy breakdown: Organization,
Evaluation, and Tooling

Organizational Evaluation Tool Dimension
Dimension Dimension

Focus: The mutual Focus: Assessing Focus: The

impact between the cost-effectiveness infrastructure.
organization and the (cost/benefit ratio) Describes the tools
review. Includes through qualitative used, their specific
project structure, and quantitative goals, and the review
team setup, and metrics. methods they

environment. support.</pre>

## Slide 18 {#slide-18}

**The 5-Step Software Review Lifecycle Step 1: Step 2: Soave f Step 4: Step 5: Planning Preparation Re** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L11-018.webp" loading="lazy" alt="Lecture 11, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The 5-Step Software Review Lifecycle

Step 1: Step 2: Soave f Step 4: Step 5:
Planning Preparation Rework Follow-up

Meeting ; ;
4&#93; = (On their own (On their own
2) fancy) (60 mins) time) time)</pre>

## Slide 19 {#slide-19}

**Va Author Creates the software/document and presents it. The Review Team Recorder &amp; Moderator Leads ** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L11-019.webp" loading="lazy" alt="Lecture 11, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Va

Author

Creates the
software/document
and presents it.

The Review Team

Recorder

&amp;

Moderator

Leads the process,
assigns roles, and
schedules.

Reader

Guides the team
through the
document during
the meeting.

Logs defects and
action items.

Inspector

The reviewers who
independently
analyze the code.</pre>

## Slide 20 {#slide-20}

**The Formal Inspection Lifecycle Work Product ? Planning Preparation F Defect List Reinspect Meeting ** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L11-020.webp" loading="lazy" alt="Lecture 11, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Formal Inspection Lifecycle

Work Product ?
Planning

Preparation

F Defect List
Reinspect Meeting

Rework

Follow-Up ‘= Required a Optional</pre>

## Slide 21 {#slide-21}

**Phase 1: Planning &amp; Logistics Success is dictated before the code is even read. The Moderator acts a** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L11-021.webp" loading="lazy" alt="Lecture 11, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Phase 1: Planning &amp; Logistics

Success is dictated before the code is even read. The Moderator acts as
the engine of the planning phase.

Assign specific roles to team members.
o, «/ Schedule the appointed meeting (time and place).

a= Invite the reviewers (inspectors).

Moderator AS Prepare all necessary meeting materials.

~/ Distribute materials to reviewers well in advance.</pre>

## Slide 22 {#slide-22}

**Phase 2: Solo Preparation Deep analysis happens individually, starting at least 5 days before the me** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L11-022.webp" loading="lazy" alt="Lecture 11, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Phase 2: Solo Preparation

Deep analysis happens individually, starting at least 5 days before the meeting.

Key Constraint: Review Intensity

J —
a. Ei So»,
Workflow Step 1 ugg © Workflow Step 2 f St a

Author presents the Reviewers work alone to
software and provides read, check for errors, and . sas
documentation. annotate the software Review Intensity E carefully

with comments: paced at 125 to 500 lines of
code per hour.

Tactics:

Reviewers adopt specific roles (e.g., end-user vs. designer).
« Evaluate specific scenarios.

« Read code in a specific direction (top-to-bottom or bottom-to-top).</pre>

## Slide 23 {#slide-23}

**Inside the Review Meeting Pre-Meeting The moderator plans the process. The code author introduces th** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L11-023.webp" loading="lazy" alt="Lecture 11, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Inside the Review Meeting

Pre-Meeting

The moderator plans
the process.

The code author

introduces the
product (“Overview’).

Hour 1

The programmer
(‘code inspector&quot;)

reviews the product.

Hour 2

Errors are formally
discussed and
logged (&lt;2 hours).

The “Third Hour”

Strictly dedicated to
discussing future
improvements, not
current bugs.

&#91;Optional Extension&#93;

Resolution

Errors are corrected,
moderator checks
work, causal analysis

performed to
eliminate root causes.</pre>

## Slide 24 {#slide-24}

**Closing the Loop (Post-Meeting) RECORD Card 1 i) Moderator prepares the meeting record. Track 2: Eng** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L11-024.webp" loading="lazy" alt="Lecture 11, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Closing the Loop (Post-Meeting)

RECORD
Card 1 i)
Moderator

prepares the

meeting record.

Track 2: Engineering

IMPROVEMENT

?,

Card 1 {3}
Authors review
comments and
improve the software.

—

COMMENTS
Card 2 &amp;
Reviewers forward
specific comments to
authors.

CHANGES
fo}
Card 2 a

Reviewers are
informed of changes.

es

&gt;

REPORT

Card 3 o&amp;

Final report forwarded
to participants and
managers.

VERIFICATION

Card 3 Q

Moderator verifies all
required changes are
made.

RE-MEETING

If complex, a
new meeting is
convened.

PROCESS END

If verified,
moderator
announces
the end of the
review
process.</pre>

## Slide 25 {#slide-25}

**The Review Report Anatomy Ponee Tie acaeneY total length Executive Summary (For Management) Detailed** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L11-025.webp" loading="lazy" alt="Lecture 11, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Review Report Anatomy Ponee Tie acaeneY

total length

Executive Summary (For Management) Detailed Results (For Participants)
2 Cd
24Hrs (Y) Prepared shortly after the meeting e

People Total _ .

Attended Questions/Errors ; Y) List of detected defects categorized by bia
Found roa type and complexity

+ How many people attended ) All questions with annotations =)
¢ Meeting date and duration
¢ Total number of questions/errors found ; ;
* Goal: Assess how well things are working and 4} Specific Action Items 8

justify effort/costs.</pre>

## Slide 26 {#slide-26}

**The Review Quality Model Number of Inspectors Team Characteristics 7 Experience of Inspectors Number** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L11-026.webp" loading="lazy" alt="Lecture 11, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Review Quality Model

Number of Inspectors

Team

Characteristics 7
Experience of Inspectors

Number of
Process . Reading Technique detected
Characteristics defects in an

Organization of Defect inspection
Detection Activity

Life-cycle Product

Size of the Product

Product

Characteristics Difficulty of the Product

Initial Quality of the Product</pre>

## Slide 27 {#slide-27}

**Critical Success Factors These elements are essential for ensuring the effectiveness and value of th** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L11-027.webp" loading="lazy" alt="Lecture 11, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Critical Success Factors

These elements are essential for ensuring the effectiveness and value of the inspection process.
GY Process is performed in a standardized, structured form.

Y Inspectors are technically competent and qualified.

GY Moderators are formally trained.

GY Proper planning is executed.

G High degree of professionalism is maintained.

Y All participants complete preparation before the inspection meeting begins.</pre>

## Slide 28 {#slide-28}

**Beyond bug hunting: The holistic benefits of review Defect Prevention Justifying quality and learnin** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L11-028.webp" loading="lazy" alt="Lecture 11, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Beyond bug hunting: The holistic benefits of review

Defect Prevention

Justifying quality and learning from
errors to prevent future mistakes.

Consistency &amp; Performance

Ensuring consistent design
implementation and optimizing code
for better performance.

~

Qa

Knowledge Transfer

Personnel training, sharing new
techniques, and boosting team
creativity.

QA Compliance

Monitoring project quality, fulfilling
requirements, and ensuring strict
compliance with QA standards.</pre>

## Slide 29 {#slide-29}

**The Code Review Tool Landscape Tool-assisted review is a common IT industry practice. Advanced measu** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L11-029.webp" loading="lazy" alt="Lecture 11, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The Code Review Tool Landscape

Tool-assisted review is a common IT industry practice. Advanced measures
include integrating with setup management systems (e.g., SVN, Eclipse) and
automatically highlighting code differences (diff functions).</pre>

## Slide 30 {#slide-30}

**Tool Spotlight: Sourcetrail Core Value A free, Open-Source source code explorer providing interactiv** · Extraction: ocr

<details><summary>View source slide 30</summary><img src="../../assets/slides/L11-030.webp" loading="lazy" alt="Lecture 11, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Tool Spotlight: Sourcetrail

Core Value

A free, Open-Source source code explorer
providing interactive dependency graphs.

&lt; &gt;) Language &amp; Platform

Language Support: C, C++, Java, and Python. |
Platform Availability: Windows, MacOS, Linux.

SOURCETRAIL</pre>

## Slide 31 {#slide-31}

**Navigating Code Visually eco oo &lt; 0 Sourcetrail Graph Nodes: All named symbols (functions, classes, ** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L11-031.webp" loading="lazy" alt="Lecture 11, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Navigating Code Visually

eco oo &lt;

0 Sourcetrail

Graph

Nodes: All named
symbols (functions,
classes, files)

public
Turn
getToken

displayed as distinct
blocks.

public
Show
SameinRow
MaksMove

public

ne |
Turn

Edges: Connected lines getToken

displaying relationships (type getName
use, function call, file include).

+
ia)

Fira Code Open Sans

class Class€xpr
setType(oreatat=ClassExpr)
setType(super.st=ClassExpr))
super.super;

class TicTacToe:Class€xpr {
setType(asyer, setName);
super();
bonsen();
renmove( Field);

}
class Field(Testt) {

setType(nrownt2);
return tokew1;

Code View: Holds
implementation
details, highlighting
local

variables and
references.

class TicTacToe::Movez) {
setType(ncowntt);
super(Run();
}
}
class TicTacToe::Run {

void PlayerTicTacToe, Player) {
Player.Field);

getTokerSameInReow() {
super:Makely.cnecx );

1. Index your Source Code | 2. Find any Symbol | 3. Navigate Visually</pre>

## Slide 32 {#slide-32}

**Industry Insight: How Google Reviews Code Allc that gets b needs to be i y at least one e n... Now p** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L11-032.webp" loading="lazy" alt="Lecture 11, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Industry Insight: How Google Reviews Code

Allc that gets
b needs to be

i y at least one

e n... Now
people use Mondrian
&#91;Rietveld&#93; to do code
reviews, and obviously, we
spend a good chunk of our

time reviewin if
— Amanda Cam
Software Engineer, le.

The Big Googly Picture

pot

Reviewers &amp;
OWNERS

write comments

LGTM Please
(Looks good) do this command

Mondrian UI

Coder</pre>

## Slide 33 {#slide-33}

**Collaborative Web Tools at Yelp &amp; Facebook Yelp&#x27;s Dialogue Model Facebook&#x27;s Notification Engine The ** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L11-033.webp" loading="lazy" alt="Lecture 11, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Collaborative Web Tools at Yelp &amp; Facebook

Yelp&#x27;s Dialogue Model Facebook&#x27;s Notification Engine

The reviewer goes through the diff, adds inline comments, Engineers submit changes to a web-based tool. The tool

and sends them back. It is meant to be a dialogue. Once automatically notifies requested reviewers alongside any

questions are addressed, the reviewer clicks ‘Ship It!’ and the other engineers who might be interested (e.g., those who
code is merged into the main branch for same-day deployment. previously worked on the changed function).

Insights from Alan Fineberg Insights from Ryan McElroy</pre>

## Slide 34 {#slide-34}

**Collaborative Web Tools at Yelp &amp; Facebook Yelp&#x27;s Dialogue Model Facebook&#x27;s Notification Engine The ** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L11-034.webp" loading="lazy" alt="Lecture 11, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Collaborative Web Tools at Yelp &amp; Facebook

Yelp&#x27;s Dialogue Model Facebook&#x27;s Notification Engine

The reviewer goes through the diff, adds inline comments, Engineers submit changes to a web-based tool. The tool

and sends them back. It is meant to be a dialogue. Once automatically notifies requested reviewers alongside any

questions are addressed, the reviewer clicks ‘Ship It!’ and the other engineers who might be interested (e.g., those who
code is merged into the main branch for same-day deployment. previously worked on the changed function).

Insights from Alan Fineberg Insights from Ryan McElroy</pre>

## Slide 35 {#slide-35}

**Summary Software reviews detect defects early Reviews complement testing Inspections are structur** · Extraction: native

<details><summary>View source slide 35</summary><img src="../../assets/slides/L11-035.webp" loading="lazy" alt="Lecture 11, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Summary
Software reviews detect defects early
Reviews complement testing
Inspections are structured review processes
Clear roles and preparation improve effectiveness
Code reviews significantly improve software quality
35</pre>

## Slide 36 {#slide-36}

**Video lessons How to Review Someone Else&#x27;s Code https://www.youtube.com/watch?v=TlXy_i27N3w Code Rev** · Extraction: native

<details><summary>View source slide 36</summary><img src="../../assets/slides/L11-036.webp" loading="lazy" alt="Lecture 11, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Video lessons
How to Review Someone Else&#x27;s Code
https://www.youtube.com/watch?v=TlXy_i27N3w
Code Review Best Practices
https://www.youtube.com/watch?v=a9_0UUUNt-Y</pre>

## Slide 37 {#slide-37}

**Questions? 37** · Extraction: native · **Review: sparse text**

<details><summary>View source slide 37</summary><img src="../../assets/slides/L11-037.webp" loading="lazy" alt="Lecture 11, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Questions?
37</pre>

