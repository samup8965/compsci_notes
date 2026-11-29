#### What are the Pros?
- Low level close to the hardware lots of freedom for the programmer to manipulate the machine
- Fast, low memory footprint
- Portable
- Established popular syntax
#### What are the Cons
- programmer freedom comes at a cost: a large area for making mistakes
	- Lack of memory safety; risks of undefined behaviour at runtime

Lots of software is built with C - Linux IOS GCC python, Ruby, php

#### Hello world
- C is a compiled language - need to transform the source code into an executable program
- ![](<../Photos/Pasted image 20251006121732.png>)
- - #include to get access to functions from external libraries
- main function will run first when the program is executed
	- return an int integer and takes no paraeters
	- Has two statements in C statements end with ;
- printf used to print text
- return to go back to the calling function and exit if returning from main

#### View on the Compilation
- ![](<../Photos/Pasted image 20251006122000.png>)
#### When trying to fix errors
- If you get compilation errors you should try to fix them in the order they are reported
- ![](<../Photos/Pasted image 20251006122058.png>)

#### Compilation: Warning and Errors
- Errors are unrecoverable
	- When we say unrecoverable it means that the compiler cannot recover and continue building the program until you fix the error
- Warnings given may indicate a problem
	- In fact errors almost always indicate a problem and you should fix them
	- Some warnings are picky ones and these are disbaled by default you could enable them with -Wall -pedantic flags
		- He recommends that this is very very picky instead use -Wall
#### Comments
- Can just /* */
- Or in chunks 
	- ![](<../Photos/Pasted image 20251006122721.png>)

### Variables, Types, Printing to the Console
- Example
	- ![](<../Photos/Pasted image 20251006122949.png>)
- Conventions with naming
	- They should start with a letter or a underscore
	- ![](<../Photos/Pasted image 20251006123046.png>)
- ![](<../Photos/Pasted image 20251006123113.png>)
	- You can see how we declare and then set
	- Syntactic shortcuts which are similar to python
- There is a difference between i++ and ++i
	- Look this up 
	- But this detail is not too important for the course

## Types
- They help with the compiler with two things
	- At build time the compier checks the validity of operations on the variable based on its type
	- The type defines the amount of space in memory allocated for a variable by the compiler
		- Theres only 3
			- integers
			- floating point numbers
			- characters
- Types: Memory Storage
	- ![](<../Photos/Pasted image 20251006123549.png>)
- Use single quotes for charachters and floats are as you expect

Arithmetics mixing integers and floats
- ![](<../Photos/Pasted image 20251006123657.png>)
- When you add ints and floats they get evaluated into floats
- But if the variable is stored as an int like in the 5th line then the addition will be truncated
- While in the lines above they dont

#### More types, Qualifiers
- ![](<../Photos/Pasted image 20251006123850.png>)

#### Sizeof
- We use sizeof to get the exact size of a type on a given machine
- ![](<../Photos/Pasted image 20251006124040.png>)
- We need to know this to avoid overflow errors if you go over your program will go into undefined behaviour 
- So knowing your sizes is important

#### Printing stuff to the console
- It accepts one or more arguments
	- The format string (mandatory)
	- Optionally a list of variables whose values should be printed, replacing markers (e.g %d in the format string)
- #### Examples
	- ![](<../Photos/Pasted image 20251006124417.png>)
	- Use the right marker beacuse the compiler will just run this blindly
	- The binary interpretations are very different 
- #### Some examples
	- ![](<../Photos/Pasted image 20251006124613.png>)


- #### Lecture 5 Arrays Strings and Command Line Arguments
	- ![](<../Photos/Pasted image 20251008095035.png>)
	- Not much to note here pay attention to formatting stuff as that is new the formatters are replaced with the integers
- #### 2D Arrays
	- ![](<../Photos/Pasted image 20251008095202.png>)
	- Size 3 by 2 array and these are also layed out contiguously 
	- Static initialization allows you not put the first dimension
		- ![](<../Photos/Pasted image 20251008095347.png>)
		- SO for one dimensions we put nothing
		- For two dimensions we omit the rows
- #### Strings
	- String C is an array of characters that end with /0 end of string character marker
	- So we consider its space in memory when we make strings
		- ![](<../Photos/Pasted image 20251008095556.png>)
		- Also stored contiguously 
- #### Command line arguments
	- ![](<../Photos/Pasted image 20251008095706.png>)
	- Makes a point that we are calling the program gcc with the argument being our program there are 3 arguments there
- ![](<../Photos/Pasted image 20251008095756.png>)
- argc - tells us the number of command line arguments
- argv bi dimensional character array. An array of strings containing the command line arguments
- Here we print them.
- We can see it as an array of strings or a two dimensional charachter array 
- ![](<../Photos/Pasted image 20251008100049.png>)
- Notes that if you try to print two arguments but only put one the program will still run just that null will show
- If you put no arguments
	- ![](<../Photos/Pasted image 20251008100151.png>)
	- You get a memory error which means we are reading something in memory that we should not
- #### Conversion of command line arguments
	- If you want to operations with these argumlfents maybe treat them as numbers you need to convert them
	- ![](<../Photos/Pasted image 20251008100411.png>)

#### Conditionals and Loops
- Very basic same as Java
	- ![](<../Photos/Pasted image 20251008100738.png>)
- Bear in mind we have no booleans in C so we use 0 as false and true for everything that is not 0
- We have the standard not or and and operators too
- ![](<../Photos/Pasted image 20251008100931.png>)
- Operator prescedence - normal order
	- not
	- and 
	- or
- #### Switch Statements
	- To avoid long ifs we can use a switch statement again same as java 
	- ![](<../Photos/Pasted image 20251008101101.png>)
	- Dont forget the breaks
	- the switch condition type must match the type in case too
- #### While loops
	- ![](<../Photos/Pasted image 20251008101157.png>)
	- Standard while and do while loops where while does the check before running while do while runs and then does a check
	- ![](<../Photos/Pasted image 20251008101351.png>)
	- This creates an infinite loop because 1 will always be true
- #### For loops
	- Similar to java again
		- ![](<../Photos/Pasted image 20251008101504.png>)
		- Quick point
			- the init statement is ran before the first iteration then the condition is checked
			- The the body is ran
			- then the update statement is ran
- Break statements exit loops
- Continue just goes to the next iteration

- #### Nested loops and arrays
	- ![](<../Photos/Pasted image 20251008101752.png>)
	- Just says that its good to loop through 2d arrays
- #### Command line arguments
	- We can fix the error before where we hard coded the number of command line arguments now we can make sure we do not get memory errors
	- ![](<../Photos/Pasted image 20251008101934.png>)
- ![](<../Photos/Pasted image 20251008102020.png>)
- Here he shows that we can use argc as a way to validate the users input and use a print and help that explains to a user how to run the program - this will give you a help message shown above

- ![](<../Photos/Pasted image 20251008102202.png>)
- Makes a point about braces then when you omit them only one line is considered by the compiler
- Also the ambiguity in the second example we do not know which if the else belongs too


#### Functions
- ![](<../Photos/Pasted image 20251008102338.png>)
- Quite similar you declare the function with its return type then name then parameters then the function body between the braces
- abscence of return we can use void
- #### Function calls
	- ![](<../Photos/Pasted image 20251008102508.png>)
	- Passed by value and not by reference so each function call gets a local copy and wont change the original
	- FOr example we pass x to the function but if we print x after it will still be 10 
- #### Forward declaration also known as prototype
	- ![](<../Photos/Pasted image 20251008102733.png>)
	- We can have the function declaration and then we can also define it elsewhere too
	- This forward declaration just tells the compiler what the function looks like and it allows you to call a function before defining it
- #### Variable Scope and Lifetime
	- ![](<../Photos/Pasted image 20251008102957.png>)
	- These are declared outside of functions and so can be declared and read anywhere in the source fine
	- This has many issues the main one being it makes it harder to reason about the program since it can be edited anywhere
- #### Locals
	- ![](<../Photos/Pasted image 20251008103212.png>)
	- Here the i variable is local tot he for loop in the code it has been commented out but that would lead to an error
	- The second works because we initialised it outside the loop and so j exists in the entire score not just j

- #### Custom Types and Data Structures in C
	- We use typedef to alias a specific type 
		- ![](<../Photos/Pasted image 20251008103442.png>)
		- Then  my_int will stay like that throughout
- #### Structs
	- ![](<../Photos/Pasted image 20251008103558.png>)
	- We can use struct to define a data strcuture with named field
		- This creates a blueprint for a "person" that has a name a height and a weight with corresponding data types
	- To refer to it we need to use struct person (variable name)
	- To access individual field we use . notation 
	- strcpy - used to copy a string into the name array
		- We cant assign a string to an array
	- Theres also a shortcut syntax where we initalize all fields together at one
- #### Memory of structs
	- ![](<../Photos/Pasted image 20251008104137.png>)
	- Stored contiguously but the compiler may insert padding so it read more efficiently
- #### Type Def with structures
	- If we declare a struct with a weird name 
	- Then we want to make a variable that type of struct under a different name we can use type def
	- ![](<../Photos/Pasted image 20251008104425.png>)
- #### Enumeration
	- This allows you to create your own list of named integer constans do you can use meaningful names instead of raw numbers
	- Under the ENUMS are just integers 
		- ![](<../Photos/Pasted image 20251008104800.png>)
		- Useful in switch statements too
			- ![](<../Photos/Pasted image 20251008104853.png>)
	- Typedef with enums
		- We have to write enum everytime we want to use it
			- ![](<../Photos/Pasted image 20251008105004.png>)
		- While with typedef we can give a name and drop the enum
		- ![](<../Photos/Pasted image 20251008105039.png>)
- #### Some stuff from the quiz
	- Chars are 1 byte the sizes of the others are in notes above
	- long unsigned depends on the system
	- #### Standard intel x86 64 bit CPU sizes
		- ![](<../Photos/Pasted image 20251008124733.png>)
- #### Question ![](<../Photos/Pasted image 20251008125103.png>)
- It passes the initial check check because the name of the file counts as an argument so x = 0
- !x = 1
- so it returns 12
	- Nope it dosent even compile

- #### Correct qualifiers
	- ![](<../Photos/Pasted image 20251008125924.png>)
	- ![](<../Photos/Pasted image 20251008125937.png>)
- ![](<../Photos/Pasted image 20251008130222.png>)
- Start with rows then columns I did columns then rows
- so third row second column
- ![](<../Photos/Pasted image 20251008130357.png>)
- Trace carefully its 0 2 4 6 8
- ![](<../Photos/Pasted image 20251008130605.png>)
	- gcc is the compiler
	- comp.c is the source file
	- -o comp
		- tells gcc to name the output like this 
		- comp is the name of the compiled executable

![](<../Photos/Pasted image 20251008131300.png>)
- Notice how y is declared inside the if block as a local not in the main even if you run the if it still wont detect it
- So it just wont compile it

- ![](<../Photos/Pasted image 20251008131730.png>)
- Either use the forward declaration 
- or just place the entire function before

#### Stuff from programming exercises
- main typically returns int and if you return 0 this means sucessfull execution



