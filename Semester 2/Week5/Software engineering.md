- We cover specification by example

- ![](<../Photos/Pasted image 20260305203337.png>)
- This is a way of developing software that creates a conversation between customers and the developer team
- The main goal
	- To bridge the gap between requirements and implementation. Requirements are typically high level statements, but specification by example refines them so developers better understand what the customer actually expects.
- How it works
	- It uses real world examples -> providing inputs and showing outputs -> to define, document and validate how a system should behave.
- Why is it needed?
	- To make sure everyone ->customers and developers -> is on the same page. Specifically to:
		- Remove ambiguity
		- Remove abstraction
		- Create a shared understanding

- ![](<../Photos/Pasted image 20260305203718.png>)
- Simple table showing how the shipping cost varies based on the order value to demonstrate the requirement
- Simple example
	- ![](<../Photos/Pasted image 20260305203822.png>)
	- He mentions that specification by example is a good way to start developing tests
	- In the picture there are some examples
		- Create two units tests for each bullet
	- By laying out the edges cases it provokes a conversation for say what if the price is 50 do they get it or not? Not clear from scratch
	- ![](<../Photos/Pasted image 20260305204141.png>)
	- Now implementing these tests

- #### Harder example
	- ![](<../Photos/Pasted image 20260305204225.png>)
	- Now we have a second requirement -> self explanatory
	- Now again we can extract some tests from this and implement them like before
- #### Why are we doing this?
	- ![](<../Photos/Pasted image 20260305204415.png>)
	- He uses the example from before like
		- a purchase pricing rule around the value of 50. The higher level requirement left unclear what happens when a purchase is _exactly_ 50. This ambiguity triggers a question from developers to the customer, which then gets clarified. We catch these errors early
	- Focuses on outcomes not implementations
		- The approach cares about what the system should deliver, not how the developer achieves it. Focus is on the outcome.
	- Helps with automated testing
		- Specifications by example are very useful for deriving tests that enable automated validation. He connects this to test-driven development — catching bugs early removes a lot of costly problems later.
	- **It supports live documentation**
		Specifications by example can form part of live documentation, allowing you to trace:
		
		- Use cases
		- Unit tests associated with those use cases
		- Specific specifications by example
		
		This creates **traceability** -> you can follow a thread from a requirement all the way through to the tests that validate it.

- ![](<../Photos/Pasted image 20260305204902.png>)
- These are some questions that we should ask ourselves
- Field completeness
	- - Do all fields have to be filled in?
	- Are any fields optional?
	- If optional, how do you indicate this in the entities?
- Field validation
	- - Do fields need to follow a specific format?
	- Is there any validation needed on field values?
- Dates specifically
	- - What format should dates follow?
	- Should past events and future events be treated differently?
	- If so what are the consequences of that difference — is it a display thing, an ordering thing?
- **Ordering and ranking**
	- What happens if two events fall on the same day?
	- Should they be ordered in a particular way?
	- If so what criteria should be used to order them?

- ![](<../Photos/Pasted image 20260305205249.png>)
- We need new tests to test all these new requirements
- So we need to make new tests to reflect all the requirements
	- Need it be comprehensive and cover all requirements
	- Correct and both incorrect

- #### Validation in Spring
	- ![](<../Photos/Pasted image 20260305205449.png>)
	- Spring has powerful build in mechanism to check whether input data is valid. While you could do it with JS on the frontend, in this project we use Springs built in functionality
		- **JSR380*
		This is the Java specification that defines which annotations can be used to set constraints on properties. The annotations available include:

		- **Null / Not Null** — whether a field must have a value
		- **Between two values** — constraining a numeric range
		- **Positive** — must be a positive number
		- **Future** — date must be in the future
		- **Past** — date must be in the past (he notes this would be very useful for past or present dates)
		- **Pattern** — must follow a specific format
	- Dont need to write it manually
- #### Example
	- ![](<../Photos/Pasted image 20260305205927.png>)
	- ![](<../Photos/Pasted image 20260305210029.png>)
	- Starting off with the first picture if you look at the template field it has 3 annotations above it
		- They define the rules for the template field
	- Now in the second picture we go to the controller which enforces these rules
		- @Requestbody
			- Takes the raw incoming HTTP form data -> just plain text -> and converts into a proper java greeting object automatically
		- @Valid @modelAttribute Greeting greeting
			- This is the trigger which basically says take this object and check it against all the annotations on the entity
		- BindingResult errors
			- This s the container that holds the outcome of the validation. After @Valid runs its checks BindingResult knows whether everything passed or something failed
				- You use this to then do some logic and return a different page

- **What the requirement says**

Display all events showing name, date, time and venue, ordered by:

1. Date first - done
2. Alphabetically by event name if dates are the same - done

**What the examples reveal**

**Upcoming events section:**

- Event Alpha and Event Beta are both on 11th July 2026 — they're ordered **alphabetically** (Alpha before Beta) ✅
- Event Apple is on 12th July — comes **after** both July 11th events ✅
- Event Apple has **no time** — meaning time is optional - done

**Previous events section:**

- Event Former and Event Previous are both on 11th January 2026 — ordered **alphabetically** (Former before Previous) ✅
- Event Past is on 10th January — comes **after** the 11th January events, meaning past events are shown **most recent first**

**Tests you need to derive**

**Ordering tests:**

- Events are ordered by date
- When dates match, events are ordered alphabetically by name
- Upcoming events show earliest date first
- Past events show most recent date first

**Separation tests:**

- Upcoming and past events are displayed in separate sections
- Today's date is the dividing line

**Display tests:**

- All four fields shown — name, date, time, venue
- Time field can be empty — Event Apple has no time

**Edge cases the example highlights:**

- Two events on the same day — alphabetical ordering kicks in
- Events with no time — system handles null time gracefully