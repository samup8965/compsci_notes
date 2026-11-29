#### Some topics that will be covered
- Computational Complexity
	- How you go about analysing an algorithm and how the performance will be affected as the size of the input increases. 
	- Also understanding how efficient your algorithm is
- Sorting and Searching Algorithms
	- Classic algorithms you know the ones
- Data Structures
	- How data is held 
- General Algorithmic Techniques
	- Slightly higher level ways of constructing an algorithm and ways of thinking about them
- #### Semester 2
	- Graph algorithms
	- Optimization algorithms - Fastest smallest quickest
	- Number theoretic Algorithms - Some pretty old ones
	- Tractability and NP-completeness - This is about the problem itself and some problems are intrinsicly hard to solve and if you understand how hard your problem is you can bound how efficient your problem can be

We are given two textbooks and where possible be given a choice of reading between the two - I will be leaning to Algorithm Design and Applications as its less heavy on the maths


#### Directed Viewing
- #### What is an algorithm and why should you care?
	- Set of steps for a computer to accomplish a task
	- Goes through examples of different algorithms and where they are applied
	- What makes a good one?
		- It solves a problem - So correctness
		- It does so efficiency
	- How do you measure efficiency?
		- We use Asymptotic Analysis which is long term analysis basically
- #### 7 Algorithms that rule the world
	- Out of these we only look at Dijkstras and touch on less complicated encrypted algorithm
	- Fast Fourier Algorithm
		- Allows you to compute the Discrete Fourier Transform - quickly converts signals between time and frequency domains
	- Link analysis
		- Data analysis technique used to evaluate the relationships between entities like web pages people or oraganisations
		- In web search it refers to PageRank
		- Basically finds patterns and importance by examining connections between nodes in a network
	- Data Compression algorithms
		- Encode data using fewer bits than the original representation
	- Dijkstras algorithm
		- It finds the shortest path between nodes in a graph
	- RSA Algorithm
		- Asymetric algorithm used to encrypt and decrypt messages
	- Proportional Integral Derivative
		- Is a feedback control technique used in engineering to keep a system at a desired setpoint
		- PID combines present, past, and future error to adjust a system smoothly and accurately.
	- Sorting Algorithms
##### The algorithm that Started Google - PageRank
- It is used to rank webpages
- Goes through the basics of the algorithm assuming this was a light watch

### Video 2 - What is an algorithm?
- A set of rules that must be followed when solving a particular problem
	- Tells you how to solve a problem so you can go and solve it for yourself
	- Makes a point that we may have two algorithms that solve a problem but they may have different properties (complexities)
- #### A computational problem
	- A desired relationship between inputs and outputs
	- For example the sorting problem where you want a permutation of L that is in order. 
	- The algorithm for this is any of the typical sorts Insertion,Bubble, Bucket
- #### How do we analyse an algorithm
	- Correctness - Does it solve the given problem
	- How fast is the algorithm?
	- How much memory does it use?
	- With speed and memory how do these scale with the size of inputs
	- Type of case? Best, average, Worst
	- Is it deterministic?
		- Does it always give the same answer for the same input
		- This is not always guaranteed and in some cases randomness may be preferred
	- Will it always terminate?
		- This is related to correctness and this means we know in some cases algorithms can solve a problem but sometimes it will not solve the problem and will not stop running
	- How good is the output?
		- Sometimes its not the case that our computational problem will just be here is the input and here is the correct output
		- Sometimes it will be here is the input and can I find something that will maximise my profit maybe. The output is measurable at times
	- Is it secure
		- This is something not really covered in this course.

### Video 3 - What is a Data Structure
- Goes through an example of data structures like queues and graph and the typical operations done on these structures
- #### Some definitions
	- #### What is an abstract datatype?
		- Defines the behaviour of a set of possible operations on data of a certain type
		- For example a list may have the operations
			- Add - Adds element to end of list
			- Head - Returns the first element of the list
			- Tail - Returns the sublist after the head
		- Tries to say as little as possible about how the data is structured stored or arranged
		- Just said what you could do to manipulate that data
	- #### What is a data structure
		- A way to store and organise data in order to facilitate access and modifications
		- For example a list could be implemented using the data structure Linked list but the idea of a list is an abstract datatype
- #### How do we analyse a data structure
	- Is it correct?
		- So does it implement the given abstract data type
	- How do the operations perform in terms of time and memory and in relation to the size and layout of the data structure

	- We ask about trade offs either between time and memory or maybe between different operations

	- Is it deterministic and is it performance determinstic?
		- This means for the same input it always produces the same output and internal state
		- Determinstic performance - Is the time and space cost of operations is predictable like always O(1) and not variable depending on hidden factors like maybe hash collisions

- ### Describing Algorithms
	- ![](<../Photos/Pasted image 20250930204113.png>)
	- With pseudocode we assume quite a few operations are done in constant time like adding and the primitive operations
	- We assume infinite memory so very abstract
	- While obviously with code these do not apply

#### What are the outcomes of the module
- We should be aware of standard problems and solutions like sorting and quicksort. Then recognise and adapt
- Some generic problem solving techniques like divide and conquer
- Methods for analysing algorithms experimentally and theoretically 

### Directed Reading 5-14 of Introduction to Algorithms
- Monotonically increasing - Each value is greater than or equal to the previous one different than strictly which is just greater than
- Incorrect algorithms you may not expect it but can be useful if you can control their error rate
- How can algorithm be specified?
	- Can be English, a program or even a hardware design the only requirement is that the specification must describe a precise description of the computational procedure to be followed
- The reading then goes on about different algorithms

#### What is NP-complete and why is it interesting?
- Unsolved mystery - No efficient algorithm is known but no proof exists that one cannot exist
- Its all or nothing property - If one NP complete problem has an efficient algorithm then all do
- Small changes in problem statements can shift them from efficiently solvable to NP-complete.
- The travelling salesman is an example
	- Given a list of cities and distances between them find the shortest possible route that visits each city exactly one and returns to the start
- The practical approach is instead of searching endlessly for efficient exact solutions its often better to prove its NP
	- Then focus on approximation algorithms that yield in good though not always optimal solutions

#### Alternative Computing Methods and why?
- There are physical constraints which prevent indefinte increases in clock speed due to power density and heat issues- 

- - **Multicore chips:** Modern CPUs use multiple cores, acting like several sequential computers on a single chip → a form of **parallel computing**.
    
- **Parallel algorithms:** To fully utilise multicore processors, algorithms need to be designed with **parallelism** in mind (task-parallel model).
    
- **Input assumptions:** Most algorithms assume all input is available at the start.
    
- **Real-world inputs:** Many applications receive data over time (jobs in data centers, internet traffic, hospital triage).
	- To expand on that data center jobs are constantly arriving and departing and a scheduling algo must decide when and where to run a job without knowing what jobs will come in the future
	- Hospital emergency rooms make triage decisions about which patients to treat ﬁrst without knowing when other patients will be arriving in the future and what treatments they will need.
    
- **Online algorithms:** Algorithms that handle input as it arrives, without knowledge of future data, are called **online algorithms** .

#### 1.2
- Even with infinitely fast computers and unlimited memory studying algorithms is important 
- - In practice, computers are **fast but finite**, so computing time is a **precious, limited resource**.
- Memory is also limited, so **efficient use of time and space** is crucial.
- Good algorithm choice balances **correctness, efficiency, and practical software engineering** considerations

- A note which is nice to think about is machine learning can be thought of as a method for performing algorithmic tasks without explicitly designing an algorithm

### More on Analysing Algorithms
- If an algorithm has been implemented we can study its running time by executing various test inputs and recording time spent
- We can do this using system calls that are built into the language

- - **Focus:** Determine how running time depends on **input size (n)**.
    
- **Experimental approach:** Test many input sizes and types, then plot input size vs. running time to analyze trends.
    
- **Variability:** Running time can vary even for inputs of the same size.
    
- **Environmental factors:** Hardware (CPU speed, memory, disk) and software (OS, programming language, compiler/interpreter) affect running time.
    
- **General observation:** Faster hardware or compiled code typically reduces running time compared to slower processors or interpreted code

#### Requirements for a general Algorithm analysis Methodology
- #### Limitations of Experimental analysis
	- - Experiments are limited to a finite set of test inputs, which must be representative.
	    
	- Comparing algorithms is difficult unless experiments run in the **same hardware and software environment**.
	    
	- An algorithm must be **implemented and executed** to measure running time experimentally.
	    
	- Therefore, while useful, experimentation alone is **insufficient**.
- #### Features we want for an analytic framework
	- - Accounts for **all possible inputs**, not just tested ones.
	- Allows **hardware- and software-independent** efficiency comparisons.
	- Can be performed by **studying a high-level description** of the algorithm without actual execution.

- Then it gives an example of this and this is all alluding to Big O

#### PseudoCode
- It goes into detail about this where this is just a high level analysis of a data structure or algorithm and these descriptions are intended for human eyes only not computers
- It can be a mixture of natural language and high level programming constructs but there is no precise definition
- PseudoCode is then by definition easier to read and understand

#### The Random Access Machine Model
- First we define primitive operations in code or pseudocode which are largely independent of the language
- Examples of these
	- Assigning a value to a variable
	- Calling a method
	- Arithmetic operations
	- Comparing Numbers
	- Indexing arrays
	- Following an object reference
	- Returning from a method
- Each primitive operation corresponds to a low level instruction whose execution time is constant for a given hardware/software environment
- Instead of measuring exact time we simply count the number of primitive operations to estimate running time
- Assumption: different primitive operations take **roughly similar time**, so the total count is proportional to actual running time

- #### The actual model - definitiom
	- - Models a computer as a **CPU connected to memory cells**, each storing a word (number, string, or address).
    
	- **Random access:** CPU can access any memory cell in **one primitive operation**.
    
	- CPU performs any primitive operation in **constant time**, independent of input size.
    
	- Counting primitive operations in this model gives a **direct estimate of running time** for an algorithm

- Page 8 runs through of an example of how to count through the example of max element in the array
	- I dont know how relevant this is or will be tested but know its there in case you need to refer to it

#### Average Case and Worst Case Analysis
- Input depending running time: Some algorithms run faster on certain inputs than others
- Average-case analysis
	- Considers the expected running time over all possible inputs
	- Requires defining a probability distribution on inputs
	- Which involves some complex maths making it challenging
- Worst case analysis
	- Just focuses on the max number of operations an algorithm performs
	- Its easier than average case and leads to better design of algorithms too

### Directed Reading 2
- Note to self the stuff about the example videos and the different types of solutions are all on one note and this reading covers that content too
- The directed reading more or less goes over the stuff in the videos an interesting section at the bottom is a new problem
- #### Problem
	- Given one list of numbers and multiple k values in List L
	- for each k in L determine if there exists m and n such that m x n = k
	- So say we had nums = [2,3,4,5] and L = [6,12,20,100]
	- We want to know if in nums there exists and m,n such that maybe one case m x n = 6 and there is of course
	- #### Why does this change the solution
		- Well instead we could just precompute all possible products once
		- Then answer each query instantly
		- #### Difference in complexities
			- If we were to do our orignial approach multiple times we would get O(length(L) * N)
			- While if we precompute before hand it would O(n^2 + length(l)) which wins in the long term as length l increases