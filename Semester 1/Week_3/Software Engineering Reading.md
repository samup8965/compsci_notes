- ### The main problem
	- People use verification and validation interchangeably without context which creates massive confusion. The terms are ambiguous on their own.
- #### Key insight
	- Both terms need a modifier (a word in front) to be clear so without specifying the verification of WHAT or the of WHAT you dont know what they are talking about
- #### Some examples of confusion
	- **"IV&V"** is a mess because:
		- Does 'I' mean **Independent** or **Integration**?
		- Which comes first - validation or verification?
- #### General meaning so far
	- Verification is checking that what you built meets the requirements that drove its development
	- Validation = checking that the outcome actually addresses stakeholders need so does it do what its supposed to do

- #### Some common definitions
	- #### IEEE-1012 (The Major Standard)
		- Verification is evaluating whether products of a given phase satisfy the conditions imposed at the start of that phase
	- #### Verification 2012 - expanded
		- So same as 1984
		- Plus providing objective evidence that system/software/hardware conform to requirements (correctness, completenessm consistency, accuracy) throughout all cycle activites
	- #### Validation 1984
		- Evaluating during/at end of development whether it satisfies **specified requirements**
	- #### Validation 2012
		- Same as 1984
		- (B) Plus: providing evidence that products satisfy requirements AND "solve the right problem" (correct physical laws, business rules, system assumptions) AND satisfy **intended use and user needs**
	- #### ISO/IEC 15288 (International Standard)
		- **Verification:**
			- Confirmation through objective evidence that **specified requirements have been fulfilled**
			- Compares a product against **required characteristics** for that product
		- - Confirmation that requirements for a **specific intended use** have been fulfilled
		- Ensuring the system can accomplish its **intended use, goals, and objectives**
	- #### INCOSE SE HANDBOOK
		- **Verification:** "Ensures you built the system **right**"
		- **Validation:** "Ensures you built the **right system**"
	- ## **ISO/IEC/IEEE 29148 (Requirements-Specific)**
		**Requirements Verification:**
		
		- Confirming requirements are **well-formed** (have characteristics of good requirements)
		
		**Requirements Validation:**
		
		- Confirming requirements define the **right system as intended by stakeholders**
- ## Some literature Definitions
	- Boehm (1984) - The famous One:
		- Verification: "Am I building the product **right**?"
		- Validation: Am I building the right product
	- Davis (1993)
		- Verification: Formal checking designs, code, test plans against **requirements**
		- Validation: Checking if each stage has correct relationship to **previous stage**
	-  Grady (1997) - Controversial Take
		- Disagrees with the right system built definition
		- He said validation = conforming right system is going to be built so not already built
		- All post design work = verification of requirements compliance
	- **Dzida & Freitag (1998) - Simplest:**
		- Verification = **correctness**
		- Validation = **appropriateness**
- ### Key patterns
	- **Verification** consistently relates to: correctness, meeting specified requirements, building it "right"
	- **Validation** consistently relates to: appropriateness, meeting stakeholder needs/intended use, building the "right" thing

- ### Key diagrams and what they mean 
	- ![](<../Photos/Pasted image 20251018181801.png>)
	- We see overall validation and verification as a continuous cycle
	- Customer expectations drive everything
	- - **Requirements process** → creates **Specification**
	- **Development** → creates **Lower-level Specification**
	- **Development** → creates **Product**
	- #### Key insights:
		- Verification are small arcs that happen at each step
			- Specification verified against requirements
			- Lower level spec verified against specification
			- Product verified against lower level spec
		- Validation big arc over the top spans the from customer expectations all the way to the final product
	- #### What does this illustrate
		- Verification is step-by-step checking you're building things right. Validation is the overarching check that the final product meets the original customer expectations (the "right" thing).
	- #### The second figure
		- We see that verification happens at every level and its incremental
	- #### Overall
		- - **Verification** is continuous and hierarchical (happening at every level, every step)
		- **Validation** is the end-to-end check against original customer expectations
		- This explains why the context matters so much as verification could mean verifying requirements, design subsystems or the final product
- #### CMMI (Capability Maturity Model Integration) - New angle
	- Emphasizes that verifiaction is inherently incremental so it happens throughout development
	- Validation should happen early (Concept/ exploration phases) and incrementally throughout lifecycle
	- Important new detail
		- Often the end users and other relevant stakeholders are involved in validation
		- States validation and verification often run **concurrently** and can use the same environment
- #### PMIs Requirement Management
	- A practice guide so they refer specifically to requirement verification and requirement validation
		- Requirement verification
			- he process of reviewing requirements to ensure the requirements are constructed properly and are error free
		- Requirement Validation
			- the process used to evaluate that all requirements accurately reflect the intent of the stakeholder, thereby ensuring requirements meet stakeholder expectations.”
- #### Actual definitions based on Context
	- ![](<../Photos/Pasted image 20251018183348.png>)
	- **The Verification arrows 
		- Check each artifact against its **organizational guidelines**
		- "Are the requirements well-formed?"
		- "Are we building the right way?"
		- "Did we follow our standards?"
	- **The Validation arcs (blue, curved up):**
		- **Small arc:** "Are we building the right thing?" (Requirements ← → Design)
		- **Medium arc:** "Are we building the right thing?" (Requirements ← → System)
		- **Large arc:** Validation "meet stakeholder needs" (Stakeholder expectations → System)
- #### Context Specific Definitions
	- They're saying you must specify which context
		- - **Requirement verification**
		- **Requirement validation**
		- **Design verification**
		- **Design validation**
		- **System verification**
		- **System validation**
- #### Requirement Verification and Validation Defined
	- Requirement Verification = Form/Structure Check
		- Is the requirement worded or strucutred correctly
	- What am I checking?
		- Does it follow the organizations standards guidelines rules and checklists
		- Does it have the characterisitics of a well formed requirement
	- Requirement Validation = Context/Meaning Check
		- "Does the requirement set **clearly and correctly communicate stakeholder expectations and needs**?
			- - Is this an **agreed-to transformation** of stakeholder needs?
			- Does it communicate in language **developers understand**?
			- Are we doing the **right things**?
			- Are we building the **right thing**?
		- #### Example
			- Stakeholder says: "I need to process customer orders quickly during peak shopping season"
				- You write: "The system shall display error messages in red font within 100ms"
				- ✅ This might be **verified** (well-formed requirement)
				- ❌ But it's NOT **validated** - it doesn't address the actual stakeholder need about processing orders!
		- #### Simple terms
			- Think of writing an essay:
			- **Verification** = checking grammar, spelling, follows the style guide (MLA format, etc.)
			- **Validation** = checking that your essay actually answers the question the professor asked
			
			You can have a perfectly written essay (verified) that answers the wrong question (not validated)!
- ### Design Verification and Validation defined
	- **Starting point:** Baselined requirements set → transformed into design
	- #### Design Verification has two aspects
		- Aspect 1 is Internal design quality
			- Did we follow our organizations guidelines for doing this design correctly?
			- Checking
				- Best practices followed?
				- Goldren rules applied?
		- Aspect 2: Requirements Traceability
			- Question: DOes the design clearly and correctly represent the requirement set?
				- Is the design an agreed to transformation of requirements
				- DOes it clearly implement those requirements correctly
	- #### Design validation
		- Will the design result in a system that meets its intended purpose in its operational environment?"
			- - Will it meet **stakeholder expectations and needs**?
			- How well does the design meet the **intent** of requirements (not just the letter)?
			- "Do we have the **right design**?"
			- "Are we doing the **right things**?"
			- Will this actually work when we build it?
	- #### Pushback Scenarios
		- **What happens during gate reviews:**

		- Design team discovers requirements that are:
		    - Difficult to meet
		    - Not feasible (cost, schedule, technology constraints)

		**Result:** Proposed changes to requirements → submitted to configuration control authority

		**Ripple effect:**
		
		1. Requirements need to change
		2. **Stakeholder expectations/needs** may need re-examination
		3. Could trigger a **scope change**
		
		**This is huge!** It shows validation can force you to go **backwards** in the process.

### Systems Verification and Validation Defined
- The key difference here is that this is now formal with legal implications
- #### System verification
	- ### **Aspect 1: Requirements Compliance**

		**Question:** "Does the built/coded system clearly represent the requirements that drove the design?"
		
		**What you're doing:**
		- **Proving** (legally) the system meets baselined requirements
		- Baselined requirements = **type of contract** (legally binding!)
		- "Did we build the thing **right**?"
		- These are done through testing demonstration 
	- ### **Aspect 2: Process Compliance**
		**Question:** "Did the build/code team follow the organization's guidelines for manufacturing and coding?"
		**Checking:**
		- Manufacturing processes followed?
		- Coding standards met?
		- Workmanship/quality control standards?
- #### System Validation
	- **Question:** "Does the designed, built, and verified system meet its intended purpose in its operational environment?"
		**What you're doing:**
		- **Proving** (legally) the system meets stakeholder expectations/needs
		- Baselined stakeholder needs = **part of contract** (legally binding!)
		- Occurs **AFTER system verification** (important sequence!)
		- "Did we build the **right thing**?"
		**Focus:** The completed system in its **operational environment**
- #### The new legal and Contractual View
	**System Verification:**
	
	- Formal SE process
	- **Legal aspect** - developer proving requirements are met
	- Baselined requirements = **contract** (legally binding)
	
	**System Validation:**
	
	- Formal SE process
	- **Legal aspect** - developer proving stakeholder needs are met
	- Baselined stakeholder needs = **contract** (legally binding)
- #### Simple terms
	- Systems verification We can prove in court that we built exactly what the contract (requirements) said
	- Systems validation = We can prove in that that what we built actually solves your problem (stakeholder needs)

### The V model
- ![](<../Photos/Pasted image 20251018190327.png>)
- ### **LEFT SIDE (Top-Down Decomposition):**

	Going DOWN and to the right - breaking things into smaller pieces:
	
	1. **Concept/Stakeholder Needs** (top left)
	2. ↓ Transform into **System Requirements** (baseline via requirements V&V)
	3. ↓ Design into **System Architecture** → defines subsystems (baseline via design V&V)
	4. ↓ For EACH subsystem, repeat:
	    - Define **Subsystem Requirements** (baseline via requirements V&V)
	    - Design **Subsystem Architecture** → defines units/components (baseline via design V&V)
	5. ↓ Keep repeating until you reach **Unit/Component Requirements**
	6. ↓ Eventually: **buy, build, code, or reuse decision**

- ### **RIGHT SIDE (Bottom-Up Integration):**
	Going UP and to the right - building and integrating pieces back together:
	
	1. **Unit/Component Verification & Validation** (bottom)
	2. ↑ Integrate units/components → **Subsystem Integration**
	3. ↑ **Subsystem Verification & Validation**
	4. ↑ Integrate subsystems → **System Integration**
	5. ↑ **System Verification** (prove requirements met)
	6. ↑ **System Validation** (prove stakeholder needs met - acceptance/operational evaluation)
	7. ↑ Customer evaluation → **Acceptance** → Transfer ownership (top right)
#### Key Concepts here
- - The process **repeats at every level** (system → subsystem → component)
- Each level has its own V&V activities
- It's not just one V - it's **nested Vs**
- IV and V - means system integration system verification and system validation

#### Verification methods
- Test
- Demonstration
- Inspection/Observation
- Analyss (models simulations)


### **How many definitions do the authors propose?**

**SIX main definitions** (3 pairs):

1. **Requirement Verification** - requirements well-formed per guidelines?
2. **Requirement Validation** - requirements reflect stakeholder needs?
3. **Design Verification** - design follows guidelines AND implements requirements correctly?
4. **Design Validation** - design will meet intended purpose in operational environment?
5. **System Verification** - built system meets requirements AND follows manufacturing/coding guidelines?
6. **System Validation** - built system meets stakeholder needs in operational environment?

This paper essentially creates a **framework for disambiguation**. Instead of arguing about what "verification" means, just specify:

- Verification **of what**? (requirements/design/system)
- At **what level**? (system/subsystem/component)
- At **what stage**? (development/integration/acceptance)

#### Coursework stuff
- ![](<../Photos/Pasted image 20251018193947.png>)
- YES it would all these branches this is a perfect case where we have 100 percent line coverage and branch coverage
	- So every line of code is executed
	- Every decision path is taken
- Real software is more complex and requires 
	- Multiple tests to cover different paths
	- Tests with different inputs
- As the versions progress we introduce different things
	- ![](<../Photos/Pasted image 20251018194405.png>)
	- This introduces dead code which is unreachable
	- It shows that even looking at coverage you may find useless code so in real system you need to identify unreachable code
- ![](<../Photos/Pasted image 20251018194512.png>)
- Now we must have multiple tests for different user input

#### Reverse engineering
- Given an artifact like software extract various aspects
	- Architecture - how its structured
	- Specification - what it does
- Complete reverse engineering is the ability to create a like artifact so reengineer it from scratch
- #### What are we learning?
	- - **Requirements extraction** (reverse engineering specs from behavior)
	- **Verification** (proving your implementation matches requirements)
	- **Validation** (proving it meets user needs/expectations)
	- **Testing strategies** (how to verify complex software)
	- **Evidence gathering** (how to prove correctness)
- #### What does wc do?
	- It counts the number of lines in a file
	- It counts the number of words in a file
	- It counts the number of bytes in a file
	- If you include multiple files it will give you total
- #### Why wc?
	- Experienced devlopers have programs they know well to learn new langauges
	- Test new systems
	- Practice different techniques
	- Eventhough wc seems simple it has lots of questions?
		- "What are the definitions of bytes, words, characters, and lines that we want to use?"
			- **Word:** Is "don't" one word or two? What about "hello-world"?
			- **Line:** Does the last line count if it has no newline character?
			- **Character vs Byte:** In UTF-8, "é" is 1 character but 2 bytes
- #### What am I doing
	- No flags at all
		- So no -l, -w, -c
		- Just the default behaviour
	- Output will be
		- linecount wordcount bytecount filepath
	- Must pass exactly one filename
	- No more no less
	- Only handling files no other 
	- Types of errors
		- - File doesn't exist → error
		- No argument given → error
		- Wrong permissions → error
- #### Findings
	- wc only counts lines with /n I tried having hello without it and it does not count it as a line
	- In interactive mode so no file when I type hello
		- Under the hood hello/n is being sent in file mode this is not the case
	- If its empty just returns 0,0,0
	- Spaces dont count I did 
	- Says no such file or directory if I put a non existent file

- In my tests I use write_test which converts /n to /r/n adding an extra byte essentially so I need to use write bytes()

