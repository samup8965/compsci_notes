- Looking at units and units
- Looking at interal and external qualities
- Test plans for test suites

#### Testibility
- ![](<../Photos/Pasted image 20251014161053.png>)
- We have a function and a module so two components
- A unit is the smallest component you can get a hold of and here we have one function and the module fizzbuzz.py
- How testable is this?
	- ![](<../Photos/Pasted image 20251014161247.png>)
	- This can become more and more difficult for this system the module is just calling the function so it could be okay
- #### Automate a test
	- ![](<../Photos/Pasted image 20251014161407.png>)
	- What happens when we run pytest fizzbuzz1test.py this will fail because it does not return anything it just prints to the screen

#### Note on pytest
- ![](<../Photos/Pasted image 20251014161701.png>)


#### How do we fic the error?
- ![](<../Photos/Pasted image 20251014161944.png>)
- This test has been adapted to work with the implementation of fizzbuzz
- The point is that fizzbuzz is hard to test

#### How do we improve testibility?
- ![](<../Photos/Pasted image 20251014162830.png>)
- On the third picture we can change fizzbuzz so that it returns something and this way we can just use assert in the tests
- Only problem is that the code is more complex significantly from the original fizzbuzz

#### Tests and testibility
- ![](<../Photos/Pasted image 20251014163156.png>)
- So now we have more complex code but a simpler test
- We can compare this with the other system
	- ![](<../Photos/Pasted image 20251014163438.png>)
	- We dont want the test code to be difficult that is a priority

- #### What do we look at when comparing?
	- ![](<../Photos/Pasted image 20251014163855.png>)
	- ![](<../Photos/Pasted image 20251014164324.png>)
		- ![](<../Photos/Pasted image 20251014164827.png>)
		- Print is hidden which makes it harder to test


#### Why unit tests?
- Units are the smallest components weve imposed on our system
- Ideally self contained
- Ideally modular chunks
- Ideally meaningful chunks
- Idea;;y Units can be combined to produce system functionally
	- Tests the units and we know something about the system
- Notice the ideally
	- We have seen non self contained non modular units
	- We have seen that making them self contained can make them worse
		- In some ways

#### A test Heuristic
- Arrange (i.e setup)
	- Set up the execution environment
	- Initialise everything you need to initialise 
	- Advance things to the test moment, Test situation
- Act
	- Perform the actions you want to test
- Assert
	- Evaluate the resulting state of the execution
		- Often done using assert statements, but any form of check is fine
			- Often done using assert statements, but any form of check is fine
- #### Anatomy of a Test Case
	- ![](<../Photos/Pasted image 20251017152343.png>)
- #### Anatomy of Unit Test (Case)
	- ![](<../Photos/Pasted image 20251017152503.png>)
- #### Two types of components
	- Units and the system
		- The units make up the system
		- But different arrangements of units might result in different behaviours 
			- And this different systems
	- Most of the time
		- No unit test is a test of the whole system (By design)
		- Indeed, a unit test cannot be a system test
			- We are checking the behaviour of the thing under test
		- Any individual units input/output spaces are different from the system spaces
			- And from each others
		- QED
- #### Not super testable
	- ![](<../Photos/Pasted image 20251017152855.png>)
- #### More testable
	- ![](<../Photos/Pasted image 20251017152921.png>)
- #### Estimating paths
	- ![](<../Photos/Pasted image 20251017153330.png>)
- #### Consider output
	- ![](<../Photos/Pasted image 20251017153718.png>)
- #### How many meaningfully distinct paths?
	- ![](<../Photos/Pasted image 20251017153813.png>)
- #### The other outputs
	- ![](<../Photos/Pasted image 20251017153902.png>)
- #### Consider a (unit) test suite
	- ![](<../Photos/Pasted image 20251017154102.png>)
- #### We can get 100% Unit Coverage
	- ![](<../Photos/Pasted image 20251017154632.png>)
- #### New Tests
	- ![](<../Photos/Pasted image 20251017154932.png>)
- #### Claims and Evidence
	- ![](<../Photos/Pasted image 20251017155015.png>)
	- ![](<../Photos/Pasted image 20251017155150.png>)
	- ![](<../Photos/Pasted image 20251017155218.png>)