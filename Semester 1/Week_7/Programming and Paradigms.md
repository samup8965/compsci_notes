#### What is part 2 all about?
- Any program written in a programming language must b translated before it can be executed
- This translation is typically accomplished by a software system called compiler
- This will be an introduction to the principles and techniques used to perform this translation called compilation and the issues that arise in the construction of a compiler
- There is theory with engineering 



- #### What is a compiler
	- A **compiler** is a program that **translates source code** written in one programming language (called the **source language**) into another language (called the **target language**), usually **machine code or bytecode** that a computer can run directly.  
	- It performs this translation before the program runs, ensuring the meaning and behaviour of the original code are preserved
	- Source program -> compiler -> target program
	- #### Note
		- You could have compilers that translate from one language to another like C++ -> C
		- So from one version of a language to another version
		- Or even from one language to the same language
			- May need to deal with different versions or standards of the same language
- #### What is an interpreter
	- An **interpreter** is a program that **reads and executes** the source code **line by line** (or statement by statement), instead of translating the whole program first.
	- In short
		- An interpreter runs your code directly, executing it as it reads it.
- #### Some principles of Compilation
	- The compiler must preserve the meaning of the input program
	- Improve the source code in some way (optimise it)
	- Depending on the setting of the compiler we may have different targets such as
		-  Speed of Compiled code
			- For computationally demanding applications
		- Space (size of compiled code)
			- For embedded devices or smart phones
		- Feedback (information provided to the user)
			- Used by first year students to learn a language so we want good feedback
		- Debugging (transformation obscure the relationship source code vs target)
			- Links well with debugger
		- Compilation time efficiency (fast or slow compiler)
			- The action of compiling is as fast as possible
	- It is not possible to address all of these at once 
		- Having one may reduce the other
- #### Qualities of a Good compiler
	- Generates correct code -> first and foremost !
	- generates fast code
	- conforms to the specifications of the input language
	- copes with the essentially arbitrary input size, variables
		- So cannot be the case that it cannot compile a program more than 1000 lines
	- compilation time (linearly) proportional to the size of the source
	- good diagnostics (messages)
	- consistent optimisations -> follows clear methodology
	- works well with the debugger
- #### Why study compilation technology?
	- Success stories
		- Applies theory to practice
		- Enabled proliferation of programming languages
	- Ideas from different parts of computer science are involved
		- AI: Heuristic search techniques; greedy algorithms - Algorithms: graph algorithms - Theory: pattern matching - Also: Systems, Architecture
- #### Uses of Compiler Technology
	- Primary use: Program Translation
		- **Translating high-level programs to object code**
			- Binary translation
			- Hardware synthesis
			- Other program translation tasks
	- Optimization for Computer Architectures
		- - Improve program performance
		- Account for hardware parallelism
		- Architecture-specific optimizations
	- Automatic Parallelization and Vectorization
		- Compilers can automatically transform sequential code to take advantage of:
		- Multi-core processors
		- SIMD (Single Instruction, Multiple Data) operations
		- Parallel execution patterns
	- Interpreters
		Building interpreters for various languages:
		- Python, Ruby, Perl
	- Security applications
		- **Java VM compiler analysis:**
		- Proves "safety" of Java code
		- Type checking and verification
	- Text formatters
	- #### What is the key?
		- Ability to extract properties of a source program (analysis) and transform it to construct a target program (synthesis)
- #### Advantages of compiler
	- A compiler produces code that runs faster
- #### Advantages of an interpreter
	- Portability
		- Interpreted programs can often run on **any system with the same interpreter**, without needing to be recompiled for different hardware or operating systems. This makes them **easier to share and use across platforms**
	- Debugging -> everything is executed line by line
	- Simplicty
- #### Some examples
	- C is typically compiled
	- Python and PHP are typically interpreted
	- Java is compiled to bytecode which are then interpreted


### Structure of a Compiler
- Source code -> Front end -> Intermediate Representation -> Back-End -> Target Code
- ![](<../Photos/Pasted image 20251111124122.png>)
- #### Front end - Analysis of Source Language
	- Recognizes legal and illegal programs and reports errors
	- Understand the input and collects its semantics in an IR
	- Produces IR and shapes the code for the back end
	- Much can be automated
	- O(n) -> Linear time
- #### Back End -> Target 
	- Chooses instructions to implement each IR operation
	- Translates IR into target code
	- Needs to conform with system interfaces
		- Be aware of target processor or where target code will execute
	- Most of the backend is more about engineering and solving these hard problems
	- A challenge is that this is a problem we do not know how to solve in less than exponential time so NP complete
- #### Little bit on IR
	- The way we write our programs isnt the best way for the compiler to perform these operations so IR makes it easier to analyse and optimize
- #### What is the implication of this separation in building a compiler for say a new language
	- Well its provides modularity and reusability 
		- ![](<../Photos/Pasted image 20251111125340.png>)
	- #### Efficiency gain
		- Without IR -> (monolithic approach)
			- Each combination requires a completely new compiler
			- So 4 compilers multipled by 4 target platforms = 16 separate compilers
		- With IR -> Modular approach
			- 4 front end + 4 back ends = 8 components
			- These 8 components produce all 16 combinations!
		- IR responsibility
			- It is a platform independent representation
			- Standardized operations
		- With this we have a marketplace where developers could mix and match these components
- #### General Structure
	- ![](<../Photos/Pasted image 20251111130435.png>)
- #### Front end phases
	- These have a clear sequential Order
- 1. Lexical analysis
	- Reads the source which is -> (collection of characters)
	- Groups charachters into words or tokens
- 2. Syntax analysis
	- Checks if tokens are syntactically correct
	- Produces an abstract syntax tree to show a graphical representation of the program structure
- 3. Semantic analysis
	- Check errors related to meaning
	- Example: is a variable declared?
- 4.
- Intermediate code Generation
	- Often looks like the abstract syntax tree 
	- Produces intermediate code for synthesis
- #### Back end phases
	- These are iterative, Not fixed order
		- Intermediate code optimization
		- Code generation
		- Additional optimization
		- Further code generation
		- Sequence repeats as needed

#### Lexical analysis
- ![](<../Photos/Pasted image 20251111131610.png>)
- The output of this is called a token which is a pair of the form <type, lexeme> or <token_class, attribute> example in the picture
- Need to record each id attribute: keeps a symbol table
- It will eliminate white space comments, indents
- Speed is important here -> use a specialized tool like flex which is a scanner generator that recognizes lexical patterns in text

#### Syntactic Analysis (parsing)
- Imposes a hierarchical structure on the token stream
- This hierarchical structure is usually expressed by recursive rules
- **Context-free grammars** formalize these recursive rules and guide syntax analysis
- It produces an AST - a graphical representation of the program structure
- #### Example of grammar
	- ![](<../Photos/Pasted image 20251111132209.png>)
	- Order of operations 
	- How parentheses group expressions
	- Recursive nature
- #### Example output
	- ![](<../Photos/Pasted image 20251111132327.png>)
	- Here the leaves are the elements and everything else are the operations

- #### Use of ASTs
	- An abstract Syntax Tree is a more useful data structure for internal representation -> compressed version of the parse tree
	- ASTS are one form of the IR
- Once we finish with syntax analysis we get rid of the extra symbols
	- ![](<../Photos/Pasted image 20251111132919.png>)

#### Semantic Analysis (context handling)
- It collects context (semantic information)
- Checks for semantic errors
- Annotates nodes of the tree with the results
- Examples
	- Type checking: Report an error if an operator is applied to an incompatible operand
		- - Example: `"hello" * 5` (can't multiply a string by a number in most languages)
		- Example: `int x = "text";` (assigning string to integer variable)
	- Check if a variable is properly declared
		- - - Example: Using `y = x + 1;` when `x` was never declared
	    - Example: `int x; int x;` (declaring the same variable twice)
	- Name related checks
		- - Example: Function name conflicts (defining two functions with the same name)
		- Example: Scope violations (accessing a variable outside its scope)
		- Example: Using a function name as a variable name
- This is now the end of the front-end 


#### Internal representation
- The internal representation may not be one representation
- Different compilers argue for different IR
- A criterion for the level of generality: it should be straight forward to generate the target code from the intermediate representation chosen
- Example
	- ![](<../Photos/Pasted image 20251111133515.png>)
- #### Code optimization - middle end
	- Modern compilers apply lots of aggressive and interesting optimizations leading to a three part structure
	- Leading to a three part structure
		- ![](<../Photos/Pasted image 20251111134104.png>)
	- The goal with it is to improve intermediate code and the effectiveness of code generation and the performance of target code

- #### Code generation
	- Takes the intermediate representation so say the AST onto a linear list of target machine instructions in a symbolic form
	- #### Problems that need to be solved
		- Instruction selection: a pattern matching problem
		- Register allocation: each value should be in a register when it is used (but there is only a limited number): NP-Complete problem
		- Instruction scheduling: take advantage if multiple functional units: NP-Complete problem
	- Target, machine-specific properties may be used to optimise the code
	- Machine code and associated information required by the Operating system are generated


LLVM is a compiler Infrastucture
Compilers have influenced the development of programming languages
- ![](<../Photos/Pasted image 20251111135549.png>)

- Advancements in compiler technology have influenced the way that programming languages are designed 

- ![](<../../Semester 2/Photos/Pasted image 20260402125515.png>)
- line 6 -> semantic analysis will catch this in fact anything that is undeclared will be caught by semantic analysis
- line 7 -> semantic
- Line 7 -> } -> syntac
- line 8 -> Is actually lexical analysis since we have an underscore in a number the lexer checks will fail because the charachter _  is not allowed inside a number token 
- line 9 semantic

