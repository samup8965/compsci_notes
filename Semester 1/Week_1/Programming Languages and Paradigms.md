

#### Brief Intro to Paradigm
- It defines a style of programming
- How the programmer can describe the program in the source
	- Programs are mainly two things the data used by it
	- And the computations manipulating the data
	- These two things are described differently by each paradigm
- #### How do paradigms relate to languages?
	- Paradigms are used to classfy languages 

#### Example
- ![](<../Photos/Pasted image 20250930130021.png>)
	- Important to note a language can belong to one or several which means that language makes it to be styled in that way
- #### Further Example
	- ![](<../Photos/Pasted image 20250930130117.png>)
	- Imperative - is where you tell the computer how to do things step by step so you give a sequence of commands that change the program state
	- ![](<../Photos/Pasted image 20250930130251.png>)
	- Declarative - is where you tell the computer what you want as the result not how to achieve it

#### More on paradigms 
- It defines how the programmer describes the program computations
	- Examples could be sequences of statements is it sequential? is it parallel?
	- Is it divided into functions and what should the result look like?
- But as we know programs are also described by their data
	- So examples the basic types
	- Types of data structures
	- Local global variables
		- In some languages these concepts are not allowed
- **What is the takeaway?**
	- Some paradigms are better suited to than others given the kind of software engineering problem
	- The paradigm chosen will affect the design and behaviour of a solution
		- It will impact the structure the modularity
		- The clarity the complexity
		- The lines of code will be impacted
		- How reusable will the code - OOP is suited to this
		- How you manage state
			- Can you access memory in arbitrary addresses
		- Errors - How they are handled and how so like error codes, exceptions how is undefined behaviour defined
- ### To Sum up TLDR
	- Programming paradigm -> programming style
	- Each programming language implements one or more paradigms
	- Choose the right paradigm for the right software problem

#### Lecture 2 - The Main Programming Paradigms
- Imperative
	- Structured (procedural)
	- OOP
	- Concurrent
- Declarative
	- Functional
	- Concurrent
- There are more !!

#### More on imperative
- ![](<../Photos/Pasted image 20250930131438.png>)
- A more detailed example 
	- ![](<../Photos/Pasted image 20250930131523.png>)
	- All this does is print hello world but the point is that assembly is imerative
	- Benefits of it
		- Good performance and low memory footprint
		- Only way to carry out some low level operations like OS or VM
	- The problem with it
		- It is not structured theres no control flow or the idea of functions loops and so on so we spaghetti code you just use jump instructions so you get something like this
		- ![](<../Photos/Pasted image 20250930131953.png>)
		- It becomes very hard to reason about medium sized code
		- Some more examples of imperative languages are FORTRAN COBOL BASIC
- ### Imperative Structured Programming Paradigm
	- In order to write bigger programs we need structured imperative
	- This includes control flow operations and procedures or functions making it easier to reason about large programs
	- ![](<../Photos/Pasted image 20250930132234.png>)
- Examples are ALgol PASCAL Ada C Fortran and most languages are structured for reasons like
	- Their modularity makes it easier to write medium large programs
	- Less complexity and easier to test and debugging

- ### Imperative Object Orientated
	- The key with this is that data and the code is linked by manipulating it into objects
	- This differs to non object orientated where you just call a function out of nowhere in object a function is called given data
	- ![](<../Photos/Pasted image 20250930132645.png>)
	- It has concepts like encapsulation polymorphism
	- Example of this
		- ![](<../Photos/Pasted image 20250930132742.png>)
	- Examples of these are Jva C, C++
	- This style is useful to represent problems with lots of state and operations
		- Like when we need to process a lot of data that can processed as attributes
		- Like games simulators 
		- It helps organising large code bases but can overkill for small programs
- ### Imperative Concurrent Programming Paradigm
	- Here the programmer will use features provided by the language to describe parallel and interleaving operations
	- ![](<../Photos/Pasted image 20250930133120.png>)
	- Key point is that for loop will create threads which themselves will run a bit like recursion
- Example of execution
	- ![](<../Photos/Pasted image 20250930133234.png>)
	- These type of languages describe how execution flows and also how they can share data structures and if they can is this data consistent
	- Used in
		- Distributed Computing and graphic processing

### Declarative Paradigms
- Here the programmer describes the meaning/result of computations
- ![](<../Photos/Pasted image 20250930133511.png>)
- It is clear that HTML and markdown are this type
- These type of languages have a much higher level of abstraction compared to imperative which is closer to the machine model
- In declarative a few lines code can describe complex programs and low levels are ignored
- The downside is code can become convulated and hard to understand
- Examples are HTML SQL XML CSS LATEX
- These are not turing Complete??
- They are mainly useful for document rendering data storage (SQL) and manipulation

### Declarative Functional Programming Paradigm
- The programmer calls and composes functions to describe a program
	- ![](<../Photos/Pasted image 20250930134022.png>)
	- #### Some features of it
		- Functions are first-class/high order they can be passed returned and bound to identifiers
		- Loops implemented with recursion this is useful for traversals
		- Pure functions no side effects it is predictable and self contained
			- It has no side effects it dosent change anything outside itself so no global state
			- This makes it easier to proof test and debug because less state means less chances for mistakes
		- Examples Haskell, Scala, F#
- ### Declarative Concurrent Programming Paradigm
	- Some declarative languages provide ways to describe concurrent operations like Erlang
		- Erlang has something called the actor model
		- This avoids locks and reduces sync complexity
		- Useful for building distributed systems and web services
		- ![](<../Photos/Pasted image 20250930135229.png>)

### There are others
- Like logic Dataflow, Metaprogramming

#### Multi-Paradigm Languages
- Language X can support paradigm Y if that langauge offers the possibility to program in the style defined by the paradigm
- Examples
	- Haskell is functional only no OO style
	- Ocaml is mainly functional but allows OO and imperative constructs
	- C, C++ and others are imperative but allows functional idioms
### It all comes down to Machine Code
- The only language the CPU understands is Machine code which is binary representation of assembly

#### Summary - TLDR
- ![](<../Photos/Pasted image 20250930135726.png>)

### The path with the course
- Start with imperative procedural C
- Then compilation so textual sources like C into machine code
- The OOP programming with C++
- Then functional with Haskell
- Then concurrent with solidilty
