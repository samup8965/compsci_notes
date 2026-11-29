#### Software engineering qualities
- We are going to look at complexity
- What types of claims can we make?
	- Functional vs Non functional
	- Internal vs External
![](<../Photos/Pasted image 20251007161417.png>)
Review on Silver bullet

#### Argument of Silver Bullet
- To achieve goal 10x better remove 90% difficulties
- Only accidental difficulties can be removed
- 90% of the difficulties are not accidental therefore no silver bullet

#### Essential COmplexity
- Many of the classical problems of devevloping software products derived from this essential complexity and its super linear increase with size

Does the program below adhere to the 4 measures of essential complexity
- ![](<../Photos/Pasted image 20251007161906.png>)
- Complexity - How much does it take to understand this problem fully?
- Conformability?- well to adhere to the interfaces you need the if _name_ == main 
- Changeability
	- We have seen many iterations of this program
- Invisability
	- Well this has many paths that cannot be seen 
	- You have tools like trace to see these invisible paths
- Is this program a python module?
	- Its not a module because it does not have a clear associated file
- He makes a point that writing the code is simple but understanding it fully under all these circumstances is more difficult

- ![](<../Photos/Pasted image 20251007162723.png>)
- Imagine a x and y axis connecting these
- These are the possible outcomes based on how much effort we put in and the cost

![](<../Photos/Pasted image 20251007162814.png>)
Instead of seeing them as points we also consider uncertainty and we these ranges between these points
Why is C scary?
- C could lead to the oval at the bottom 
- Its not always predictable whether putting more money in will fix the cost



![](<../Photos/Pasted image 20251007163014.png>)

#### The imperative
- Steve McConnel 
	- Softwares Primary Technical imperative has to be managing complexity - Need to read this

#### Claims made by Users
- ![](<../Photos/Pasted image 20251007163409.png>)
- Makes a point that it is difficult to investigate these claims

- We need to understand how to categorize the claims so that we can investigate it
- ![](<../Photos/Pasted image 20251007163648.png>)
- Functional being what it actually does and the solution the software provides
- External - is more about the quality of service so quality of functionality
- Both of these things matter
- Makes another point that if the quality of functionality is so bad that it may as well not be functional at all 
- There are no crisp boundaries between these but we can classify them

- ![](<../Photos/Pasted image 20251007164359.png>)

#### External Qualities
- Makes it external?
	- Mconell says those that a suer of the software product is aware of 
	- No under the hood view needed and those amenable to direct user observation
- Example
	- ![](<../Photos/Pasted image 20251007164635.png>)
	- The top left is external and the bottom right is internal




#### Lecture 2
- Software engineering 1 - Knowing Qualities (through Testing)

- ## Quality measurement
	- #### How can we know?
		- Empirical methoda
			- Like testing - testcases
			- Does passing al the tests mean its correct?
				- Are they comprehensive enough?
					- Do they test the edge cases not just input and output
		- Formal Methods
			- We prove correctness with model checking
			- Also code review?
				- Readabilty?
				- Maintability?
				- Another set of eyes looking at your code
				- They can suggest doing things differently
	- #### We are thinking about defect?
		- A defect is where some quality to level hasnt reached our acceptable standardsufficiently defect free
		- A successful software is one which is sufficiently defect free
			A defect in a software system is a quality level (for some quality)  
			that is not acceptable
	- But there is no crisp boundary this comes from a person who needs to say it
		- Someone needs to say what’s (un)acceptable
			• Some crashes really are features, not bugs
- #### Evaluation
- #### Verification
	- evidencing that the system meets a specification
	- Did we build the software right
	- This is dine via unit tests integration or system tests
- #### Validation
	- Evidencing that the system does what we needed it to do
	- So did we build the right software
	- acceptance testing, deployment monitoring, could be through feedback from the customer
- This is important for third year project

#### Quick look at third year assessment
- ![](<../Photos/Pasted image 20251010152348.png>)
- ![](<../Photos/Pasted image 20251010152537.png>)

#### A metaphor to understand validation and verification
- Verification is following the map
- Validation is have we used the right map

#### Basic Theory of Testing
- Testing is inescapable
- Types of it
	- Testing by non-specalists (or Dev Testing) we call it this because we write software to solve somebody elses problems we may not be the specalist in the field we are programming for
		- These types would verification tests
	- Testing by specialist
		- The people with the domain knowledge - these would be the validation tests
	- Just by compiling your code - called a smoke test
		- Even if only a smoke test
- #### What is a Test case
	- This is a repeatable execution situation of a software system that produces recordable outcomes
	- Example
		- ![](<../Photos/Pasted image 20251010153247.png>)
- #### What is a test?
	- A test is a particular attempt of a test case they can either pass fail or give a measurment
		- ![](<../Photos/Pasted image 20251010153449.png>)
- Test and test case can be used interchangeably we may say test suite or test set
- #### Purpose of Testing
	- Testing will show the presence of bugs
		- Only if the test are designed well
	- Testing will not show the absence of bugs
		- Different devices with different variables
		- In complex systems hard to cover all the edge cases
		- You dont test the section with the bugs

- #### Test Requirements
	- Informative
		- If a test passes it should support a particular claim
		- If a test fails it should support a different claim
			- And help find the problem
		- This is saying we do not make test cases for the sake of it they must have a meaning
		- Efficient
			- Fast enough to run as often as i need
		- Correct
			- Incorrect tests are not useful
		- Tests are software ( in the broad sense )
			- We must engineer them
- #### Testing: A component view
	- Recall the static view:  
		• A system is a set of components arranged to produce an emergent effect  
	• If the components are modular  
		• We should be able to test each one independently!  
		• Smaller, easier to understand, faster to run tests!  
		• If a test fails then the defect is localised to that component!  
	• But which components to start with?  
	• Components nest  
		•  the whole system can be a component (in some other system)  
	• Start with the smallest possible components  
	• We call these ‘units’

#### Testability between two components
- ![](<../Photos/Pasted image 20251010212444.png>)
- So on the left this code will run immediately when you import the file and the if p == "y" check at module level makes it hard to import without side effects
- While the one on the right uses the extra if which separates definition from execution
- #### Why this matters for testing
	- When you write tests you need to import the function to test it and the n call it with test inputs under controlled conditions and check the output
	- But when we import this will run the input prompt immediately so its hard to automate tests
	- While with the one on the left if we import it this will just import nothing will execute
	- **The `if __name__ == '__main__':` guard ensures:**
		- Function definition is separate from execution
		- Interactive code only runs when file is run directly
		- Tests can import and call the function cleanly
		
		**Bottom line:** Testability requires separating "what the code does" from "when it runs."
- Lecture ended here




