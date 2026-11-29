Week 7, Session 1 Construction Activities

- ![](<../Photos/Pasted image 20251112172908.png>)
- The width of the bars tell us the scope of influence so for example
- Problem definition has the largest scope of influence
	- Hence the little definition talking about the consequences of doing it badly as you waste a lot of time solving the wrong problem
	- The pyramid represents the scope of influence and logical order but not temporal order so timing of events
- Construction sits in the middle of it so after defining the problem and we have the requirements then some sort of design.
- Then we we do the construction activities which we get into

#### Problem definition
![](<../Photos/Pasted image 20251112173714.png>)
- A release is
	- The successful product that is a reasonable superset of mini wc for this example
- After this we want some specifications after the problem definition
	- These will be more formal
	- Such as saying it has to be equivalent to the Berkely derived wc
	- Or week 3 mini wc spec
	- Specs are all slightly different and specify how your program should behave in its own way
- These are not all equivalent
	- Do you have tests that are true for one of those specifications and maybe false for all the others?
- To say that after creating your program and say it meets this specification
	- This is saying my release of wc functionally equivalent to the one on MACOS or linux so on
	- This brings us onto program equivalence


#### Program equivalence
- What do we mean by two programs/systems being equivalent?
	- Source code equivalent (before compilation)
		- One implemented in C and another implemented in Java and they use the same things
	- Translation Equivalent (after compilation)
	- All behaviour equivalent
		- Programs produce the same output for all possible inputs. They behave identically in every scenario
	- Functionally equivalent
		- Programs produce the same outputs for the inputs that matter in practice. They fulfill the same specification even if they may differ on edge cases or invalid inputs
- #### In general
	- Two programs are equivalent in some way X if we cant distinguish them in the way of X
	- Say program A and program B are equivalent
	- We replace A with B
		- We do not notice
		- or maybe we dont notice because we were not looking at some quality 
#### Functional Equivalence
- Input and output behaviour is the same for the two programs  so they implement exactly the same functionality
- When we talk about functionality we mean input-output behaviour
- Internal structure does not matter - so think of it like a black box
	- We do not care about the language used for example or algorithms used
- There can be behaviour differences
	- Performance

- #### What is classed as Functionality
	- I touch on this above but this is not necessarily all behaviour it is the required behaviour of that system
	- Non functional behaviour is still required
		- This refers to aspects of how the system operates that are not about what it does but how well it does it
	- Hence functionality is a subset of all behaviour
	- *The functionality of a software system is the behaviour that performs some user task*


#### Functional Equivalence (revisited)
- Two programs are functionally equivalent if they implement exactly the same functionality
- The functionality of a software system is the behaviour that performs some user task
- Functionality may be changing, misunderstood or unknown
- The set of functionality equivalent programs will depends on the functionality parameter
	- What counts as equivalent depends on your definition of functionality

#### Example
- ![](<../Photos/Pasted image 20251112175945.png>)
- We have readability issues and maintability issues 
- Just because they are functionality equivalent does not mean its good

#### Formalise it more
- Given a set of required functionalities F, and two systems {S1, S2}
- S1 is functionality equivalent to S2 with regards to F
	- If S1 and S2 enact F
- If they are behaviourally equivalent, then there are functionally equivalent 

#### Sufficiently Equivalent
- ![](<../Photos/Pasted image 20251112180623.png>)
- ### **Given:**
	- **F** = the required functionalities (what the system should do)
	- **S1, S2** = two different systems/programs
	- **F1** = functionalities that S1 actually implements
	- **F2** = functionalities that S2 actually implements
- **"S1 enacts F1, S2 enacts F2"**
	- S1 implements functionality set F1
	- S2 implements functionality set F2
- However the two systems do not implement exactly the same functionalities they might do things differently or have different features
- - Despite F1 ≠ F2, S1 is "good enough" compared to S2
- **With respect to (wrt) F** - the required functionalities
- What I am saying is that both systems cover the required functionalities F adequately
- Enough is a parameter based on personal judgement

- Functional equivalence is important in this construction phase


![](<../Photos/Pasted image 20251112181350.png>)
- Verify and validate covered before in all the different stages

#### It is not linear
- We can see here how we can advacne and go back

	- ![](<../Photos/Pasted image 20251112181450.png>)
- b-model extension of waterfall model
	- ![](<../Photos/Pasted image 20251112181551.png>)

#### Activities of Construction
- 1. Construction -> this is just yes creating new code so implementing a new feature
- 2. Debugging -> Creating new code to replace old non functional code
- 3. Refactor -> We want our refactored code to be functionally equivalent. The golf example the two code examples are refactored versions
- 4. Optimizations -> improvements on scalability and performance


#### Define in terms of equivalence and qualities
- We want to define our construction activities in the term of equivalence and qualities for example
- #### Construction
	- A transformation to a new system S' with altered (usually added) functionality
- #### Debugging
	- A transformation to a new system S' with repaired functionality
		- We could regard S' as a sufficiently functionally equivalent system
- #### Refactoring
	- A transformation to a sufficiently functionally equivalent system S' with some improved internal quality
- #### Optimization
	- A transformation to a sufficiently functionally equivalent system S; with some improved efficiency
- In practice these often happen in mixed ways and at the same time but conceptually we can distinguish them

![](<../Photos/Pasted image 20251112182825.png>)
Here we trace through the program and we get on off by one error at the line where it says lines += 1
We then need to do some debugging 
This is arguably not a change in functionality though definitely a change in behaviour


![](<../Photos/Pasted image 20251112183027.png>)
- We added a new path and some new components and changed the trace
- However the happy path is essentially the same
- The definitions are not crisp some may or may not call it refactoring


#### We could define construction in terms of test
- ![](<../Photos/Pasted image 20251112183200.png>)
- When looking a refactoring and optimization these differ in the sense refactoring looks at make the code cleaner more maintainable better organised
- It is not about performance while optimizations are

- ![](<../Photos/Pasted image 20251112183620.png>)


## A survey of software refactoring 
- #### Introduction
	- - Software must evolve to meet new requirements
	- Evolution → increased complexity → drift from original design → lower quality
	- **Most development cost = maintenance** [
	- Better tools don't help - just enable more features in same time → more complexity 
	- **Spiral of complexity** needs intervention
	- #### Refactoring OO specific
		- - Object-oriented variant of restructuring
		- Change OO system **without altering external behaviour**
		- **Improve internal structure**
		- **Key technique:** Redistribute classes, variables, methods across class hierarchy
		- **Purpose:** Facilitate future adaptations/extensions
	- Quick table
		- ![](<../Photos/Pasted image 20251112194111.png>)
- #### Section 2 example
	- ![](<../Photos/Pasted image 20251112194558.png>)
	- Functionality is scattered across all subclasses
	- To add a new feature we must modify all subclasses
	- Solution
		- ![](<../Photos/Pasted image 20251112194703.png>)
		- Created Visitor class hierarchy grouping all helpers (common interface)
		- add visit methods to interface
		- Add accept into each subclass
		- We moved implementations ABCXYZ into visitor subclasses
- #### Refactoring Activities
	- Six core refactoring activities
		- - **Identify** where to refactor
		- **Determine** which refactorings to apply
		- **Guarantee** behaviour preservation
		- **Apply** the refactoring
		- **Assess** effect on quality/process
		- **Maintain** consistency with other artifacts
	- #### First one
		- Different approaches like using tools that detect program invariants and require test suite execution
		- Bad smells
			- Structures that suggest (sometimes scream for) refactoring
			- Most widespread approach
		- First and second are merged
	- #### third one
		- Refactoring must not alter behaviour by definition
		- SO same inputs same outputs after
		- Precise definition of behaviour rarely provided or impractical to check
			- Different domains care about different aspects
				- Real time -> execution time
				- Embedded -> Memory constraints, power consumption
		- Can be acheived with a rigorous test suite so all pass after refactoring is good evidence but some refactorings but some refactorings invalidate tests even without behaviour change
	- #### Fourth one
		- Assessing affect on quality so refactorings classified by which quality attributes they affect
		- Grouped as 
			- **External:** Robustness, extensibility, reusability, performance
			- **Internal:** Size, complexity, coupling, cohesion
	- #### fifth one
		- - Software = many artifacts (requirements, architecture, design, code, docs, tests)
		- Refactoring one → must maintain consistency with others

#### Types of Software Artifacts
- IDES limit support for refactoring to the source code only refactoring can be applied to any type of software artifacts
- Like design models database schemas software architectures software requirements so on


- #### Programs are a type
	- support for refactoring and restructuring has been provided in a variety of different languages
	- Programs not writeen in OOP are more difficult to restructure because data flow and control flow are interwoven
	- The more complex a language the more difficult to automate the refactoring process
- #### Designs are a type
	- An example is UML models could be refactored
	- SO refactoring of class diagrams and activity diagrams
- #### Software requirements
	- Applied at the level of requirements specifications

## Magic is not real
- I havent made any notes on this. It feels more like a personal reading

#### POSIX spec for wc
- Count newlines, words, and bytes in files → output to stdou
- word -> Non-zero-length string delimited by white space
- ![](<../Photos/Pasted image 20251112203757.png>)
- Operands -> file: Input file pathname otherwise Use stdin
- ## **Key Distinctions**
	###### **`-c` vs `-m`:**

- **`-c` (bytes):** Raw byte count (historical, called "character" but counts bytes)
- **`-m` (characters):** Actual character count (multibyte-aware, for internationalization)
- Example: "café" = 5 characters, but 6 bytes in UTF-8 (é = 2 bytes)
- Exit status
	- - **0:** Success
	- **>0:** Error

#### Functionality to do with wc
- We talk about developing a wc -> a project assignment where we must choose our scope and justify it
- There is no single correct version we must choose a functionalit cluster and justify why it fits
	- #### Clusters to do with wc
		- 1. **Mini-wc:** No flags, only counts all (`-wlc`), single file - simplest
		1. **Simple-wc:** `-wlcL` flags, multi-file - easy POSIX compatibility
		2. **POSIX+:** `-wlcmL` flags, multi-file - `-m` (multibyte chars) is tricky
		3. **BSD functionality:** BSD-specific features
		4. **GNU coreutils:** GNU-specific features
		5. **Union:** All variants + configuration options
		
		**Plus:** Different output formatting styles (POSIX ≠ GNU string output)
- #### Some trade offs
	- Minimal functionality
		- Smallest scope so must compensate with extraodinary quality
			- Near perfect correctness
			- Performance matching exisiting implementations
			- Very convincing evidence
	- Maximal functionality -GNU
		- Broad scope


#### Lecture 2
- Refactoring and Debugging
- ![](<../Photos/Pasted image 20251115183712.png>)
- In this session we are going to be looking on debugging and refactoring

- #### Revisiting definitions
	- We can define the four activities of Construction under two lights either quality based or Test based
	- Looking more closely at debugging and refactoring under these two
	- #### Quality based
		- Given a software system S
			- Debugging 
				- A transformation to a new system S' with repaired functionality
					- We could regard S' as a sufficiently functionally equivalent system
			- Refactoring
				- A transformation to a sufficiently functionally equivalent system S' with some improved internal quality
			- So the difference between them here is functionality vs internal quality
	- #### Test based
		- Given a software system S and a transformation S' the transformation is a 
			- Debugging
				- If S' passes a functionality test it would have failed before
			- Refactoring
				- If no functionality test result is different for S or S'
- #### More on Debugging
	- According to Wikipedia
		- A software bug is a design defect in computer software
- #### What is a defect?
	- A defect in a software system is where the level of a particular quality is not sufficient or not acceptable
	- Quality levels need to be elicited and negotiated
		- All parties must agree on
			- What the quality level thresholds are
			- Their operational definition
			- their significance
		- Whether something is (is not) a defect can often be undecided until quite late in the game
- #### How do we avoid these defects?
	- #### Good Quality Assurance Can help!
		- Defect avoidance or prevention
			- Requirement negotiation
			- Ensure you understand the problem specification
			- Design choices
			- Tech choices
		- How do we make sure we have robust requirement negotiation
		- How are we going to make sure we understand the problem specification
		- When customers do not understand their own 
		- Its a changing game -> the first set of requirements and problem specification will change
		- Defect Detection and Rectification
			- If a defect exists:
				- Find it 
				- Fix it
	- #### Points of Quality Assurance
		- Defect prevention
			- Care for design, code reviews
		- Defect appraisal
			- Process of detecting and evaluating defects in a product
			- Detection
			- Triaging
				- Assessing the severity of it
		- Internal rectification
			- Fix mitigate before shipping
		- External rectification
			- Cope with it after shipping
			- Maybe through a patch or security update

- #### Efficiency of Defect Detection Techniques
	- ![](<../Photos/Pasted image 20251115190901.png>)
	- Unit tests has quite a large range
- ![](<../Photos/Pasted image 20251115191039.png>)
- You can do all the checking you looking of the code and passing all the tests but until you have actually used it you will not get an appreciation for all the bugs
- You need to be able to trigger the bugs and you can only do that from using the software
- If you understand the software well then you will know how to break it 

- #### What is debugging?
	- Debugging is the modification of code to remove or mitigate correctness defects
	- we do not consider missing functionality as a defect
	- Debugging only starts after a bug has been detected
		- Ie through a testing report or bug report
	- Mitigation is allowed
		- Not properly fixing the bug, but enough so that it is less damaging
	- It must involve code modification
		- True debugging requires modifying the code
		- Workarounds that do not change the code like telling the users to avoid certain input do not count
- #### Debug process
	- ![](<../Photos/Pasted image 20251115191945.png>)
	- We go through these in more detail
- #### Indication
	- An indication of a defect is a tangible record of a behaviour that is contrary to the functional spec in a designated situation
	- Saying what the expected behaviour is
	- These can often be vague 
	- Comes via bug reports on issue trackers or from failed tests
- #### Stabilise
	- You create the setting where it will occur every single time 
	- Bugs are very often situation dependent
		- Precise input, precise state
		- Action sequence
		- Operation duration
	- Stabilised Bugs are
		- Reliably repeatable
	- If you can reliable repeat this bug you cant reliably test the fix
	- You add a new test your test suite which exposes the buggy behaviour you want this test to fail
- #### Isolate
	- Pinpoint where the bug is
	- Bugs are often very local
		- Single routine
		- Single class
	- Useful techniques can be
		- Break points
		- Print statements
		- Binary Search
		- Rubber ducking
		- Debugger
- #### When is a defect isolated?
	- A defect is isolated when you have identified the minimum subsystem necessary to exhibit the defect for a trigger input and situation
- #### Explain
	- You need to develop an understanding of the codebase and its behaviour - Explain why the bug is occrruing
	- Develop a theory
	- Manipulate the bug
		- Can you trigger or avoid it
		- Produce variants of the bug
		- Can you predict its behaviour
- #### Repair
	- Modify the code so that the defect is eliminated
- ### Test
	- ![](<../Photos/Pasted image 20251115193401.png>)
	- Post fix checks
		- Regression testing to make sure fixing this bug has not opened up other wounds
		- Masked bugs -> Your fix accidentally hid other bugs
		- Nearby bugs Your fix revealed related bugs through unusual patterns
			- Have a look for parts of the code that may be vunerable to the same bug
- #### Check for similar bugs
	- Bugs come in families
	- Similar mistakes could have been made
		- You did it once, maybe you did it twice?
		- Maybe there was a persistent misunderstanding
	- Clustered mistakes
		- Some bugs are hidden (a crash can conceal a lot)
	- A bug is a predictor of more bugs!

- #### Bug Report to WONTFIX
	- Sometimes a fix is not going to happen
		- Bug is too small (spelling mistake)
		- Its insignificant
		- Ambiguous
		- Or maybe even too big
		- Or would change too much behaviour that people rely on
			- ![](<../Photos/Pasted image 20251115194055.png>)
		- Or the bug is too hard
- #### A bug or A feature?
	- Sometimes the line between the bug or feature can become blurry
	- Even crashing code path can be a feature -> important
	- Contention (conflict) on this can arise when stakes are high
		- When defect remediation is expensive teams debate whether something is 
			- A defect that needs fixing
			- A feature that needs redefining/documenting

## Refactoring
- Refactoring is a transformation of code int sufficiently functionally equivalent code that has better internal properties
- User observable and desirable behaviour is preserved up to a point
- #### Example
	- ![](<../Photos/Pasted image 20251115194620.png>)
	- A monolithic script here is just one single block of code that does everything in one place 
	- This has low testability
	- As the picture suggests separate into focused functions
	- Or another example is a program with hard coded values -> good to get going but not flexible
- #### Code Smells
	- A **"code smell"** is a surface-level indicator that hints at a deeper underlying problem in your code. It's not necessarily a bug, but a warning sign that something might need refactoring
	- #### Common signs
		- Duplicated code
		- Routine too long
		- Loop too long or deeply nested
		- Routines with poor names
		- Comments used to explain difficult code
			- If you need extensive commends the code itself should be written more clearly
		- Contains code that seems like it might be needed someday
- #### What refactoring is not!
	- Code creation
		- No new functionality is added
		- But refactoring may enable new functionality
	- Bug fixing
		- It may reveal bugs
	- Performance tuning
	- Design changes/ Rearchitecting

- #### Refactoring Preconditions
	- You must have your tests ready
		- You need no change in behaviour so run before then after
	- For simple refactoring use a tool
	- For complex refactoring -> have a plan and do not forget to test

- #### Conclusion on this
	- Debugging -> improved functional quality
	- refactoring -> improves internal quality -> often testability
	- But both can negatively effect other qualities
		- A debugging might hurt performance or introduce a different bug
		- A refactoring often hurt performance but might also introduce bugs,


#### The stuff to do with making claims 
- We are trying to make a good claim
- Provide evidence for that claim
- How that claim relates to external qualities of software
- How to avoid overclaiming
- How to present confidence levels and evidence clearly


#### What is a claim?
- What your system does?
- How well it dos it
- How it behaves
- or how the development process went
- A good claim
	- Be specific
	- be falsifiable (someone could test it and maybe prove you wrong)
	- Match the evidence you actually have
- - “My wc.py works perfectly.” → Too vague, certainly false, easy to disprove
- “My wc.py is exactly identical to GNU wc.” → Massive overclaim, requires thousands of test
- #### Good claims
	- - “My wc.py handles the `-l` flag correctly for ASCII text files.”
	- “My tests cover 95% of the code.”
	- “I kept within my initial time budget by around 1 hour
- #### What is evidence?
	- tests
	- code coverage reports
	- comparison with GNU wc
	- test cases you ran
	- commit history
	- notes or small write ups
	- Strong cliams need strong evidence and small claims need small evidence
	- If someone can falsify your claim in a few minutes you overclaimed
- #### For the question in practice essay
	- - **Correctness** → Does it do what the spec says?
	- **Functionality** → Does it provide the required behaviours?
	- **Reliability** → Does it work consistently under valid conditions?
	- **Usability** → Is it easy to use or understand? 
	- **Security** → Does it handle data safely?

- #### Model answer
	- My implementation of wc.py correctly handles -l flag for a single file under normal ASCII assumptions 
	- Specifically when invoked with -l filename the program produces a line count that is functionally equivalent to the GNU wc-l output for the same file. This claim only applies to single files and only to files encoded in ASCII or UTF-8 without multibyte line ending anomalies
	- Evidence
			- Claim is upported primarily through system level testing since the correctness of flag behavuour is an external behaviour of the system I built a test suite consisting of files with varied line strucutres
				- - **Empty files**, to verify correct handling of edge cases.
    
		- **Single-line files**, to ensure that trailing newline behaviour matches expected semantics.
    
		- **Files with multiple consecutive newline characters**, to test whether blank lines are counted accurately.
		- To measure correctness, each test case compared the output of my `wc.py -l` to the output of **GNU wc**.
		- Additionally I used regression testing to conifrm that introducing -l did not break previously owkring behaviours This strengthens confudence that the implementation preserves the expected functional behaviour of the program beyond passing new test cases
		- Because execution paths for the `-l` flag are simple, structural test coverage (branch or condition coverage) is less informative. Instead, **input coverage** is the most relevant measure of evidence, ensuring that a wide variety of realistic and boundary inputs were exercised
	