 - We talk about the middle end which is the last part of the front end 
- We convert the input to an intermediate representation


- #### Introduction
	- ![](<../Photos/Pasted image 20251203124556.png>)
	- The parse tree created from syntax analysis can be used a basis of the compilers intermediate representation
	- The internal representation is the main vehicle that the compiler will use to generate code
		- Generating code is always going to be more difficult than analysing code
		- For this reason it is important that the intermediate representation (IR) for short is a convenient representation for the compiler
		- However before this point we ask ourselves have we finished with the analysis and detection of all possible errors
			- ![](<../Photos/Pasted image 20251203125309.png>)
			- Even though the front end is finished there may still be errors present but these errors are not syntax errors so context free grammar cannot find them
			- So the syntax is fine but there may be some semantic errors
- #### Beyond Syntax
	- Some questions we may still need to ask in the front end
		- ![](<../Photos/Pasted image 20251203125409.png>)
		- Non of these are to do with syntax
		- Focusing on the type checking this saying if x and y are integers then the result is an integer
		- But the compiler must check this
			- Checking whether operations are applied to compatible types
		- The second to last one is interesting when we set f to 15 depending on the type of f determines the 15 literal so it could be an integer or a float
		- Last one if we have a function if its called with two identities we need to ensure that its called everywhere with that signature
- #### Type Systems
	- ![](<../Photos/Pasted image 20251203130819.png>)
	- When we say a type is a set of properties associated with it I mean
		- int: whole numbers and supports +, -, *, /
		- string: text, supports concatenation, length
		- boolean: true/false, supports logical operations
	- All of these types are known as the type system so primitive types and custom classes
	- Type checking
		- We assign or infer types for expressions and check they are legal
		- Components of a type system
			- Base types so built in primitives
				- ints chars, booleans
			- Rules for
				- Constructing new types like arrays,objects
				- Determining type equivalence (are two types the same)
				- Inferring types from expressions
	- When does type checking happen
		- It could be statically so at compile time
		- It could be dynamically so at run time
		- This depends on the design of the language and how its implemented
	- It shows a table of an how different types interact with +
	- #### Declare before use
		- So you declare it first then use it
			- Then type inference is simple because you explicitly stated the type
			- But if you did just x=5
				- Then type inference because the compiler must deduct from context
				- So the real challenge is with languages like python and javaScript
- #### Dealing with context-sensitive questions
	- ![](<../Photos/Pasted image 20251203132320.png>)
	- The questions we referred to in slide 4 are part of context-sensitive analysis (semantic analysis)
		- These answers depend on values, not syntax
		- questions and answers have non-local information
			- While syntax analysis is local we just check if a sentence is valid and if it is we carry on to the next one
			- While with semantic we need to check definitions in other parts of the program, how function calls have been used
	- We must now use a context sensitive grammar
		- So we could try to encode all these rules into formal grammar
		- The problem with that is its very difficult, rules become massive and unmanageable like declaration before use
	- We use attribute grammars
		- These are a formal method for doing semantic analysis and they extend context free grammars by attaching extra information to grammar symbols -> but not used extenisibly
	- We could use ad hoc techniques ( improvised used as needed or made for this specific situation instead of systematic general approach)
		- We use symbol tables (*engineering techniques no formalism*)
- #### Symbol tables and their key ideas
	- ![](<../Photos/Pasted image 20251203133716.png>)
	- Its a central data structure that keeps all information about identifiers like variables functions arrays classes
		- It stores things like their name, type, where it was declared, scope
		- Could be one or many
	- it is first created during lexical analysis
	- And we have it for compilation
		- Every time we need to check something about variable a we just go to the symbol table
	- Bullet 3
		- When the parser is building the parse tree using grammar rules (productions) you attach code snippets that run whenever the rule is used so here is a picture of the first example
			- ![](<../Photos/Pasted image 20251203134434.png>)
		- A visual summary
			- ![](<../Photos/Pasted image 20251203134528.png>)
		- So each grammar rule has associated code that executes to verify semantic correctness
	- Bullet 4
		- We can put any code we want in these semantic actions not just simple checks
- #### How the symbol table is populated
	- ![](<../Photos/Pasted image 20251203134850.png>)
	- So its populated as early as lexical analysis
		- The compiler at this stage breaks things down into tokens like identifiers numbers keywords strings
		- When the compiler detects and identifier it may immediately add it to the symbol table
	- What can be added early?
		- Variables names
		- constants like integer literals, real literals
		- function names
		- strings
		- source code labels
	- What information do we need about each item
		- The name of them
		- The type
		- Location of declaration 
			- So where it was declared and in which scope
		- Storage
			- how many bytes the variable needs
			- its memory address or offset
			- how its stored heap/stack
		- Some extra things
			- like for arrays the dimensions
			- functions the parameter list
			- record/classes fields and types
	- We may have multiple symbol tables internally but we do not worry about implementation here
	- One thing we do need though is since its accessed frequently, efficiency of access is critical

- #### Organising the symbol table
	- ![](<../Photos/Pasted image 20251203135707.png>)
	- In practice hash tables are used 
		- hash functions maps all names to integers and this integer is an index to the table 
			- This could be O(1) depending on the hash function with good mapping
			- We do need some policy to handle collision clashes 

- #### Hash Tables -> an Example 
	- ![](<../Photos/Pasted image 20251203141346.png>)
	- Again the implementation here is quite simple add the ascii values and then mod by 12
	- If we get a collision each value in the hash table is a pointer to the start of a linked list which here he called bucket hashing its the same as chaining really
	- The other way is called linear rehashing which is linear probing
		- You try the next index and if thats occupied you try the next. Another name for it is open addressing
	- Why picking the hash function matters
		- A poor hash function will send to many names to the same index and it creates a long collision chains
		- While a good hash function spreads names uniformly across the table


- #### Other issues
	- ![](<../Photos/Pasted image 20251203142532.png>)
	- One of the hash functions he says is to split the name into 4 byte chunks
		- XOR the chunks together and take the modulo of 2048 and this is the size for the symbol table
	- For example
		- ![](<../Photos/Pasted image 20251203143013.png>)
	- The issue is that names that differ by only one character will have similar will have very similar hash values and XOR padded bytes creates patterns
	- ![](<../Photos/Pasted image 20251203143133.png>)
	- XOR is commutative so different orderings produce the same result
- #### Lexical scoping
	- Lexical scoping means different parts of a program can have independent name spaces where the same name means different things
	- However for symbol tables which x is visible at each point which is the current x?
	- #### Two appraoches
		- Single global symbol table
			- X_global
			- x_foo
			- x_block
			- So all of the x,s in different namespaces
		- This is simple to implement but it wastes memory
			- It keeps local variables after function ends and it must track scope manually
		- Symbol table per scope so
			- Global symbol table
			- Function foo symbol table
			- Block symbol table
			- This is efficient but its more complex and must manage multiple tables
- We conclude on the last part of front end


#### Video 2
- ![](<../Photos/Pasted image 20251203155037.png>)
- So at this point we have gone through lexical analysis syntax analysis and semantic analysis
- Now we know that there are no errors the compiler needs to convert it to a convenient intermediate representation
- Some requirements
	- Easy to generate
	- Easy to manipulate
	- Cost of manipulations
- This representation needs to include information about
	- The facts about the program
	- the variables -> the symbol table
	- The structure of the code -> checked by syntax analysis
- A distinction between internal representations
	- An internal representation to represent the code
	- An internal representation to capture properties of the code that may be useful for analysis


- #### Taxonomy of Intermediate representations
	- ![](<../Photos/Pasted image 20251205130228.png>)
	- Taxonomy means a system for classifying or categorising things
	- Categories of IRs to represent code by structure
		- Graphical (structural): such as trees
			- Close to source code
			- node and edge structures tend to be large
			- Basically taking the parse tree in syntax analysis and creating a intermediate representation
		- Linear: pseudo-code for some abstract machine:
			- large variation
			- close to target code
		- Hybrid: combination of the above
	- Auxiliary (mostly graphical) representations may be used to capture properties of the code (but not the whole code)
	- There is no universally good choice for IR it depends on the goals of the complier
	- There is no well defined theory for this that applies for all compilers

- #### Moving from parse trees -> abstract syntax trees
	- ![](<../Photos/Pasted image 20251205130604.png>)
	- So moving from parse trees to an intermediate representation
	- We do not want parse trees because they have lots of unnecessary information
	- How do we convert it to an abstract syntax tree?
		- traverse the tree in postorder
		- remove the non terminal symbols
		- We get the result up top


- #### Abstract Syntax trees
	- ![](<../Photos/Pasted image 20251205130932.png>)
	- It can easily be generated from syntax analysis
	- It is well documented over the years
	- Easy to generate the source code so to generate the code from the AST we do an inorder traversal
	- We can create multiple versions of AST for statements
	- However traversals and transformations are pointer intensive

- #### Linear representations and Three-address code
	- Three address code is a term used to describe many different representations: each statement is a single operator and at most three operands
	- ![](<../Photos/Pasted image 20251205132004.png>)
	- This is a compact from, makes intermediate values explicit, resembles many machines
	- There are some storage considerations 
	- Maybe the order in which we do things
	- Should not worry too much on quadrupes and indirect triples
- #### Other linear representations
	- Two address code
		- This is more compact
		- Single operator and at most two operands
	- One address code
		- called stack machine code useful where space is premium
	- ![](<../Photos/Pasted image 20251205132703.png>)
	- Used in byte code interpreters in java

- #### Auxiliary Graph representations
	- These can be useful for analysis and optimisations
		- ![](<../Photos/Pasted image 20251205132816.png>)
		- These do not represent the full code but the properties
		- Control flow graph -> models the way the code would look like as a result of conditional or loop statements
			- A node -> A basic block which is a straight line of code. This executes all instructions no matter what as there is no if or loops so like a sequence
			- Edge is a transfer of control between basic blocks
			- That way we capture loops if statements case goto
		- Data Dependence graph: encodes the flow of data
			- Node is a program statement
			- Edge connects two nodes if one uses the result of the other
			- Useful in examining the legality of program transformations
		- Call graph
			- shows dependences between procedures
			- Useful for interprocedural analysis

- ![](<../Photos/Pasted image 20251205133328.png>)
- Live sessions check the lecture


- #### High level Code optimisations
	- Once the intermediate representation is in place, the compiler may try to apply a series of optimising transformations 
	- We want to improve program performance as the way we write the code is not technically the most optimal way to execute it
		- Reduce the size of the code, power consumption
	- #### Main issues
		- Legality
			- it must preserve the meaning of the program
			- Externally observable meaning may need flexibility
		- Benefit
			- must improve performance on average or common cases
			- Predicting program performance is often non -trivial
		- Compile-time cost justified: list of possible optimisations is huge !

- #### Optimising Transformations
	- 

![](<../Photos/Pasted image 20251205134841.png>)
- IR level is more common than source level as source level is idealistic and difficult
- What is more common is more machine independent transformations


#### Classifying Transformations
- ![](<../Photos/Pasted image 20251205141317.png>)

#### Some transformations
- ![](<../Photos/Pasted image 20251205141801.png>)

- #### Examples
	- ![](<../Photos/Pasted image 20251205141925.png>)

- #### Loop transformations
	- ![](<../Photos/Pasted image 20251205142000.png>)

- #### Summary
	- ![](<../Photos/Pasted image 20251205142029.png>)