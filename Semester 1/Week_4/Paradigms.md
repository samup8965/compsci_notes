
#### Lecture 1
- We cover how to make a program that is made of multiple source files which is needed for the lab
- So far we have been assuming that this is what happens when we compile
	- ![](<../Photos/Pasted image 20251021110759.png>)
	- But things are more complicated
	- #### The C Preprocessor
		- ![](<../Photos/Pasted image 20251021110834.png>)
		- So right before the source code is compiled into machine code the preprocessor performs textual transformations on the sources
		- It mainly does 3 things
			- It includes header files like stdio.h to access functions data structures and other constructs
			- It expands textual tokens named macros into larger and more complicated bits of source code
			- Conditionally enable or disable some code

#### Header Inclusion
- These are C code files with .h extension and contain what is needed to used foreign libraries
- They should be included in the source file .c wishing to use the foreign code
	- ![](<../Photos/Pasted image 20251021111317.png>)
	- They give you functions from the C standard file
	- So all the preprocessor will do is look for the location in the file an example is /usr/include
	- The second method uses double quotes and this will search for the header in a local directory where you called gcc
	- ![](<../Photos/Pasted image 20251021111747.png>)
	- So again all this is doing is textual substitution
	- ![](<../Photos/Pasted image 20251021111932.png>)
	- Header files so .h should only contain declarations telling the compiler the functions exist do no put function definitions in these files as these go in .c files
	- If the header is included in multiple .c files it will cause multiple definition errors

### Macro Expansions
- So these are textual substitutions based on tokens and they are useful for defining things like compile time contraints
- ![](<../Photos/Pasted image 20251021112517.png>)
- So here the macro is the Array size and this will apply to the loop header and the array declaration and its a single point where we can change it and avoid errors
- As opposed to this which is bad practice
	- ![](<../Photos/Pasted image 20251021112659.png>)
	- We *need  the least possible amount of hardcoded values
- Careful with precedence
	- ![](<../Photos/Pasted image 20251021112948.png>)
	- So you would expect 40 here however its 30 why?
		- So if you think about operator precedence we have 10 + 10 *2 which gives 30
		- So he says always put parenthesis around it to avoid this
- #### Conditional Compilation
	- ![](<../Photos/Pasted image 20251021113259.png>)
	- We define two macros and look that debug mode is defined without a particular value and its goal is to control the activation/deactivation of debug mode
	- Then we encapsulate the debug function with ifdef and endif which basically means
		- Only compile within this if the debug_mode is defined
	- We do the same again if you look at the bottom with verbosity level and we can include other C like comparisons

### Modular Compilation
- This is the process of decomposing a programs sources into several files and compiling a single executable from these sources
- We break down code into several source files for example the linux kernel has more than 56k source files
- So we look at how to break up the program code into well isolated compilation units

#### Closer look into the compilation phase
- ![](<../Photos/Pasted image 20251021114435.png>)
- So there is more to this
- In reality the compiler produces an intermediate format called object files and then we have a tool called a linker which is called by the compiler that transforms object files into executables
- ![](<../Photos/Pasted image 20251021114642.png>)
- First we generate the object fike which you can tell with the -c and this object file is src.o
- Object files are binary files and contain compiled machine code and are not ready
- In the second command we take that object file and make it a an executable file called executable
- ![](<../Photos/Pasted image 20251021115007.png>)
- We then ls and see it there

#### Breaking down the program into Modules
- Suppose we have a hypothetical server application that works like this
- ![](<../Photos/Pasted image 20251021115051.png>)
- This will be pretty big so we need to break this down into several source files
	- We can break this into these three source files
		- - `network.c` contains the code related to networking operations.
		- `parser.c` contains the code to parse the requests received by the server.
		- `main.c` contains the `main` function, initialisation/exit code, and the main server loop
- So what we can do is we can compile all of these into object files and then use the linker to make one executable file called prog
- ![](<../Photos/Pasted image 20251021115303.png>)
- Notice how at the bottom we put them all together

#### APIs in this context
- Each source files exposes a set of functions that can be called from other files which is called an API. This interface should be as small as possible to hide internal module code and data
- Suppose we have a function in network.c and this function is only meant to be called internally within this module there is no reason to give main.c the possibility to call it

- #### How it works in context
	- ![](<../Photos/Pasted image 20251021115823.png>)
	- ![](<../Photos/Pasted image 20251021115848.png>)

#### Using header Files for this Modular Compilation
- To define the Apis exposed by each module that can be called externally we use header files and the #include 
- So lets apply it 
	- he external interface offered by the network module is constituted of 2 functions, `init_network` and `receive_request`, both supposed to be called from `main.c`. The interface offered by the parser module is a single function, `parse_request`, also supposed to be called from `main.c`.
	- We then create one header file per module exporting an interface
		- network.h and parser.h -> its important they only have declarations as they are used in many source files so now we have
	- ![](<../Photos/Pasted image 20251021120406.png>)
	- ### A view of network.h
		- ![](<../Photos/Pasted image 20251021120437.png>)
		- We include a guard
			- If we have header files that themselves have header files that are included in the same build you get double definition errors so just remember to include it
		- This contains everything the world outside the networks need to know in order to use the network interface
	- #### A view of network.c
		- ![](<../Photos/Pasted image 20251021120820.png>)
		- So you must include the header as you need those declarations and then we can define them here
		- The static key words that this function variable remains internal to the function 
- ### We do the same with parser
	- ![](<../Photos/Pasted image 20251021121015.png>)
	- We define request in network.h so we need it
	- and we do a similar thing as before we only expose one function in the header
	- In parser.c we have everything thats internal to that function
#### Now main.c
- ![](<../Photos/Pasted image 20251021121259.png>)
- SInce it calls both we include both headers and finally you can run it
- ![](<../Photos/Pasted image 20251021121334.png>)
	- We do not include headers as these will expanded automatically by the compiler


### Automated Compilation
- So we ask ourselves how do we automate this process 
- We introduce a tool called make which allows us to automate the compilation of programs composed of multiple and potentially many source files
- #### Suppose we
	- ![](<../Photos/Pasted image 20251021121931.png>)
	- Since we just changed parser so we just recompile that that and then we build again wth everything
	- Suppose we update parser.h - well because its included in every source file like parser.c and main.c we need to recompile everything
- #### Representing dependencies in a diagram
	- ![](<../Photos/Pasted image 20251021122234.png>)
	- It can be difficult to keep track of all these dependencies manually to avoid rebuilding the same program each time so theres a tool that does that for you

#### MakeFile
- So we create a file called makefile
- But we need to give it all the dependencies of the files
- ![](<../Photos/Pasted image 20251021122624.png>)
- The general layout is target: dependencies
						- command
- target being the file to build dependices are the files target depends on and the command to run if any dependency is newer than target or its doesent exist
- all: prog - by default so just type make it runs all
	- This will run and it will look at the prog rule next
- prog depends on those object files and if any are missing it will run the command which links them all into a final executable

- Each .o has its own rule where if it dosent exist or changed it runs the command based on its dependenies
- clean removes all build files so that you can start clean

- Make will know if you made any changes and recompile that file 

#### Type Conversion and Casting
- In many situations the compiler performs implicit conversions between types 
- With arithmetic operations it applies integer promotion
- ![](<../Photos/Pasted image 20251021161214.png>)
	- We have three variables all with different integer ranges
	- Because we are mixing char int and long long C has to promote and convert the types
	- So here char_var is promoted to int so it can be added to int var
	- Then the result of that is promoted to long long
	- This implicit conversion is called integer promotion
- #### Integer promotion
	- The key idea behind this is that not information is lost when going from smaller to larger types here is a picture of the ranks
	- ![](<../Photos/Pasted image 20251021161732.png>)
		- #### Promotion rules
			- Same type? So there is no promotion
			- If both operands are signed or unsigned the one with the smaller rank is promoted
			- If the unsigned type has equal or higher rank than the signed one then the signed operand is promoted 
				- ![](<../Photos/Pasted image 20251021162105.png>)
			- If the signed type is wider and can represent all values of the unsigned type then promote the unsigned one to signed
				- ![](<../Photos/Pasted image 20251021162232.png>)
			- If the signed type cant represent all values of the unsigned one both are converted to to the unsigned version of the signed type
				- ![](<../Photos/Pasted image 20251021162338.png>)
	- Need to keep these rules in mind or it can lead to nasty bugs
	- ![](<../Photos/Pasted image 20251021162549.png>)
	- The third rule applies and since unisgned integers cant sotre negatives they wrap around using modulo
	- ![](<../Photos/Pasted image 20251021162916.png>)

- #### Integer Overflows
	- ![](<../Photos/Pasted image 20251021163047.png>)
	- If you see rule 3 applies since the unsigned type is equal or greater to the signed type
	- -1000 gets promoted to unsigned type in our discovery earlier we 2^32 -1000
	- 23 get 4294966296 - in line A we show that in binary
	- but then if you see we are adding this to another large number which for our sake is bigger than 2^32
	- So all that happens is the most signficant bit gets truncated
	- Then because printf actually expects a signed int when that bit pattern being D is passed its interpreted as signed twos complement which gives -101
- #### Integer to Floating-Point Conversion
	- ![](<../Photos/Pasted image 20251021163758.png>)
	- Rule here is that if both operands of the operator are int then the result is int
	- In the first case this rule is met so we get integer division and the decimal is truncated
	- In the second case here is a clearer view
		- ![](<../Photos/Pasted image 20251021163948.png>)
		- So we follow the rules but on the last operation there the divison is promoted to double
	- In the third case since the first operand is a double everything gets promoted
- #### Case 4 garbage case
	- Here the expression is double because of the 25.0 but %d expects int and the binary pattern for a double 9.375 64 bits is different from what %d expects being 32 bits

- #### Implicit Conversion When Passing parameters
	- ![](<../Photos/Pasted image 20251021164335.png>)
	- We have 3 functions that take different parameters
	- In main we have a char and a unsigned long long ull
	- When you call a function if the argument type does not exactly match the parameter type C will implicity convert (promote) the argument to parameters type before passing it
	- FIrst call
		- c gets promoted to int so a turns into ascii value of 97
	- Second call same thing as first but gets promoted to double so 97.000000
	- Third call
		- ull here is 64 bits but f3 expects a 32 bit unsigned int so C will implicty convert the 64 bit into the 32 bit discarding the higher bits so is truncated

- #### Type casting
	- This allows programmers to force a conversion and you do this by writing the target type in parenthesis in front of the expression you want to convert
		- ![](<../Photos/Pasted image 20251021165133.png>)
		- ![](<../Photos/Pasted image 20251021165150.png>)
		- ![](<../Photos/Pasted image 20251021165636.png>)
		- In this example we fix the original issue because since we are converting the unsigned int to int we never get the promotion
- #### Generic Pointers
	- ![](<../Photos/Pasted image 20251021165844.png>)
	- As we know void* is a pointer that can point to any type 
	- However you cannot dereference a void start directly because C does not know what type it points to so you must cast it here is an example
		- ![](<../Photos/Pasted image 20251021170018.png>)
	- So in this example we cast based on what t is which will be from the options

### Debugging
- We have the following buggy program
	- ![](<../Photos/Pasted image 20251021171414.png>)
	- So we have array size of 100 and we call fill array to add values to it
	- So quick explanation
		- If we have even number that evaluates to 0 and then not 0 is 1 and this evaluates to true
		- If the number is even we call update slot now the main issue is we ty to right the index to slot 1000000 giving a seg fault
		- The issue is that you dont get a lot of information on where the issue lies now a seg fault is where you try to write to a memory page that is not mapped to physical memory
- ### We use a tool called GDP
	- To use it we include a -g when we compile
	- ![](<../Photos/Pasted image 20251021172818.png>)
	- Once you have done that you type run and this will indicate the error more clearly
	- You can print values like this
		- ![](<../Photos/Pasted image 20251021173159.png>)
		- ![](<../Photos/Pasted image 20251021173333.png>)
	- When you call gdp run the program will run until you crash here in this case its update slot but you may want to see who called update slot so if you do gdp up you go one call up the call stack and then print values
	- If you try to print the value of a variable that is not in your current call stack you will get random value
- #### Breakpoints with GDP
	- ![](<../Photos/Pasted image 20251021173827.png>)
	- This shows an example of how to put at a breakpoint in the first line of a function in this case he does it at line 18
	- ![](<../Photos/Pasted image 20251021173929.png>)
	- Here we can do it with one line
- GDP conditional breakpoints
	- ![](<../Photos/Pasted image 20251021174557.png>)
	- So this breakpoint is hit under a certain condition

### Case Study HPC - High performing computing
- C is extensively used in HPC because it is fast and this speed is due to many reasons contrary to more high level programming languages like python
- Firstly C is close to the hardware and there are few layers to traverse when calling system function
	- ![](<../Photos/Pasted image 20251021175244.png>)
- With python your script need to run through the interpreter and with java the same with the JVM these things introduce overheads
- Another source of overheads in high level languages like python and java is automatic memory protection and management. For example languages such as Java or Python have a garbage collector that automatically takes care of dynamic memory management tasks 
- It gives the programmer control over the data memory layout

- ### Memory Hierarchy
	- ![](<../Photos/Pasted image 20251021181120.png>)
	- We have registers
		- These are the smallest fastest memory inside the CPU 
		- Data in registers is instantly available for computations
		- Very limited capacity, so you cant store much there
	- Main memory RAM
		- Much larger than registers; stores most of the progra,s data
		- Accessing the data here is much slower and take hundreds of CPU cycles
	- Cache
		- - Intermediate layer between registers and main memory.
		- Smaller than RAM but **faster** than RAM (slower than registers).
		- Holds a subset of the program’s data to speed up repeated access.
		- Data is transferred between RAM and cache in **cache lines**, usually 64 bytes.
		- Designed to exploit **locality**: programs tend to access nearby data repeatedly.
	- High performance computing
		- To maximize performance, you want as much program data as possible to **fit in the cache**, so the CPU doesn’t spend too much time waiting for data from slower memory.
- #### Example
	- ![](<../Photos/Pasted image 20251021181550.png>)
	- We have struct with a char array and integer i and a double d
	- Then we define an array of these structs and so each element is 72 bytes and there N amounts and from the number we can see thats very large
	- Its around 7.2GB of memory
	- Each iteration randomly copies one of the my struct elements into s and the loop runs N times
	- This stresses memory performance
	- #### Why is the program not very cache friendly?
		- If we look at the size we see its 72 bytes which is slightly larger than a cache line which is 64 bytes
		- ![](<../Photos/Pasted image 20251021182023.png>)
		- So most objects will require 2 cache lines from main memory
	- ### How do we fix this?
		- ![](<../Photos/Pasted image 20251021182207.png>)
		- We reduce the size of the structure to be equal to that of a cache line more precisely we reduced slightly the size of the string so that it fits into 64 and we use this key word attribute to make sure its alligned to a cache line
	- ![](<../Photos/Pasted image 20251021182343.png>)

#### C Standard library
- We discuss the implementation of the C standard library which is the implementation of the functions declared in
	- `stdio.h`, `stdlib.h`
	- This is very difficult to study so instead we look at a simpler C standard Library named Musl
- We take a brief look at how the libc works and why it makes sense for it to be written in C
- The main job of the C library is to interface the application with the operating system and to study this we will see how musl implements the function printf
- But first we need to understand how the C library request services from the OS through system calls

- #### System calls
	- Letting application access the hardware dirctly is too dangerous. So applications use system calls to ask for services from the kernel which is the only privileged entity that can directly manipulate the hardware to do things like reading and writing from/to disk sending and receiving packets to from network card, printing to the console
	- These syscalls are rarely made directly by the user code the prorgrammer calls functions from libc which then makes sysCalls
		- If we look at the implementation for this we will see write syscall or some varaint of it
	- When these syscall are made what happens under the hood is that there is a world switch of the CPU execution state from user mode to privileged mode

#### System call Application Binary Interface
- On Intel x86-64 an application wishing to issue a linux system calls uses the following machine instructions
	- ![](<../Photos/Pasted image 20251021184540.png>)
	- I deem the rest of this topic irreleveant but in case its not watch the last lecture Case 2

- #### Stuff from quiz
	- ![](<../Photos/Pasted image 20251022110056.png>)
	- Because only file2 was changed we need to recompile file 2 and then relink its important we relink at the end
- ![](<../Photos/Pasted image 20251022110212.png>)
- In the notes theres a picture of the phases and in there it says that the compiler + preprocessor produces object files
- But the preprocessor on its own just does the textutal transaformations so its still a source file
- ![](<../Photos/Pasted image 20251022110552.png>)
	- What this is saying is that C and C++ dont automatically checks for things like are you accessing inside the bounds of an array or is this pointer valid 
	- ![](<../Photos/Pasted image 20251022110801.png>)
	- While in python
		- ![](<../Photos/Pasted image 20251022110820.png>)

![](<../Photos/Pasted image 20251022111636.png>)
- Key points is that you cant compile .h file headers these are included by the preprocessor so you do not need to explicitly show them
- Another thing the order in which you compile .c files does not matter when you are using separate compilation with object files
- Since we are not linking yet it does not matter just needs the function declarations to know the types of function you call
- Hence both orders are correct here 