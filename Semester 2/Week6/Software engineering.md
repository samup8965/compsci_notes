- #### Testing Functionality in Isolation
	- ![](<../Photos/Pasted image 20260311154204.png>)
	- Here we go over how to isolate functionality so it can be tested completely independently
	- What makes a good unit test?
		- Do not build on other tests
		- Test exactly one thing
		- Stay within boundaries
	- If you want to test multiple things working together thats what integration tests and system tests are for
	- From the picture we can see that the venue controller does not work alone. It has three major dependencies
		- The venue service
		- The venue repository
		- The web server and the processor
			- So if you just naively test the venue controller directly you are accidentally also invoking all of those other things so you are no longer testing one thing you are testing everything at once
	- ![](<../Photos/Pasted image 20260311154949.png>)
	- So here we show what we want the result to be which is to isolate everything and now we get to how we do that
	- ![](<../Photos/Pasted image 20260311155056.png>)
	- #### Test double
		- A test double is a stand in object that replaces a real dependency during testing. The name actually comes from the film industry - just like a stunt double stands in for an actor
		- The goal here is to cut the connections to things like databases, web servers, and other services so you can test your code in complete isolation
		- #### Four types
			- Dummy
				- Passed into a function but never actually used
				- Just there to satisfy a parameter requirement
				- Like a placeholder in a form you do not actually need to fill in
			- Fake
				- Actually works, but takes shortcuts not suitable for production
				- Example: a fake security manager that uses an in-memory user database instead of a real one
				- Functional enough for testing but you would never use it in a real system
			- Stub
				- Gives a pre-programmed, fixed answer to a specific call
				- Does not do any real computation - just returns whatever you told it to return
				- Useful for simulating a slow or complex operations instead of actually running them it just instantly returns a fake result
			- Mock
				- The most powerful type -> it has pre programmed expectations about exactly how it will be called
				- If those expectations are not met, it throws an error
				- Its called a super stub because it does everything a tub does, but also verifies that your code is calling it correctly
			- #### Summary on mock and stub
				- ![](<../Photos/Pasted image 20260311155744.png>)
- #### Some examples
	- ![](<../Photos/Pasted image 20260311155814.png>)
	- Here we a program that reads the outside temperature and prints freezing if its zero or below. Simple enough but here is the problem when testing
		- You cant and would not want to actually hook up a real thermometer to your computer and stick it in a freezer to test it 
		- Instead of calling the real readTemperature method you replace it with a stubbed version that always returns 0
		- So now when stubbing you can now check does the program correctly print "Freezing"
		- #### Limitations
			- They just return a fixed value
			- They dont tell you how your code used them 
				- - Was it called the right number of times?
				- Was it called with the right parameters?
- #### Using mocks
	- ![](<../Photos/Pasted image 20260311160258.png>)
	- #### Creating mocks in Spring
		- @Mock
			- Used for plain java objects things like our entities
		- @MockBean
			- Used for Spring - managed components - things like our service layers
				- EventService, VenueService
	- What happens when you mock something?
		- The moment you annotate something @Mock or @Mockbean every method that returns a value now returns null be default. No real logic runs, no real database gets called 
		- This is powerful because VenueService is mocked the Venue Repository is completely cut off it never even gets called - this is how we separate things
- #### Using a mock to stub methods
	- ![](<../Photos/Pasted image 20260311160856.png>)
	- The `when().then()` Pattern
		- When this method gets called, do this
	- Example1
		- `when(event.getName()).thenReturn("Hello");`
		- Whenever getName() is called on a mocked event, just return "Hello". This is simple stubbing you control exactly what comes back
	- Example2
		- `when(venueService.findAll()).thenThrow(new Exception());`
		- Whenever findAll() is called throw an exception. This is very useful for testing how your code handles things going wrong -> Like a database failing
	- Example3
		- `when(event.getName()) .thenThrow(new Exception()) .thenReturn("Hello");`
		- First call -> throws an exception
		- Second call -> returns hello
	- #### Why is chaining is so powerful 
		- Chaining lets you simulate a sequence of events for example
			- - First attempt fails (exception)
			- Second attempt succeeds ("Hello")
		- Good for testing error recovery like can your code handle a failure and try again gracefully
- ![](<../Photos/Pasted image 20260311161716.png>)
- Now we go into the advantage mocks have over stubs so here after our code runs we can verify exactly how the mock was used
- #### Verification options
``` java
			verify(venueService).delete(1L) verify(venueService, times(1)).delete(1L)
```
- Both mean the same thing delete must have been called exactly one time 
- The rest are variations of this which you can guess how the differ
- 1L just means the 1 is a long type as ids are usually longs


- #### Real example
	- ![](<../Photos/Pasted image 20260311162246.png>)
	- A venue cannot be deleted if it has one or more events 
		- So we can identify two test cases
			- - Deleting a venue **with no events** → should succeed
			- Deleting a venue **with at least one event** → should be blocked
	- Step 1 - Stub the venue to return no events
		- `when(venue.getEvents()) .thenReturn(Collections.<Event> emptyList());`
		- This says whenever getEvets is called on our mocked venue return an empty list. So we are simulating a venue that has no events attached to it
	- Step 2
		- `when(venueService.findOne(1L)).thenReturn(venue);`
		- This says: _"whenever the service is asked to find venue with ID 1, return our mocked venue"_. Now the controller has something to work with
	- Step 3 running
		- This simulates a real HTTP delete request to /venues/1 and checks that the response is a 302 redirect meaning the delete was successful and the user is being reidrected
	- Step 4 - Verify behaviour
		- This confirms that delete was actually called exactly once on the venueService with ID 1l if the controller never called delete, this line fails the test.

- #### Software Testing
	- ![](<../Photos/Pasted image 20260311163610.png>)
	- Why does it matter?
		- It serves two critical purposes
			- Helps the team work together safely - everyone can make changes knowing tests will catch anything that breaks
			- Helps the team track progress - passing tests gives concrete evidence that features are working
	- Quick on validation and verification
		- Validation did we build the right thing 
			- - Are we solving the problem the user actually has?
			- Does the software meet the user's requirements?
			- Focuses on the **user's perspective**
		- Verification - did we build the thing right
			- - Is the code free of defects and failures?
		- Does it work correctly technically?
		- Focuses on the **developer's perspective**
- ![](<../Photos/Pasted image 20260311164053.png>)
- #### Defects and failures
	- - A **defect** is the actual problem in the code -> a wrong function, a missing feature, a gap between what was required and what was built. It's the bug sitting there in the code.
	- A **failure** is when that defect actually **causes a visible problem** during execution -> when someone actually experiences something going wrong
- #### Not all defects are coding Errors
	- **Requirements gaps** -> the developer built exactly what was asked for, but what was asked for was wrong or incomplete
	- **Non-functional defects** — the code works correctly but fails in other ways:
		- **Scalability** — works fine for 10 users, falls apart with 10,000
		- **Usability** — technically correct but confusing or unusable
		- **Performance** — does the right thing but takes way too long
- ### Not all defects are coding errors
	- - **Dead code** -> buggy code that is never actually executed. The defect exists but never runs, so nobody ever sees the failure. She warns we should clean this up anyway -> dead code today could become live code tomorrow.
	- **Dumb luck** -> the defect exists but by chance the conditions that would trigger it never occur during normal use
- How to minimise
	- - Use **multiple tests**
	- Test in **different environments**
	- Test with **different data sets**
- #### Cannot test everything
	- No matter how exhaustive you are, exhaustive testing is impossible
	- Problem 1 
		- If we take a single integer field. The possible values a user could enter are infinite you could never test them all but what you could do is pick smart values
			- ![](<../Photos/Pasted image 20260311165237.png>)
	- Problem 2
		- Things like usability , scalability, reliability and performance are incredibly hard to test because they are highly subjective 
			- - What's acceptable performance for one user might be intolerable for another
			- What feels usable to a developer might be confusing to a non-technical user
	- Solution
		- Since no single testing approach catches everything, the answer is to **layer multiple approaches**:

		- **Unit tests** ->test individual components in isolation
		- **Integration tests** -> test components working together
		- **System tests** -> test the whole application end to end
		- **Different environments and data sets** -> reduce reliance on dumb luck
- #### Static and dynamic analysis
	- Static analysis examines your code **without ever executing it**. Think of it as reading and inspecting rather than running.

		Examples include:

		- **Code reviews** — a colleague reads through your code line by line looking for problems
		- **Walkthroughs** — sitting together and stepping through the logic manually
		- **IDE checks** — your development environment highlighting syntax errors, bad variable names, or structural issues _as you type_
		- **Automated tools** — programs that scan your code for style issues, potential bugs, or poor practices without running it
	- Manually running your code and checking the output
	- Running a **test suite** — a collection of automated tests that execute your code and verify the results

		She mentions two common moments this happens:
		
		- **While developing** — you periodically run the test suite yourself to check everything still works
		- **On submission** — when you push to a repository, the test suite runs **automatically**, which is a practice called Continuous Integration (CI)
- ##### White box and black box
	- **White-Box Testing — You Can See Inside**

	- Also called **clear-box testing**. You have full visibility of the internal code, logic, and structure of what you're testing.

		You're asking: _**"How** is it doing what it's doing?"_
		
		Examples of what you might check:
		
		- Are all code paths being executed?
		- Is the internal logic correct?
		- Are there any branches or conditions that never get tested?
		
		This is the **developer's perspective** — you know exactly how the code works and you're verifying the internals are correct.
- #### Black Box testing
	- You have **no knowledge** of the internal workings. You only see the inputs and outputs — the interface the code presents to the outside world.

		You're asking: _**"What** is it doing?"_
		
		Examples of what you might check:
		
		- Does the function return the right result for a given input?
		- Does it handle bad input correctly?
		- Does it behave as the user would expect?
		
		This is the **user's perspective** — you don't care how it works internally, only that it behaves correctly from the outside.

- #### Testing Software at Different Levels
	- ![](<../Photos/Pasted image 20260311171051.png>)
	- **Unit Tests** _(closest to the code)_
		- Test individual pieces of code **in complete isolation**
		- What we've been doing throughout this lecture with mocks and stubs
		- Asks: _"Does this one function/class work correctly on its own?"_

		**Integration Tests**
		
		- Test **larger blocks of code working together**
		- No more mocking — real components start interacting
		- Asks: _"Does the controller work correctly with the real service?"_

		**System Tests**
		
		- Test the **entire system end to end**
		- Everything running together as it would in production
		- Asks: _"Does the whole application function correctly?"_

		**Acceptance Tests** _(closest to the user)_
		
		- Test from the **user's perspective**
		- Essentially black-box testing at the highest level
		- Asks: _"Does this system do what the user actually needs it to do?"_
	- **Regression Tests -> The Safety Net**

		Regression tests are slightly different -> they don't sit at one specific level but run **throughout the entire development process**. Their job is to make sure that:
		
		- New code hasn't **broken something that was previously working**
		- Maintenance changes haven't introduced **new bugs**
		
		They're essentially your safety net — every time you change something, regression tests confirm nothing old has broken.
	- Why all levels matter
		- - Unit tests catch isolated logic errors
		- Integration tests catch problems where components interact
		- System tests catch end-to-end workflow problems
		- Acceptance tests catch mismatches between what was built and what the user actually needed
	- #### More on unit tests
		- ![](<../Photos/Pasted image 20260311171345.png>)
		- Unit test is like a strict written contract saying I guarantee that this piece of code will always behave exactly this way no exceptions 
		- Three rules
			- **Isolation** The unit must be tested completely on its own — no real dependencies, no databases, no network. This is exactly why we spent so much time on mocks and stubs earlier. They exist purely to enforce this isolation.

				**2. Independence** A unit test must not rely on any other test. Each test stands completely alone — the order they run in should never matter.
				
				**3. Correctness** The whole point is to **prove the code works** — not just hope it does.
		- What can be a unit?
			- - **Functions and methods** — the smallest possible piece of testable behaviour
			- **Interfaces and classes** — a slightly broader unit, testing a whole class in isolation
			- The smallest testable part of an application
	- ![](<../Photos/Pasted image 20260311171652.png>)
		- - **Find problems early** — bugs caught during development are cheap and easy to fix, before they reach other team members or teams
		- **Facilitate refactoring** — after changing code you can immediately verify it still meets its contract, giving you confidence to make changes freely
		- **Simplify integration** — if all units are proven correct individually, tracking down problems when combining them becomes much easier
		- **Provide documentation** — a good set of unit tests shows other developers exactly what the code does, how it behaves, and where it might break — better than any written doc that can go out of date
	- ![](<../Photos/Pasted image 20260311171851.png>)
	- - **Cannot test all execution paths** — every Boolean alone needs at least two tests (true/false), chain several together and the number of required tests explodes rapidly — for other data types it approaches infinity almost immediately
	- **Cannot easily test non-deterministic functions** — things like random number generators produce different outputs every time, making it impossible to write a reliable pass/fail test
	- **Unit tests are still code** — they can contain their own bugs, meaning a passing test doesn't always guarantee correct behaviour — the test itself might be wrong
- ![](<../Photos/Pasted image 20260311172049.png>)
- - **Purpose** — combines individually tested units and tests them together, specifically designed to expose defects in the **interfaces and interactions** between units
- **Iterative process** — test progressively larger groups of units rather than everything at once, building confidence gradually as you go
- **Why iterative matters** — testing everything together all at once makes it very difficult to pinpoint **where** a problem is; smaller progressive steps make problems much easier to isolate and fix

- ![](<../Photos/Pasted image 20260311172226.png>)
- - **Purpose** — tests the completely integrated system from **end to end**, everything running together as it would in production
- **Multiple paths** — because the whole system is being tested there will naturally be many different paths to cover, meaning many system tests are needed
- **Example from the slide** — a Twitter system test might be:
    1. Log in
    2. Post a message
    3. Log outIf any single step fails — the whole test fails
- **Key distinction from integration testing** — you're no longer testing whether components work together, you're testing whether the **entire system works as a whole** from the user's point of view

![](<../Photos/Pasted image 20260311172359.png>)

- - **Many types exist** -> and many are difficult or impossible to fully automate
- **Non-functional testing** ->some system tests target non-functional aspects such as:
    - **Performance** -> how fast does the system respond?
    - **Scalability** -> how does it hold up under heavy load?
- **Highly subjective** -> non-functional tests are open to interpretation, for example what counts as acceptable performance varies from person to person -> making them very difficult to define a clear pass/fail for
- **Ties back to earlier** -> this reinforces why non-functional defects were identified earlier as some of the hardest types of defects to test for in any meaningful way

![](<../Photos/Pasted image 20260311172527.png>)
- - **Purpose** — functionally tests **user stories**, verifying the system actually works for the user in the way they need it to
- **Completion criteria** — a user story is not considered complete until it has been **accepted by the user** — the user has the final say
- **Also known as beta testing** — where real users test the system in real conditions before full release
- **Increasingly public** — beta tests are now commonly done openly and at large scale, for example:
    - Gmail ran as a public beta from **April 2004 to July 2009** — meaning anyone using Gmail during those 5 years was essentially an acceptance tester without necessarily knowing it

- ![](<../Photos/Pasted image 20260311172709.png>)
- - **What is a regression?** — a feature that has degraded, been lost, or a bug that has **reappeared** after code changes
- **Common causes** of regressions:
    - **Refactoring** — restructuring code can accidentally introduce new errors
    - **Adding functionality** — new code can clash with existing code
    - **Removing functionality** — taking something out can unexpectedly break something else
    - **Fixing bugs** — fixing one bug can have unintended consequences elsewhere
- **How regression testing works** — typically consists of running the **entire test suite** after any change, plus any specific tests written to capture known bugs
- **When it runs** — throughout the entire development process and during maintenance, not just at one specific stage
- **Ties back to earlier** — this is why having a comprehensive test suite is so valuable in agile — every time something changes you can run the whole suite and immediately know if anything has broken, rather than finding out much later

- #### Summary
	- ![](<../Photos/Pasted image 20260311172906.png>)
	- - **Static analysis** — only applicable at the **unit level**, since it involves analyzing code itself without running it — at all other levels the code must actually execute
	- **Dynamic analysis** — important and essential at **every level**, since running the code is fundamental to integration, system and acceptance testing
	- **White-box testing** — applicable from unit level up to **system testing**, but stops at acceptance testing since at that point you're only interacting with the system's interface, not its internals
	- Black box testing
		- Naturally happens in the lower levels as when we run our integration tests then by definition this black tests our units and so on