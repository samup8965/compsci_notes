#### What is it?
- Producing successful software systems by means of successful software development projects.

Dave Parnas allegedly said
- Software engineering is the multi person construction of the multi version programs

Software engineering is as much social as technical
- Hence the emphasis on projects
- But also the field itself

You deal with multiple people  this means communicating and coordinating with multiple people organisations

Dealing with multiple versions means many people and organisations are not yet aware of you or your project


#### Complex system Engineering
- We consider the total lifecycle
	- From conception to disposal
	- Even for perpetual systems
		- Maintenance costs matter
- We acknowledge all costs
	- At some level
	- Including organizational and social impact

### Software engineering Lecture 2
- Goals for this lecture are 
	- Define software systems
	- Determine key claims made about them
		- Define "success"
	- ![](<../Photos/Pasted image 20251004130804.png>)
	- Is this a software system?
		- There is software and it is a system but by no means is it complex
	- We could ask what are the parts of it?
		- The lines alone do nothing we need a python executer and run time
		- ![](<../Photos/Pasted image 20251004131036.png>)
		- What compiler we use makes a difference what CPU also makes a difference
		- This makes OS/system calls specifically print say it didnt make calls to the screen but something else that would make a difference
		- Maybe interacting with a file system as you put this program in a file then you run it
	- #### Maybe fizz buzz is used in a different way
		- Maybe its used as a screening question
		- ![](<../Photos/Pasted image 20251004131341.png>)
		- So it goes to a tester first then a human Sanity Check then schedule a full interview at any point if this is no we reject?
			- The question is?
				- Is this is a complex software system?
		- #### We consider two request
			- ![](<../Photos/Pasted image 20251004131546.png>)
			- The first is easier it would be just one unit test however the second is less trivial
			- The first is an easier way of showing the second
			- When people ask for the first what they mean in the second
		- #### A static view of a system
			- A "system" is
				- A construct or collection of different elements that together produce results not obtainable by the elements alone
			- The elements, or parts, can include
				- people
				- hardware
				- software
				- facilities
				- policies
				- documents
				- that is all things required to produce **system level results**
				- A whole range of different things that you may not think about and these things provide constrains on the modules that you build
				- Example
					- With the automated fizz buzz checker
						- Does it send an email to the candidate? SO needs access to the email
						- Does it just print success or fail or does it write it to a csv
						- Are multiple hiring managers using it at the same time and hence writing to the same CSV?
						- These are all questions we do not know
- #### So we agree we have components
	- ![](<../Photos/Pasted image 20251004132426.png>)
	- What are the components?
		- Human Sanity Check is some sort of component
		- Automated tester
		- Somebody getting screened is a component too
		- What about scheduling a full interview these may be other systems themselves that do other things
			- Or also rejecting someone
		- So we have a lot of components that depend on the results of one another is what he is getting at
- #### What about the first system?
	- ![](<../Photos/Pasted image 20251004132821.png>)
	- The function itself is a component
	- The bottom code is a series statements that runs together so we could consider it as a component
	- But the boundaries are not crisp - lets call it 2
	- How are these related
		- One calls the other the script calls the function

### Dynamic View
- So in the discussion above we are thinking of a static view
- We look at the system without running it and make some determinations
	- We do not need to fire it up we can see how component is related to the other just from looking at it
- #### Definition of dynamic View
	- A software system is (typically infinite) set of execution paths.
	- An execution path is a sequence of events
	- An event is a state of a component
	- The set of execution paths is the behaviour of the system
	- So now lets go back and look at the pictures under this view
- ![](<../Photos/Pasted image 20251004133512.png>)
- So here we said two either you type y and run the function or n and its prints fizzbuzzkill assuming you adhere to the rules
- ![](<../Photos/Pasted image 20251004133643.png>)
- Exactly the same as before 
- ![](<../Photos/Pasted image 20251004133933.png>)
- Three execution paths
	- The if __name__ section will give you different behaviour if you import the file as a module or whether you run it as a script
	- So we have two types of end user
		- Some other developer that wants to use our function and be able to use it

![](<../Photos/Pasted image 20251004134536.png>)
When we looked at just the function fizzbuzz on its own
- We have 1 component 
- 1 path
- 1 output
- Then we wrapped the code in a function def fizzbuzz
	- we have 1(nicer) component
	- 1 path
	- 0 outputs - need to call it for it to run
- Lastly indicated by the picture on the screen
	- We have two components
	- 3 paths
		- Import as a module so it wont run
		- You dont import as module and Run and type y 
		-  You dont import as module and Run and type anything else

- One thing to keep in mind is both the static and dynamic view as both are meaningful

