- Introduction to Software security
	- We define standard notions of security and use them to evaluate a systems confidentiality, integrity and availability long for cia
	- Explain some standard software security problems in real word applications
	- Discuss some common vulnerabilities found in software

- #### Motivating example
	- ![](<../Photos/Pasted image 20251204210043.png>)
	- Trying to compare password
	- We have a char array and then we get user input with gets
	- Then we compare with string SMT which is the correct password
	- ![](<../Photos/Pasted image 20251204210200.png>)
	- If its 0 deny if its 1 grant
	- SO if the user enters SMT we get an access granted
		- If you pass in more than what is stored in buffer it will overflow into memory
		- ![](<../Photos/Pasted image 20251204210339.png>)
		- You leverage this overflow in memory and hence
		- ![](<../Photos/Pasted image 20251204210409.png>)
		- so gets is unsafe as it has no bounds check

- But then he says well I am using python so this is not an issue for me
- ![](<../Photos/Pasted image 20251204210507.png>)
- What we have described is not just a C problem it is common in other languages like C++
- And also most existing critical systems like OS, DB, Network protocols, etc are written in C

- #### What is security?
	- Security = Protection against intentional damage
	- Intentional damage = usually external threats such as attackers
	- More features a program has the risk of attack is higher
	- The threat model
		- The assumptions and actors, who can attack etc

- #### More on threat model
	- ![](<../Photos/Pasted image 20251204210916.png>)


- #### CIA: Expectations of Secure Systems
	- ![](<../Photos/Pasted image 20251204211034.png>)
	- A system is secure if it satisfies the specified/implied security objective i.e. requirements on the CIA
- #### Example: Social Network Application
	- ![](<../Photos/Pasted image 20251204212121.png>)

- #### Security Failure and Vulnerability
	- Security failure: a scenario where the software system does not achieve its security objective
	- Vulnerability: the underlying cause of a security failure so why there is a failure
	- Most software: no precise, explicit security objectives
		- Security objectives are not absolute
		- Often traded off against performance or usability
	- Implementation bugs can lead to substantial disruption in the behaviour of the software


- #### Why are there security vulnerabilities?
	- Software is one of the sources of security problems
		- Can also happen in hardware too
		- Why do programmers write insecure code?
			- Awareness is the main issue but there are more factors
		- ![](<../Photos/Pasted image 20251204212655.png>)
- #### Implementation Vulnerability
	- Or a security bug: is a bug that
		- makes it possible for an attacker to violate the security objective
		- describes vulnerabilities in widely used software components
	- ![](<../Photos/Pasted image 20251204212839.png>)
- Troubling trend is that it is increasing rapidly
	- ![](<../Photos/Pasted image 20251204212927.png>)

- #### Most common Vulnerabilities
	- ![](<../Photos/Pasted image 20251204213034.png>)
	- We see examples of XSS later
	- Memory corruption is like the examples before
	- Talk about these later

- #### Memory corruption
	- ![](<../Photos/Pasted image 20251204213136.png>)
	- Attempting to dereference a pointer which means grab its value but when this pointer is null
	- You are executing unauthorized code or commands and is undefined behaviour
	- If your kernal is good it will crash the problem
		- ![](<../Photos/Pasted image 20251204213404.png>)
	- Another example is double free
		- ![](<../Photos/Pasted image 20251204213425.png>)
		- We cover this in programming paradigms
	- ![](<../Photos/Pasted image 20251204213459.png>)
	- Related to C like languages
	- Someone asks well like the double free is that just an error how does an attacker use that?
		- Well they can reverse engineer how the memory looked 

- SQL injection
	- This allows an attacker to interfere with the queries to the database to retrieve data
	- ![](<../Photos/Pasted image 20251204213549.png>)
	- You manipulate input fields to inject malicious SQL code into database queries allowing them to interfere with how the application communicates with its database
- #### Examples of such
	- ![](<../Photos/Pasted image 20251204214012.png>)
	- You could input john -- this would do an injection and remove the password check

- #### XSS Cross-site Scripting Attacks
	- ![](<../Photos/Pasted image 20251204214233.png>)
	- attackers inject malicious javascript code into trusted websites which then executes in victims browsers
		- So they put it in the URL or input fields
	- So in the example we get the employees id
	- Untrusted user input → inserted into webpage → executes in victim's browser → attacker controls what runs on a "trusted" site.

- #### DOS Attack
	- A DOS attack makes a machine or network resource unavailable to its intended users
		- Flood attacks occur when the system receives too much traffic for the server to buffer, causing them to slow down
- #### Supply Chain Attacks
	- Uses third party tools or services ("supply chain") to gain access to a target system or network
	- ![](<../Photos/Pasted image 20251204214906.png>)
	- ![](<../Photos/Pasted image 20251204215311.png>)
	- Instead of attacking the target directly, attackers compromise a third party vendor or supplie that the target trusts and uses so they get indirect access
	- "Upstream attack"
		- They identify a weak link so maybe contractors
		- They compromise the third party-> gain access through
			- Stolen credentials -> hack vendor accounts that have access to the target
		- Use the compromised third party as a gateway -> Once inside the vendors system use their trusted access to attack the real target
		- Its upstream because you go up the supply chain then flows down to reach the actual target
		- **Real-world analogy:** Instead of breaking into a building directly, you compromise the cleaning company that has keys, then use their access to get in
	- Types
		- ![](<../Photos/Pasted image 20251204215327.png>)
- How do you prevent them?
	- Hard because you need to read all the software you install
	- You need code audit
	- Choose third party software carefully

- #### Rust
	- The rust programming language which gives memory safety without sacrificing memory performance
		- ![](<../Photos/Pasted image 20251204215536.png>)

- ![](<../Photos/Pasted image 20251204215656.png>)


#### Lecture 2 - Dynamic Analysis
- #### Testing for Functionality vs Testing for Security
	- Functional program as we know is to test if the program is doing the right thing
	- While testing for security is about trying to find vulnerabilities
		- Static
			- Create a model of the software and specify the security properties to statically analyse (i.e "looking" at the code)
			- Since the model is an abstraction it causes false positives
		- Dynamic
			- Try to find vulnerabilities by actually running the code
		- They can both be combined (Hybrid analysis)
- #### Clearer comparisons
	- Traditional testing checks functionalities for sensible inputs and corner conditions
	- Security testing requires looking for unwanted behaviour for uncommon inputs
	- The routine use of a software system is more likely to reveal functional problems than security problems 
		- users will complain about functional problems, but hackers will not complain about security problems
- #### Visualising it
	- ![](<../Photos/Pasted image 20251206100336.png>)
	- Corner conditions is like edge cases
	- Normal inputs but also sensible inputs to test some functionality
	- ![](<../Photos/Pasted image 20251206100504.png>)
	- The new one is inputs that under normal circumstances nobody would actually use
- #### Definitions of Test suite and Oracle
	- ![](<../Photos/Pasted image 20251206100609.png>)
	- ![](<../Photos/Pasted image 20251206101033.png>)
	- test suite -> a collection of tests to start with
	- test oracle: this is anything that tells you whether your software behaved correctly during a test
		- Like expected output oracles such as assert
	- Defining test suits and test oracles can be very hard
		- This is harder for functional testing than it is for security testing


- #### Dynamic Detection
	- Dynamic detection techniques execute a program and monitor the execution to detect vulnerabilities
	- It consists of two aspects
		- How should one monitor an execution such that vulnerabilities are detected
		- How many and what program executions (i.e, for what input values) should one monitor


- #### Monitoring
	- Assertions, pre conditions and post conditions can be compiled into the code to provide a monitor for API vulnerabilties at testing time
		- even if the cost of these compiled in run time checks can be too high to use them in production code
		- Basically you can include assert statements in the code base and this acts like monitors
			- ![](<../Photos/Pasted image 20251206101721.png>)
	- Monitoring for race conditions is hard, but some approaches for monitoring data races on shared memory cells exist
		- For example, by monitoring whether all shared memory accesses follow a consistent locking discipline 


- #### Generating relevant executions
	- ![](<../Photos/Pasted image 20251206101957.png>)
	- We need a way of generating executions of the program along paths that will lead to discovery of new vulnerabilities
	- This problem is a general problem in software testing
		- We need to systematically select appropriate inputs for a program under test
		- The techniques are called fuzz testing or fuzzing
- #### Fuzzing
	- ![](<../Photos/Pasted image 20251206102242.png>)
	- Not testing functional correctness just for crashes
		- ![](<../Photos/Pasted image 20251206102414.png>)

- #### Inputs used for fuzzing
	- Very long or completely blank strings
	- min/max values of integers, or only zero and negative values
	- depending on what you are fuzzing, include unique values characters or keywords likely to trigger bugs
		- nulls, newlines, or end of file characters
		- ![](<../Photos/Pasted image 20251206102628.png>)
- ![](<../Photos/Pasted image 20251206102738.png>)
- We increment but then we try to access without checking if its valid


- #### Pros and Cons of fuzzing
	- ![](<../Photos/Pasted image 20251206103052.png>)

- #### Black Box Fuzzing
	- ![](<../Photos/Pasted image 20251206103125.png>)
	- For the second one you use a model like a grammar that describes what valid input should look like and the fuzzer generates inputs that follow this grammar
	- For the third one the fuzzer starts with real valid input samples and then it creates new inputs by slightly modifying them (mutating ) and then uses those


- #### Case for grammar based fuzzing
	- ![](<../Photos/Pasted image 20251206103641.png>)
	- We use a grammar here to tell us what is allowed to avoid us making unnesscary stuff
	- ![](<../Photos/Pasted image 20251206103758.png>)
	- The point he makes here is that as soon as you have structured input you can describe that with a grammar

- #### Mutation based fuzzing: Fuzzing OCPP
	- ![](<../Photos/Pasted image 20251206103926.png>)
	- We get an example of a valid format here and what we could do is just slightly change it
	- ![](<../Photos/Pasted image 20251206104047.png>)
	  - The different types of messages the second is interesting we have valid JSON but we modified in such a way that its not legal OCPP
	  - ![](<../Photos/Pasted image 20251206104203.png>)

- #### White box fuzzing or DSE
	- The internal structure of the program is analysed to assist in the generation of appropriate input values
		- ![](<../Photos/Pasted image 20251206104302.png>)
		- When the program runs with normal input like x = 5 the DSE engine watches the execution and records logical conditions the program used
			- Like
				- ![](<../Photos/Pasted image 20251206104439.png>)
			- This condition describes why the program went down that path
			- The path condition is basically as math/logic formula that must be true for the program to follow the exact same path
		- The DSE system then asks a constraint solver to give a value for x maybe that would make the program take the other path
			- Like say x = 11 and this breaks previous path conditions and forces the program into the other branch
			- This improves test coverage
- #### Example
	- **![](<../Photos/Pasted image 20251206104838.png>)
	- So then he provides us with an example of how the DSE would systematically change the input good to another
		- First it would negate the first constraint to make the first branch possible
		- Then it will work backwards and then change the second to last character to d so on
		- **
		- ![](<../Photos/Pasted image 20251206105139.png>)
- And we can create this entire search space from this one input
	- ![](<../Photos/Pasted image 20251206105224.png>)

- #### Take aways
	- ![](<../Photos/Pasted image 20251206105325.png>)
	- A good point at the bottom is that once low hanging bugs are gone, the fuzzing must become smarter so use whitebox and or user provided guidance (grammars, etc)

- #### Understanding Technical Debt
	- When a team chooses the quick and easy solution instead of the proper clean one they accumulate obligations -> work they will need to fix later
	- Use debt so its easier to communicate it to non technical people
- #### Types of it
	- Unintentional -> the debt is incurred unintentionally 
	- Intentional -> This is where an organisation consciously optimizes for the present rather than the future
- Short term vs long term
	- Temporary shortcuts taken **reactively** to finish a release fast.
	- Design choices made **proactively** with the expectation that future needs will arrive later.

- #### Strategic Technical debt
	- choosing on purpose to take shortcuts now because it is cheaper or more beneficial that doing the full proper solution right away
	- So you knowingly accept future cost because right now the shortcut brings a bigger benefit
	- #### Reasons?
		- Speed is worth more now than clean code
		- Saving money for what matters most 
			- Saving money to deliver key features customers need
		- Delaying development expense
			- If a system is near end of like there is no point spending money to clean it up
- #### Types of short term technical debt
	- Big obvious shortcuts like we do not have to build it properly hack it in and we will fit it after release so its large visible debt
	- Tiny repeated shortcuts
		- sloppy variable names
		- missing comments
		- messy architecture
		- These pile up over time unnoticed compared to credit card debt
- #### Technological Relevance is not technical debt
	- Some organisations will group these but budgeting for technological relevance is to avoid product obsolescence
- ![](<../Photos/Pasted image 20251206112552.png>)

- The second reason is a bit nonsense