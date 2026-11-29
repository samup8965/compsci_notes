notes from revision session

- ![](<../Photos/Pasted image 20260508192053.png>)
- for C++ thre is no question that relies on remembering something on standard functions
	- Like remember replace back has this syntac
	- and push back has this syntax
	- More on the big ideas and then maybe the specifics
	- So its not on memeorising random bits of information
- quizes are not the same the difficulty but we have seen them before -> for c++ we have been given canvas quizzes and lecture quizzes


- ![](<../Photos/Pasted image 20260508192946.png>)
- Question types
	- Multiple choice -> multiple choice questions  so exactly one is correct
	- Multiple answer -> a subset of them is correct
	- Matching -> From two different lists type thing
	- Fill in the blank -> we fill it in
- Part 1
	- Really similar to quizzes
	- May feel more difficult
	- Redo all the quizzes basically
- Part 2
	- Understand the main algorithms and problems not lots of memorising more conceptual ideas
- part 3
	- FOcus on big topics
	- Dont memorize standard linrary interface -> its a waste
	- Some parts are very difficult so some sub questions are hard on purpose 
- part 4
	- Revise a bit differently because of the fill in blank nature
	- 1 multiple answer question is about input and output in haskell he says this confidently
	- The rest are not about input and out
		- They are about typing strictness and how to program in a recursive style
		- For typing and strictness he recommends using the haskell compiler to set ourselves some exercises. Try to write a function definition that modifies a list and then see if we can give it the type we expect
			- He cares a lot about the idea of a most general type so replacing parts with variables
			- So best way to prepare is to play with haskell compiler
		- For strictness 
			- passing errors into functions and if you get errors then you know its strict in that department so this how you can test for it
	- There is one huge question worth 12 marks
		- This question about how to program in a recursive style and is fill in the blanks so we need to write the code -> but he is not focused on the syntax, he is looking for things such as
			- When you make a recursive call in a program the recursive call may have several arguments and which information goes into which argument is one of the vital things so what information of the problem
			- he mentions that he will check the regular expressions that accept and deny 
			- So dont obsess about the commas or brackets 
			- Remember fill in the blanks is manually write the answer but at least one has dropdowns
- Part 5
	- There is a piece of code we need to understand which is in java but there is comments that tell us exactly what is going on so thats not important
	- Its more about the logic on concurrency
	- We have seen similar questions in canvas and live sessions
	- The last 4 fill in blanks are different from the quiz -> difficult to provide questions in the exact same format
		- Things he can ask like which line does the lifetime begin or end on 
		- In the live sessions we discuss more advanced notions but these are not examinable it has to be from the videos. 
		- What should the lifetime annotation be? Dont worry too much about this 
		- He wont obsess about syntax 
- No negative marking in fill in the blanks but for multiple choice obviously 


THE 12 marker only provides an idea of the concepts but not the automarker
- Dont worry about the typos


#### 12 marker on Haskell Recursion
- The format for this year is easier this year than last year so less bureacraucy
	- - The **practice question** has more introductory reading than the actual exam question will, because writing a good exam question is difficult. Don't take that to mean there'll be nothing to read in the real exam though.
- There will be some **existing code** provided at the start.
- The exam will include a **reminder paragraph about standard Haskell functions** — students do _not_ need to memorise these, as the lecturer will include the ones needed. However, if students have favourite standard Haskell functions that don't require extra libraries, they're welcome to use them.
- The lecturer asks students not to try to "game" the marking by making things unnecessarily complex.


- - **Program A** — Solves the problem using **recursion with extra arguments** (more abstract).
- **Program B** — Solves the problem using **coordinates or addresses** assigned to parts of the data structure.
- **Program C** — Converts the data structure **into a list**, does processing on the list, then converts back. In the practice question this takes the form of a string (which is list-like in Haskell).


- - Pick **just one** of the three programs to work with.
- Each chosen program will have **six gaps** to fill in.
- At the end, students must state which program they chose and what goes in each gap.


- - The lecturer recommends picking the one **closest to the strategy you used in the lab**.
- If you didn't complete the lab function (referred to as "blur"), use the practice question to figure out which strategy feels most natural to you.
- **If you're panicked or unsure**, the lecturer recommends choosing **Program C** (the list-based approach), as it tends to be the most approachable, even though there's more variation in possible solutions.


- - You don't need perfect syntax (brackets, commas, etc.) — the lecturer is looking for the **core idea** being correct.
- However, don't make so many syntax errors that the idea becomes unrecoverable.
- For very difficult gaps, the lecturer may give partial credit just for having something of the **correct type**, even if not fully correct.


- - The lecturer apologises for a delay in returning lab marks.
- They suspect there has been a **high rate of LLM (AI) use** in the lab submissions, and they couldn't find a fair technical way to separate these out, so marks will just be released as-is (likely by the next day).
- The lecturer's implicit message is: **if you used AI for the lab, the exam will expose that**, since students won't have that support in the exam hall.
- Students are now encouraged to **openly discuss** their lab solutions with friends (since it's already submitted), and to think about which of the three strategies they would use — this is good exam revision.


- - The exam problem will be **conceptually similar to the lab** but simpler.
- Formative exercises are planned to be released, likely the following week.
- The key skill being tested is understanding **how to use recursion** as the primary programming strategy in functional languages like Haskell, since it's essentially the only tool available.



week 2 lecture
https://play.haskell.org/saved/xB4jnaAa

the hrmax example where we need a helper function with more parameters in this case the max of the previous call 
https://play.haskell.org/saved/KOgNAWhX


list strategy for shady 
https://play.haskell.org/saved/2J2PERoQ

stack strategy for shady 
https://play.haskell.org/saved/nAanCZUZ

