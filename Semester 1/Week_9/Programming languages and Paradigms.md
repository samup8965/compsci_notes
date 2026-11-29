- This will be about syntax analysis also known as parsing

- After lexical analysis the characters have been grouped into tokens
- Now syntax analysis will try to understand if these tokens are syntactically correct -> the right order and form valid sentences

- #### Reminder
	- ![](<../Photos/Pasted image 20251126145244.png>)
	- Makes a reminder that regular expressions cannot express all languages and some examples in the picture
		- Balanced parenthesis 
		- Set of all 0s followed by an equal number of 1s
			- They do not have memory so cannot do it
	- A non terminal symbol cannot be used before it has been fully defined
- #### Chomskys hierarchy of Grammars
	- Phrase structured grammars are essentially natural languages so the language we use
	- Context sensitive are less powerful but have a constraint which is the number of symbols on the left must be <= the number of symbols on the right
	- In context free grammars -> the left hand side symbol must be a non terminal symbol
	- In regular grammars
		- We allow rules of a very particular form. They are very constrained. They are good at describing and discovering patterns but not much else
		- As we can see they are the most restrictive
- Hence we need something more pwerful and we use context free grammars

#### Expressing Syntax
- ![](<../Photos/Pasted image 20251126150001.png>)
- This is revision from last week
- When we use the rules to produce sentences we also call them Sentential forms
- Interesting note the process of discovering a derivation which is the sequence of rewrites for some sentence is called parsing

#### Derivations and Parse Trees
- Derivation -> a sequence of derivation steps 
	- At each step we choose a non terminal symbol to replace
	- Different choices can lead to different derivations
- We only care about two types 
	- Leftmost derivation- -> at each step replace the leftmost non-terminal
	- Right most derivation -> at each step, replace the rightmost non terminal 
	- We do not care about randomly-ordered derivations !!
- A parse tree is a graphical representation for a derivation that filters out the choice regarding the replacement order
	- What I mean is it shows the structure for any derivation order whether its left or right or random the all produce the same parse tree
- ![](<../Photos/Pasted image 20251126150822.png>)

- ![](<../Photos/Pasted image 20251126151055.png>)
Ill do it on one note

Having gone through the trees there is a difference when you draw them out
- The operator at the top of the tree will get evaluated last so when you do leftmost you get multiplication first then subtraction
- While with right most you get subtraction then multiplication which is wrong
- Since the grammar lets you build either tree its ambiguous

Here is his version of the explanation
- ![](<../Photos/Pasted image 20251126152946.png>)

#### More on ambiguity
- A grammar that produces more than one parse tree for a sentence is ambiguous
- if a grammar has more than one leftmost derivation for a single sentential form, the grammar is ambiguous
	- If you always expand the left most non terminal first but you can still get to the same sentential form in different ways the grammar is ambiguous 
		- ![](<../Photos/Pasted image 20251126154443.png>)
- if a grammar has more than one rightmost derivation for a single sentential form, the grammar is ambiguous
	- Same thing but right side
- It is sufficient for one of these to hold

- ![](<../Photos/Pasted image 20251126154641.png>)
- The example at the bottom shows why ambiguity is bad this was an issue with fortran
	- This could have either been an array element or a function with a parameter
- The best solution to avoid it is to rewrite the grammar

- #### Another example of ambiguity
	- The dangling else problem
	- ![](<../Photos/Pasted image 20251126155232.png>)
	- One interpretation is that the else belongs to the inner if (E2)
		- ![](<../Photos/Pasted image 20251126155450.png>)
		- Here for the else to run we need e1 to be true and e2 to be false
	- What if the else belongs to the outer e1
		- ![](<../Photos/Pasted image 20251126155541.png>)
		- Here E1 needs to be false for S2 to run which is different
- The grammar allows for both parse trees hence its ambiguous
- So we need to rewrite the grammar to avoid the problem
	- ![](<../Photos/Pasted image 20251126155812.png>)
	- We want to match the else witht he closest if which is E2 not E1
	- We break it down into two categories
		- IfwithElse
			- Every if has its own else
			- Nothing is waiting for an else
		- IfNoElse
			- Has an if that does not have an else yet
	- The rules 
		- rule 3
			- To make a complete if else statement both the then AND the else must be complete
		- Not going to go into the details with this 
- We are trying to impose some order in general


#### Parsing Techniques
- Top down parsers
	- Construct the top node of the tree and grow towards the leaves, trying to match the input in pre-order 
	- Pick a production and try to match the input if you fail backtrack
	- Essentially we find a leftmost derivation for the input string which we scan left to right
	- Some grammars are backtrack-free (predictive parsing)
		- What we normally do as humans
	- Only recommended for simple languages
- Bottom up parsers
	- Construct the tree for an input string beginning at the leaves and working up towards the top (root)
	- Bottom up parsing, using again left to right scan of the input tries to construct a rightmost derivation in reverse
	- handles a large class of grammars
		- ![](<../Photos/Pasted image 20251126160916.png>)

### Video 2 - Top down Parsing
- Begin with the starting symbol of the grammar (parse tree root)
- Repeat these actions until you fully match the input string
	- Find the leftmost non terminal symbol in the current sentential form
	- Select a production rule with A on its left hand side and substitute with the right hand side 
	- Match any terminal symbols
- The key to this though is to pick the right production rule otherwise the parser will need to backtrack, choosing the right production rule should be guided by the input string -> We need an algorithm not our understanding of the input
- #### What do I mean by algorithm and not our understanding
	- ![](<../Photos/Pasted image 20251126163853.png>)
	- In the examples we as humans can figure out where to go but compilers cant hence we need some algorithm
- #### Looking into the algorithm
	- ![](<../Photos/Pasted image 20251126164100.png>)
	- So he walks through an example the bar you see in the input box is a pointer to what has been matched so far
	- ![](<../Photos/Pasted image 20251126164146.png>)
	- At 3 we would know to choose rule 3 because our input string has a minus but that is not clear for a compiler
	- Eventhough he says that he still seems to go on with the human way
	- Once we match one section the pointer then moves you notice how the bar moves here
	- Then you continue ...
	- We get a derivation and using that we build the parse tree which is the tree shown but again we had to use our human understanding
- Other choices are available and we could enter an infinite loop 
	- ![](<../Photos/Pasted image 20251126164759.png>)
	- Lets try and describe whats going here a bit more
- #### Left recursive Grammars
	- ![](<../Photos/Pasted image 20251126165215.png>)
	- This is saying to build a sum we must build a sum but since top down parsers start from the top and expand dowwards we get an infinite loop
	- Left recursive grammars are not a good choice for top down grammars
	- #### How do eliminate it?
		- Transform the grammar so its right recursive instead so the recursive call is on the right
		- Instead of saying a sum is a sum plus a number or just a number
		- We say a sum is a number followed by a sum'
			- Sum' is +number and another sum' or just empty in case you dont want to sadd any more
	- General pattern in picture
- ### Applying this
	- ![](<../Photos/Pasted image 20251126173134.png>)
	- So we applied that rule
	- We can produce a top down parser but if it picks the wrong production rule it must backtrack
	- So if we have a rule with an OR we want to have a distinct way of choosing the correct production rule. 
	- How do we do this?
		- We could look ahead in the input and use this to pick correctly
- #### How much lookahead?
	- Sometimes you need a lot of lookahead so in general you might need to look very far ahead to make this right choice
	- like
		- ![](<../Photos/Pasted image 20251126173747.png>)
	- The good news is that most programming languages can be parsed with limited lookahead (usually just 1 token)
- #### LL(1) property
	- ![](<../Photos/Pasted image 20251126173931.png>)
	- If two grammar rules start with the same non terminal, their tokens must be different as in their first terminal symbols for example
		- ![](<../Photos/Pasted image 20251126174124.png>)
		- But if they both point to if then this is violated
	- If the LL(1) property does not exist we can transform it so 
	- In the example in the picture all the three alternatives start with a and you would need to look at the different bs to decide but that is a 2 token lookahead
	- We can rearrange this so that A must start with little a and then Z points to the bs
	- This is called factoring when they share a common prefix we factor it out
- #### Example
	- ![](<../Photos/Pasted image 20251126174624.png>)
	- The grammar shown has the LL(1) property because at every choice point each alternative starts with a different terminal symbol
	- Rule 2
		- Theres only one choice
	- Rule 3
		- All of them start with different terminal symbols
	- Rule 7
		- All of them start with different terminal symbols
	- Rule 10-11
		- number starts with a number token and id starts with an identifier token -> different token types
	- Hence the next symbol tells us which rule to use
	- So lets trace it 
		- We follow the grammar and the production rules normally until we get until where it says rule 6
		- Up until that point we only had one options now we need to substitute factor 
			- so  do we pick number or id?
			- We look ahead we need to match an id hence we pick id 
		- We match and we move the pointer
		- Then we go Term' and we have 3 rules
			- so look we have a minus then check the rules we have multiplication and division terminals hence we must go with rule 9
		- You get the idea I wont trace the whole thing
	- With LL(1) we avoid backtracking so its backtrack free and this type of parsing is predictive top down parsing


#### Bottom Up Parsing
- What is it all about?
	- Given a grammar G, construct a parse tree for a string (ie a sentence) by starting from the leaves and working to the root (by working from the input sentence back toward the start symbol S)
- ![](<../Photos/Pasted image 20251126195108.png>)
- Essentially going from the sentence to S
- And so now we need to match some right hand side b in omega i then replace b with its corresponding left hand side A. 
- This is called reduction and we assume there is a rule A -> b

- #### The example 
	- I do it on oneNote

- #### Finding Reductions
	- ![](<../Photos/Pasted image 20251126200340.png>)
	- The handle is a substring in your current working string that 
		- Matches the right hand side of a grammar rule (like b matches A-> b)
		- Dont firget the position k of the rightmost element so see the handle as a pair
	- Rightmost derivation means always expand the rightmost non terminal first
	- When we say the reverse of a rightmost derivation what I mean is 
		- Suppose you were doing topdown and rightmost derivation
		- Take that and start from the end string to the beginning
- #### Unambiguous grammars
	- Every right sentential form has exactly one handle
	- There is only one correct reduction to make at each step
		- No backtracking and no guessing
- #### The algorithm
	- Again One note is easier for these things

- #### The next slide
	- I trace it on one note and come to a conclusion that at some bits you needed to use your human knowledge and we need to find a way to fix that
- #### What can go wrong?
	- ![](<../Photos/Pasted image 20251126204036.png>)
	- In the example in One note there were some shift or reduce conflicts and the parser cannot decide
	- We want to modify the grammar or we resolve in favour of shifts like we did
	- Another problem is that if the we have several ways of reducing and the parser cannot decide on which 
	- We need a clear mechanism to decide what to do every time
- #### The solution
	- ![](<../Photos/Pasted image 20251126204601.png>)
	- LR(1) 
		- L -> scan input left to right
		- R -> build rightmost derivation in reverse
		- (1) -> use 1 symbol of lookahead
	- (i) Isolate the handle of each right sentential form
		- We uniquely identify the handle which is the substring to reduce
	- (ii) Then we determine which production to use by looking 1 symbol
		- So we look by scanning left to right and at most 1 symbol beyond the right end
- #### Why is it powerful
	- All programming language constructs can expressed with an LR(1) grammar
	- It is the most general deterministic grammar class
		- Non back-tracking parser (no guessing)
		- Shift-reduce parser
		- Deterministic parser (always knows what to do next)
	- ![](<../Photos/Pasted image 20251126205355.png>)
	- They have linear time parsing
	- They detect errors as soon as possible in a left to right scan as in they will detect
		- ![](<../Photos/Pasted image 20251126205507.png>)

- #### What is the idea?
	- ![](<../Photos/Pasted image 20251126205659.png>)
	- Our buffer is our stack now in the old one we had just symbols no context
	- The LR parser will add a state to each symbol
		- So that state is expressed with Si
	- #### How to think of states here
		- A state is just a summary/memory of what you have seen so far
		- What patterns you are in the middle of building 
		- What could come next so like
			- S1 I have just seen an a might be building Goal -> aABe
		- So it just summarsies everything below it
	- #### Why do we need them
		- When we reach the question should I shift or reduce the state gives you the context to make the right choice
	- #### The parsing Tables
		- The LR parser uses two tables to make decisions
		- ##### Action table
			- It tells you what to do next
			- Takes the current state and the input symbol
			- It will return an action
			- ![](<../Photos/Pasted image 20251126210326.png>)
		- #### GoTo table
			- Tells you which state to enter after a reduction
			- Takes the current state and a non terminal symbol
			- It outputs a new state
			- ![](<../Photos/Pasted image 20251126210504.png>)
- #### Skeleton code for an LR parser
	- ![](<../Photos/Pasted image 20251126210702.png>)

- #### The bigger picture
	- ![](<../Photos/Pasted image 20251126211127.png>)
	- We have the source code and lexical analysis gives us tokens
	- Syntax analysis (parser) takes those tokens + Grammar (so the rules of the language are defined by a grammar)
	- The ourput is a parse tree or the abstract syntax tree as an intermediate represenation of the program 
	- #### How it works
		- Step A is building the tables and this is done once
		- We take the grammars into a parser genrator to create Action and Goto tables
		- This will happen before compilation
			- ![](<../Photos/Pasted image 20251126211534.png>)
		- Step B
			- Tokens + tables -> table driver parser -> parse tree
			- SO we take the input tokens and we have the pre computed action and goto tables
			- The table driver parser
				- Runs the shift reduce algorithm 
				- looks up decisions in the tables
				- Builds the parse tree
			- Output
				- Parse the representing the program structure
			- ![](<../Photos/Pasted image 20251126211807.png>)
		- #### Algorithms used to build tables
			- We mentioned some specific examples of parser genrators
			- but in the picture we have some examples
				- LR(1)
				- SLR(1)
				- LALR(1)
				- Ads and dis in picture
		- #### Summary
			- ![](<../Photos/Pasted image 20251126212438.png>)
			- Again top down is good for limited languages
			- Bottom up parsing is for modern 0 -> more powerful
	
