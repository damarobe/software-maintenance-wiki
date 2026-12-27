# Lecture 9 · Source reference

**Source:** Lecture 9. Configuration management and version control (2026).pdf. **Pages:** 44.

[Read the textbook chapter](../lectures/lecture-09.md). Original PDF excluded. Images are optimized visual references, not PDF downloads. Text below is machine-extracted and may contain OCR errors; consult the image for equations and diagrams. Third-party attributions in the original slides are retained.

## Slide 1 {#slide-1}

**Configuration management and version control Robertas Damaševičius, robertas.damasevicius@polsl.pl** · Extraction: native

<details><summary>View source slide 1</summary><img src="../../assets/slides/L09-001.webp" loading="lazy" alt="Lecture 9, slide 1; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Configuration 
management 
and version 
control
Robertas Damaševičius,
robertas.damasevicius@polsl.pl</pre>

## Slide 2 {#slide-2}

**CHANGE IS A FUNDAMENTAL FACT OF LIFE IN SOFTWARE ENGINEERING. Software is never static. Converging p** · Extraction: ocr

<details><summary>View source slide 2</summary><img src="../../assets/slides/L09-002.webp" loading="lazy" alt="Lecture 9, slide 2; machine-readable transcription follows below."></details>

<pre class="slide-transcript">CHANGE IS A FUNDAMENTAL FACT OF
LIFE IN SOFTWARE ENGINEERING.

Software is never static. Converging pressures force continuous evolution
throughout the lifecycle of any computer software.
|

|

CUSTOMERS Se AnE DEVELOPERS
Modifying requirements, SYSTEM Modifying technical
expected data, functionality, approaches.
or delivered services. =
MANAGERS EXTERNAL
Modifying project priorities REALITIES
and approaches due to New market conditions,
reorganizations or &lt; strict budget/schedule
business sizing. SS ~~ constraints, or the

= detection of required

: error corrections.</pre>

## Slide 3 {#slide-3}

**Reasons of Software Change New business or market conditions may dictate changes in requirements or ** · Extraction: native

<details><summary>View source slide 3</summary><img src="../../assets/slides/L09-003.webp" loading="lazy" alt="Lecture 9, slide 3; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Reasons of 
Software 
Change
New business or market conditions may dictate 
changes in requirements or business rules.
Customers may ask for 
modification of:
Data produced
Functionality delivered 
Services delivered by a computer 
program
Reorganization or change of business size (
 or 
) 
may cause changes in project priorities.
Budgeting or scheduling constraints may cause a 
redefinition of the system to be built
Errors  detected in the software need to be 
corrected</pre>

## Slide 4 {#slide-4}

**UNMANAGED CHANGE CREATES IMMEDIATE LOGISTICAL FRICTION. The core problem of software evolution is th** · Extraction: ocr

<details><summary>View source slide 4</summary><img src="../../assets/slides/L09-004.webp" loading="lazy" alt="Lecture 9, slide 4; machine-readable transcription follows below."></details>

<pre class="slide-transcript">UNMANAGED CHANGE CREATES
IMMEDIATE LOGISTICAL FRICTION.

The core problem of software evolution is the need for coordination. Uncontrolled
changes rapidly increase the costs of making modifications to a system.

MULTIPLE PARALLEL _ VERSION

|
CONTRIBUTORS ENVIRONMENTS | FRAGMENTATION
Multiple people working Software must run flawlessly across Teams must simultaneously support
simultaneously on overlapping entirely different machines and | released systems, custom-configured
software components. operating systems. systems, and systems currently
|

| under development.</pre>

## Slide 5 {#slide-5}

**What is Software Configuration? How to manage ‘change’ in software ? Software engineering process pr** · Extraction: native

<details><summary>View source slide 5</summary><img src="../../assets/slides/L09-005.webp" loading="lazy" alt="Lecture 9, slide 5; machine-readable transcription follows below."></details>

<pre class="slide-transcript">What is 
Software 
Configuration?
How to manage ‘change’ in software ? 
Software engineering process produces 
three main categories of outputs:
• Computer programs
• both source and executable
• Documentation
• both technical and user
• Data
• within a program or external to it
These items are called a ‘software 
configuration’.</pre>

## Slide 6 {#slide-6}

**The SCM (Software Configuration Management) is a set of activities that have been developed to manag** · Extraction: ocr

<details><summary>View source slide 6</summary><img src="../../assets/slides/L09-006.webp" loading="lazy" alt="Lecture 9, slide 6; machine-readable transcription follows below."></details>

<pre class="slide-transcript">The SCM (Software Configuration Management) is a set of activities
that have been developed to manage change throughout the
software life cycle

Purpose:
Systematically control changes to the configuration and maintain the integrity
and traceability of the configuration throughout the system’s life cycle

Four primary objectives

* To identify all items that collectively define the software configuration
* To manage changes to one or more of these items
* To facilitate the construction of different versions of an application</pre>

## Slide 7 {#slide-7}

**Software Configuration Management brings discipline to product evolution. SCM is the discipline and ** · Extraction: ocr

<details><summary>View source slide 7</summary><img src="../../assets/slides/L09-007.webp" loading="lazy" alt="Lecture 9, slide 7; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software Configuration Management brings discipline to product evolution.

SCM is the discipline and technique of initiating, evaluating, and controlling change to software products during and after the software engineering process.

MAINTAIN

Ensure software quality
and traceability are
maintained as the
configuration evolves.

CONSTRUCT

Facilitate the

construction of
different versions
of an application.

MANAGE

Systematically
control changes
to one or more
of these items.

IDENTIFY

Catalog all items
that collectively
define the software
configuration.

GOVERNED BY ANSI-APPROVED STANDARDS:
IEEE 828 (SCM Plans) and IEEE 1042 (Guide to SCM).</pre>

## Slide 8 {#slide-8}

**Unmanaged code causes chaos; ay A Increase in @ B manual effort y (months wasted) A Failed implement** · Extraction: ocr

<details><summary>View source slide 8</summary><img src="../../assets/slides/L09-008.webp" loading="lazy" alt="Lecture 9, slide 8; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Unmanaged code

causes chaos;
ay A Increase in
@ B manual effort
y (months
wasted)
A Failed

implementations

ASS A Unexpected
aN outages
TOR
e

— r A Lost productivity

Endless
@ e firefighting

&amp;

configuration management
restores control

© Reduced risk of
security breaches

© Cost reduction
@ Greater agility

© Efficient change
management

g Quicker restoration
of service

Better release
management</pre>

## Slide 9 {#slide-9}

**Change managed is quality maintained. Software Configuration Management is not about preventing chan** · Extraction: ocr

<details><summary>View source slide 9</summary><img src="../../assets/slides/L09-009.webp" loading="lazy" alt="Lecture 9, slide 9; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Change managed is quality maintained.

Software Configuration Management is not about preventing change—it is about embracing it systematically. By
identifying SCls, establishing rigorous baselines, and controlling versions through standardized IEEE practices,
teams can manage evolving systems efficiently while protecting the fundamental integrity of the product.

UNCONTROLLED CHANGE MANAGED QUALITY

=~

Pog,
&lt; Nie
Codes a 6s?&quot; Ke \
ey
BES
{3 \ Se =
aay RS
Oo =\ 2)
Os ,, V/s

- } = &lt;code”</pre>

## Slide 10 {#slide-10}

**Educational video Software Configuration Management https://www.youtube.com/watch?v=AaHaLjuzUm8** · Extraction: native

<details><summary>View source slide 10</summary><img src="../../assets/slides/L09-010.webp" loading="lazy" alt="Lecture 9, slide 10; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Educational 
video
Software Configuration Management
https://www.youtube.com/watch?v=AaHaLjuzUm8</pre>

## Slide 11 {#slide-11}

**What Software Configuration Management does? • Problem: • Multiple people have to work on software t** · Extraction: native

<details><summary>View source slide 11</summary><img src="../../assets/slides/L09-011.webp" loading="lazy" alt="Lecture 9, slide 11; machine-readable transcription follows below."></details>

<pre class="slide-transcript">What Software 
Configuration 
Management 
does?
• Problem:
• Multiple people have to work on software that is 
changing
• More than one version of the software has to be 
supported:
• Released systems
• Custom configured systems (different 
functionality)
• System(s) under development
• Software must run on different machines and 
operating systems
Need for coordination
• Software Configuration Management 
• manages evolving software systems
• controls costs of making changes to a system</pre>

## Slide 12 {#slide-12}

**CONFIGURATION ITEMS ARE MORE THAN JUST SOURCE CODE. A Software Configuration Item (SCI) is defined a** · Extraction: ocr

<details><summary>View source slide 12</summary><img src="../../assets/slides/L09-012.webp" loading="lazy" alt="Lecture 9, slide 12; machine-readable transcription follows below."></details>

<pre class="slide-transcript">CONFIGURATION ITEMS ARE MORE THAN JUST SOURCE CODE.

A Software Configuration Item (SCI) is defined as any unit of information created as part of the software
engineering process. Any entity managed in this process can be brought under SCM control.

COMPUTER
PROGRAMS

- Source code listings
- Executable programs
- Linked modules

DOCUMENTATION

- Software Project Plans

- Requirements Specifications
(SRS)

- Design specs

- Test plans

~ User/Installation manuals

- Maintenance documents
(change orders, problem
reports)

DATA

- Internal databases

- Scheme and file structures
- Initial content

- External data resources</pre>

## Slide 13 {#slide-13}

**1. System Specification 2. Software Project Plan 3. Software Requirement Specification a) Graphical ** · Extraction: native

<details><summary>View source slide 13</summary><img src="../../assets/slides/L09-013.webp" loading="lazy" alt="Lecture 9, slide 13; machine-readable transcription follows below."></details>

<pre class="slide-transcript">1. System Specification
2. Software Project Plan
3. Software Requirement Specification
a)
Graphical analysis model
b)
Process specifications
c)
Prototype(s)
d)
Mathematical specification
4. Preliminary User Manual
5. Design specification
a)
Data design description
b)
Architectural design description
c)
Module design descriptions
d)
Interface design descriptions
e)
Object descriptions
6. Source code listing
7. Test specification
a)
Test plan and procedure
b)
Test cases and recorded results
8. Operation and installation manuals 
9. Executable program
a)
Module executable codes
b)
Linked modules executable codes
10. Database description
a)
Scheme and file structure 
b)
Inıtıal content
12.
User manual
13.
Maintenance documents
a) Software problem reports
b) Maintenance requests
c) Engineering change orders
14.
Standards and procedures for SE
Software Configuration Items are the target for configuration management techniques:
13</pre>

## Slide 14 {#slide-14}

**Software Configuration Objects = Each object has a set of distinct features that identify it. ° A th** · Extraction: ocr

<details><summary>View source slide 14</summary><img src="../../assets/slides/L09-014.webp" loading="lazy" alt="Lecture 9, slide 14; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software Configuration Objects

= Each object has a set of distinct features that identify it.

° A that is to all

° A that contains , a project , and
and/or information

¢ List of by the object

¢ The (i.e., the document, the file, the model,

etc.)</pre>

## Slide 15 {#slide-15}

**THE FIVE CORE TASKS OF THE SCM PROCESS As an SCI moves through its useful life, it flows outward thr** · Extraction: ocr

<details><summary>View source slide 15</summary><img src="../../assets/slides/L09-015.webp" loading="lazy" alt="Lecture 9, slide 15; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE FIVE CORE TASKS OF THE SCM PROCESS

As an SCI moves through its useful life, it flows outward through layers of control.
Depending on the scenario, actions implied by each task may or may not apply.

REPORTING:
Telling others about the changes made.
CONFIGURATION TON AUDITIN
enguring changes were made propery
CHANGE CONTROL:
puthotity to approve and prioritize Chang,
A \DENTIFICATION: ~—
yrorning and describing the o biece

CHANGE CONTROL: ge
whority to approve and nner ote

rrr N AUDITING:
RATION AUDIT Ny,

were

REPORTING:
Telling others about the changes made-</pre>

## Slide 16 {#slide-16}

**THE BLUEPRINT: THE SOFTWARE CONFIGURATION MANAGEMENT PLAN SCM planning begins in the early phases of** · Extraction: ocr

<details><summary>View source slide 16</summary><img src="../../assets/slides/L09-016.webp" loading="lazy" alt="Lecture 9, slide 16; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE BLUEPRINT: THE SOFTWARE CONFIGURATION MANAGEMENT PLAN

SCM planning begins in the early phases of a project. To conform with IEEE Std 828-2012, the SCMP must
meet strict consistency criteria, ensuring all activities are assigned and resourced.

7 Exe Ed

e |
&#x27; INTRODUCTION || MANAGEMENT (WHO?) | —_ ACTIVITIES (WHAT?)
Purpose, scope, terms, ! | Responsibilities and | Identification of 1
references. authorities. : project-specific tasks.
4. ‘5. 6.
| SCHEDULE (WHEN?) _ RESOURCES (HOW?) &#91; | MAINTENANCE
Sequence and coordination l Required tools and How the plan is kept current
with project milestones. | techniques. 4 during the lifecycle.
a. | _ a.</pre>

## Slide 17 {#slide-17}

**THE ACTORS WITHIN THE SCM ECOSYSTEM A character-driven ecosystem map showing the relationship betwee** · Extraction: ocr

<details><summary>View source slide 17</summary><img src="../../assets/slides/L09-017.webp" loading="lazy" alt="Lecture 9, slide 17; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE ACTORS WITHIN THE SCM ECOSYSTEM

A character-driven ecosystem map showing the relationship between operational roles.

is

Configuration Manager (CM)

Identifies items, administers the database,

and approves/rejects change requests.
Pe y patter&#93; &lt;/&gt; Developer /

=

To

= | Software Engineer
Project Manager

Assigns tasks and guides
project approach.

Z3
oe SS Ae

Customer / User iT

Generates change requests and Evaluates promotions for release,
approves final modifications. ensuring consistency.

Creates code modifications
triggered by change requests.

SCM Operational

Scenario

WW</pre>

## Slide 18 {#slide-18}

**THE SCM CYCLE IN ACTION A step-by-step flow of how a change request is safely processed through the ** · Extraction: ocr

<details><summary>View source slide 18</summary><img src="../../assets/slides/L09-018.webp" loading="lazy" alt="Lecture 9, slide 18; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE SCM CYCLE IN ACTION

A step-by-step flow of how a change request is safely processed through the configuration management ecosystem. Inter

5. SE checks in modified

1. Customer 2. Manager assigns blacisand notifice th
generates a the change request C as pees anes tne 6. CM creates a new
change request. to a Software Maraner (CM). system baseline.

Engineer (SE).

3. SE checks out
necessary
configuration
objects from the
database.

7. CM prepares a new
system release for
operation.

4. SE completes
necessary changes.</pre>

## Slide 19 {#slide-19}

**THE SCM CYCLE IN ACTION A step-by-step flow of how a change request is safely processed through the ** · Extraction: ocr

<details><summary>View source slide 19</summary><img src="../../assets/slides/L09-019.webp" loading="lazy" alt="Lecture 9, slide 19; machine-readable transcription follows below."></details>

<pre class="slide-transcript">THE SCM CYCLE IN ACTION

A step-by-step flow of how a change request is safely processed through the configuration management ecosystem. Inter

5. SE checks in modified

1. Customer 2. Manager assigns blacisand notifice th
generates a the change request C as pees anes tne 6. CM creates a new
change request. to a Software Maraner (CM). system baseline.

Engineer (SE).

3. SE checks out
necessary
configuration
objects from the
database.

7. CM prepares a new
system release for
operation.

4. SE completes
necessary changes.</pre>

## Slide 20 {#slide-20}

**Every system change begins with a formal, evaluated request Name/version of the so &#x27; Configuration I** · Extraction: ocr

<details><summary>View source slide 20</summary><img src="../../assets/slides/L09-020.webp" loading="lazy" alt="Lecture 9, slide 20; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Every system change begins with a formal,
evaluated request

Name/version of the so &#x27;
Configuration Item (CI) Originator details &amp; date
Originator details Indication of urgency
&amp; date
Description of the need

Mandatory impact evaluation

Accept/ = Assign &amp;
Reject Implement</pre>

## Slide 21 {#slide-21}

**Every system change begins with a formal, evaluated request Name/version of the so &#x27; Configuration I** · Extraction: ocr

<details><summary>View source slide 21</summary><img src="../../assets/slides/L09-021.webp" loading="lazy" alt="Lecture 9, slide 21; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Every system change begins with a formal,
evaluated request

Name/version of the so &#x27;
Configuration Item (CI) Originator details &amp; date
Originator details Indication of urgency
&amp; date
Description of the need

Mandatory impact evaluation

Accept/ = Assign &amp;
Reject Implement</pre>

## Slide 22 {#slide-22}

**Changes are controlled internally through promotion or externally via release Promotion An informal ** · Extraction: ocr

<details><summary>View source slide 22</summary><img src="../../assets/slides/L09-022.webp" loading="lazy" alt="Lecture 9, slide 22; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Changes are controlled internally through
promotion or externally via release

Promotion
An informal change to the internal development state.

Release
A formal change made visible outside the organization.

Master Directory
Central directory
of all promotions

t
mn

Programmer’s Directory
Completely under one programmer’s control

Software Repository
Externally released baselines</pre>

## Slide 23 {#slide-23}

**Software release is a rigorous, nine-step quality pipeline 1. Developers produce 2. Candidates are 3** · Extraction: ocr

<details><summary>View source slide 23</summary><img src="../../assets/slides/L09-023.webp" loading="lazy" alt="Lecture 9, slide 23; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software release is a rigorous, nine-step
quality pipeline

1. Developers produce 2. Candidates are 3. Unit tests pass, or 4, Successful baselines are
baseline candidates. continuously integrated candidate is rejected. automatically tagged.
and tested.
© 5. Application baseline
lee ele Gy ~ is produced and

passed to testing.

6. Eligible baselines
promoted to full releases
by Release Managers.

9. Final release 8. Release Candidate 7. Functionality is
is published. thoroughly tested, frozen; promoted to
validated, and bugs fixed. Release Candidate.</pre>

## Slide 24 {#slide-24}

**Software release is a rigorous, nine-step quality pipeline 1. Developers produce 2. Candidates are 3** · Extraction: ocr

<details><summary>View source slide 24</summary><img src="../../assets/slides/L09-024.webp" loading="lazy" alt="Lecture 9, slide 24; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Software release is a rigorous, nine-step
quality pipeline

1. Developers produce 2. Candidates are 3. Unit tests pass, or 4, Successful baselines are
baseline candidates. continuously integrated candidate is rejected. automatically tagged.
and tested.
© 5. Application baseline
lee ele Gy ~ is produced and

passed to testing.

6. Eligible baselines
promoted to full releases
by Release Managers.

9. Final release 8. Release Candidate 7. Functionality is
is published. thoroughly tested, frozen; promoted to
validated, and bugs fixed. Release Candidate.</pre>

## Slide 25 {#slide-25}

**= The SCM repository maintains a change set e Serves as a collection of all changes made to a baseli** · Extraction: ocr

<details><summary>View source slide 25</summary><img src="../../assets/slides/L09-025.webp" loading="lazy" alt="Lecture 9, slide 25; machine-readable transcription follows below."></details>

<pre class="slide-transcript">= The SCM repository maintains a change set

e Serves as a collection of all changes made to a baseline
configuration

¢ Used to create a specific version of the software

¢ Captures all changes to all files in the configuration along with
the reason for changes and details of who made the changes and
when

Few version control systems

7 ft’ So
©} git Tasco BS © PERFORCE
ersion everything.

Team Foundation Server</pre>

## Slide 26 {#slide-26}

**Version Control . is a set of and for the and of objects in the SCM repository = Version Control Cap** · Extraction: ocr

<details><summary>View source slide 26</summary><img src="../../assets/slides/L09-026.webp" loading="lazy" alt="Lecture 9, slide 26; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Version Control

. is a set of and for the
and of objects in the SCM
repository
= Version Control Capabilities
« AnSCM that all relevant configuration objects
° A that stores of a
configuration
« A make that the software to all
and of
the
° capability that the to
and the associated with

configuration</pre>

## Slide 27 {#slide-27}

**Understanding the precise difference between versions, variants, and releases Coen 2 1 An instance o** · Extraction: ocr

<details><summary>View source slide 27</summary><img src="../../assets/slides/L09-027.webp" loading="lazy" alt="Lecture 9, slide 27; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Understanding the precise difference between
versions, variants, and releases

Coen 2 1 An instance of a system that is

functionally different from other
instances.

&lt;branch&gt;

Codeline 2

An instance that is functionally
identical but non-functionally
different.

&lt;branch&gt;

Asystem instance distributed to
users outside the development
team.

Codeline 1</pre>

## Slide 28 {#slide-28}

**Centralized version control creates bottlenecks in large projects A Not good for a large project tha** · Extraction: ocr

<details><summary>View source slide 28</summary><img src="../../assets/slides/L09-028.webp" loading="lazy" alt="Lecture 9, slide 28; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Centralized version control creates bottlenecks
in large projects

A Not good for a large project that requires participations from many people!

Committing toa Incomplete/experimental

remote server is slow Server DB code cannot be safely

committed

Highly inconvenient to

ee awl! at Clepe caramel toe
connection is required PI

5 ; for feedback</pre>

## Slide 29 {#slide-29}

**Distributed systems empower developers with local repository control Server DB ane enabled Version 3** · Extraction: ocr

<details><summary>View source slide 29</summary><img src="../../assets/slides/L09-029.webp" loading="lazy" alt="Lecture 9, slide 29; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Distributed systems empower developers
with local repository control

Server DB ane enabled

Version 3 Version 2
Version 1
Full local
Version 2 history
Client B
Version 3
Version 1 Version 2
Seamless
Version 1 experimental

sharing</pre>

## Slide 30 {#slide-30}

**Version control models Master-only model Centralized model Integration-Manager model &quot;Dictator and L** · Extraction: native

<details><summary>View source slide 30</summary><img src="../../assets/slides/L09-030.webp" loading="lazy" alt="Lecture 9, slide 30; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Version 
control 
models
Master-only model
Centralized model
Integration-Manager model
&quot;Dictator and Lieutenants“ model
Gitflow model</pre>

## Slide 31 {#slide-31}

**Master-only and centralized workflows offer foundational collaboration Master-Only Commit ‘*) Commit** · Extraction: ocr

<details><summary>View source slide 31</summary><img src="../../assets/slides/L09-031.webp" loading="lazy" alt="Lecture 9, slide 31; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Master-only and centralized workflows
offer foundational collaboration

Master-Only

Commit
‘*) Commit Commit

Commit
Master
Features run in a dev environment similar

to production, with direct owner access
and on-the-spot changes.

Centralized

shared repository

developer developer developer

Developers act as consumers of the
central hub and must synchronize
directly with it.</pre>

## Slide 32 {#slide-32}

**Master-only and centralized workflows offer foundational collaboration Master-Only Commit ‘*) Commit** · Extraction: ocr

<details><summary>View source slide 32</summary><img src="../../assets/slides/L09-032.webp" loading="lazy" alt="Lecture 9, slide 32; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Master-only and centralized workflows
offer foundational collaboration

Master-Only

Commit
‘*) Commit Commit

Commit
Master
Features run in a dev environment similar

to production, with direct owner access
and on-the-spot changes.

Centralized

shared repository

developer developer developer

Developers act as consumers of the
central hub and must synchronize
directly with it.</pre>

## Slide 33 {#slide-33}

**Integration managers act as gatekeepers for open-source contributions 1. Maintainer pushes to public** · Extraction: ocr

<details><summary>View source slide 33</summary><img src="../../assets/slides/L09-033.webp" loading="lazy" alt="Lecture 9, slide 33; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Integration managers act as gatekeepers
for open-source contributions

1. Maintainer pushes to public
repo.

2. Contributor clones and
makes changes.

3. Contributor pushes to their
public copy.

4. Contributor emails
maintainer to pull changes.

5. Maintainer adds remote and

developer merges locally.

private 6. Maintainer pushes merged
changes to main repo.

blessed
repository

developer
public

developer
public

integration
manager

developer
private</pre>

## Slide 34 {#slide-34}

**Massive projects scale through a dictator and lieutenants hierarchy The Dictator pushes the final di** · Extraction: ocr

<details><summary>View source slide 34</summary><img src="../../assets/slides/L09-034.webp" loading="lazy" alt="Lecture 9, slide 34; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Massive projects scale through a dictator and
lieutenants hierarchy

The Dictator pushes the final
dictator master branch to the reference
repository.

The Dictator merges lieutenants’
master branches.

lieutenant lieutenant
Lieutenants merge topic
branches into their master
branch.

developer developer developer

public public public Devs work on topic branches.</pre>

## Slide 35 {#slide-35}

**Gitflow provides a standardized, parallel branching strategy Master: The live Release: The productio** · Extraction: ocr

<details><summary>View source slide 35</summary><img src="../../assets/slides/L09-035.webp" loading="lazy" alt="Lecture 9, slide 35; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Gitflow provides a standardized,
parallel branching strategy

Master: The live Release: The

production code. transition branch
created from
Develop to prep for
Master merge.

Feature
Hot Fix: Urgent, branches evelop: The latest
direct patches changes destined
applied to live for the next release.

production code.

Master Hot Fix Release Develop</pre>

## Slide 36 {#slide-36}

**© Basic Git Concepts Key concepts Repository A storage space for your code and history. Commit A sna** · Extraction: ocr

<details><summary>View source slide 36</summary><img src="../../assets/slides/L09-036.webp" loading="lazy" alt="Lecture 9, slide 36; machine-readable transcription follows below."></details>

<pre class="slide-transcript">© Basic Git Concepts

Key concepts

Repository
A storage space for your code and history.

Commit
A snapshot of your changes in the repository.

Branch
A separate line of development for new features.

Merge
Combining changes from different branches.

Clone
Creating a copy of a repository on your local machine

Pull
Fetching changes from a remote repository.

Example workflow

Cloning a repository

it clone
Bs to your local machine

&#91;A&#93; git add Adding changes to
= | staging area

@ git commit Saving a snapshot
of your changes

Example workflow

D gitclone Cloning a repository
to your local machine
&#91;=A git add = Adding changes
to the staging area

&amp; GEST OMEN Pushing your changes
to the remote repository</pre>

## Slide 37 {#slide-37}

**. }} Continuous Integration &gt; foXo) Vay Automated Push code Automated Review and approve AY build an** · Extraction: ocr

<details><summary>View source slide 37</summary><img src="../../assets/slides/L09-037.webp" loading="lazy" alt="Lecture 9, slide 37; machine-readable transcription follows below."></details>

<pre class="slide-transcript">.

}}

Continuous Integration

&gt;
foXo)

Vay
Automated Push code Automated Review and approve AY
build and test fixes build and test { C .. )
Se
Push code changes Seg
: % © ro) eee © © Continuous Deployment
f Automated
| ©O-O- O-O-OC-O build, test, deploy
Create | a

new branch
| Deploy Review App sw Merge

@ eo

O-O-O&#x27;O_

Outline b

Deploy t ducti re
6 Create new branch &gt; © Pushcode @Q git add © git commit eploy to production I</pre>

## Slide 38 {#slide-38}

**Code Development | om &lt;/&gt; Continuous Integration &gt; 4) Build triggers Cl performs Builds post trigger** · Extraction: ocr

<details><summary>View source slide 38</summary><img src="../../assets/slides/L09-038.webp" loading="lazy" alt="Lecture 9, slide 38; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Code Development

| om

&lt;/&gt;

Continuous Integration

&gt; 4) Build triggers

Cl performs Builds
post trigger

Code pushed |_» 3)
to GitHub

. Git- Repository
(SCM)

2&#93; Static Code

Analysis

Static Code
Analysis

@ Bake and publish

5 Perform build tests

- = 8) Bake triggers |}
Testing

6) Store builds

Continuous Deployment

t—&gt; —

Spinnaker |

Deployment
testing

|

&gt; OpsMx

Continuous
deployment

C=)

eS

Staging /
Test

Artifactory Storage
Management

Production

‘© Cloud Infra

Deployment
Strategy

Cluster

y</pre>

## Slide 39 {#slide-39}

**Configuration audits ensure quality and compliance before shipping Has a formal technical review ass** · Extraction: ocr

<details><summary>View source slide 39</summary><img src="../../assets/slides/L09-039.webp" loading="lazy" alt="Lecture 9, slide 39; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Configuration audits ensure quality and
compliance before shipping

Has a formal technical review assessed
correctness?

Have software engineering standards
been applied?

Are changes highlighted, documented, and
attributed to an author?

Have SCM reporting procedures been
followed?

Are all related Software Configuration Items
(SCIs) properly updated?

Are the correct SCIs incorporated into the
build?

Is all documentation up-to-date and
consistent?</pre>

## Slide 40 {#slide-40}

**li C4 NX IEEE 828 Public Standard for \ SCM Plans A SCM combines rigorous procedures with modern sof** · Extraction: ocr

<details><summary>View source slide 40</summary><img src="../../assets/slides/L09-040.webp" loading="lazy" alt="Lecture 9, slide 40; machine-readable transcription follows below."></details>

<pre class="slide-transcript">li C4 NX
IEEE 828
Public Standard for
\ SCM Plans A

SCM combines rigorous procedures with modern software tools to
fundamentally de-risk the software development lifecycle.</pre>

## Slide 41 {#slide-41}

**Conformance to the IEEE Std. 828 • Presentation format &amp; Minimum information • A separate document o** · Extraction: native

<details><summary>View source slide 41</summary><img src="../../assets/slides/L09-041.webp" loading="lazy" alt="Lecture 9, slide 41; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Conformance 
to the IEEE 
Std. 828
• Presentation format &amp; Minimum information
• A separate document or a section titled 
“Software Configuration Management Plan”.
• 6 Sections: Introduction, Management, Activities, 
Schedules, Resources and Plan Maintenance
• Consistency Criteria:
• All activities defined in the SCMP are assigned to 
an organizational unit or person and associated 
with required resources.
• All Configuration items have defined processes for 
baseline establishment and change control
• If the above criteria are met, the SCMP can include 
the following sentence:
“This SCMP conforms with the 
requirements of IEEE Std 828-1990.”</pre>

## Slide 42 {#slide-42}

**Benefits of configuration management • Reduced risk of outages and security breaches • Cost reductio** · Extraction: native

<details><summary>View source slide 42</summary><img src="../../assets/slides/L09-042.webp" loading="lazy" alt="Lecture 9, slide 42; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Benefits 
of configuration 
management
• Reduced risk of outages and 
security breaches 
• Cost reduction 
• Improved experience 
• Strict control of processes 
• Greater agility and faster problem 
resolution
• Efficient change management
• Quicker restoration of service
• Better release management</pre>

## Slide 43 {#slide-43}

**Dangers if configuration management is not used • Increase in manual effort (months) • Failed implem** · Extraction: native

<details><summary>View source slide 43</summary><img src="../../assets/slides/L09-043.webp" loading="lazy" alt="Lecture 9, slide 43; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Dangers if 
configuration 
management 
is not used
• Increase in manual effort (months) 
• Failed implementations 
• Lost productivity 
• Unexpected outages 
• Helps to stop fire fighting</pre>

## Slide 44 {#slide-44}

**Educational videos Configuration Management vs Change Management PMP https://www.youtube.com/watch?v** · Extraction: native

<details><summary>View source slide 44</summary><img src="../../assets/slides/L09-044.webp" loading="lazy" alt="Lecture 9, slide 44; machine-readable transcription follows below."></details>

<pre class="slide-transcript">Educational 
videos
Configuration Management vs Change 
Management PMP
https://www.youtube.com/watch?v=v5S4z0yAa2U
Overview of configuration management
https://www.youtube.com/watch?v=RVIgXcrSA2A</pre>

