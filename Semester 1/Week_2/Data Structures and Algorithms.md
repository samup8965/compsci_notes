- Outcomes 
	- 1. Understand fundamental sorting and searching algorithms
	1. Understand the generic random-access machine model of computation
	2. Develop best and worst complexity estimates for a given algorithm
	3. Understand the big-Omega, big-O, and big-Theta complexity classes
	4. Establish if a complexity estimate is in a particular complexity class
	5. Analyse the running time taken by a given algorithm
	6. Establish lower, upper, and tight asymptotic bounds for a given algorithm
	7. Understand the asymptotic behaviour of big-Omega, big-O, and big-Theta
	8. Understand the asymptotic growth of polynomial and exponential complexities
	9. Establish asymptotic properties of big-Omega, big-O, and big-Theta


- ![](<../Photos/Pasted image 20251007134925.png>)
- In these videos he references these 3 books so maybe look at these if the videos are not clear

- #### Outcomes
	- Define asymptotic notation, functions and running times
	- Analyse the running time used by an algorithm via asymptotic analysis (so large inputs)
	- Examine and sketch examples of asymptotic analysis using the insertion sorting algorithm
- ### Code fragment
	- ![](<../Photos/Pasted image 20251007135231.png>)
	- This is a standard sorting algorithm used for bubble sort making use of a temp and then swapping values
	- #### Complexity
		- Two loops so (n-1) * (n-1) giving us O(n^2) - so worse case analysis and ignoring constants
- The code examples are in C and so I am not going to download them
- He makes a point this algorithm is not very efficient and its probably the least efficient 
- Goes through examples and hows how the execution time increases for each algorithm as inputs increases

#### Asymptotic performance
- We care about how an algorithm behaves when we have large 
- We focus on the infinite set of large n ignoring small values of n
	- Because for small inputs we saw how insertion bubble and merge had similar performance but as we increase the elements we start to see how they differ
- ### Consider how the algorithm behaves as the problem size gets vast
	- Running time - time complexity
	- Memory/storage requirements - space complexity
	- Also bandwith power requirements
- Need to have an intuitive feel for asymptotic Big O notation so knowing what O(n) or O(n^2) or O(logn)
- Need to know how the asymptotic running time relates to asymptotic memory usage


#### Search problem
- ![](<../Photos/Pasted image 20251007140315.png>)
- Finding the index of an item but for some reason using 1-indexed arrays
- So for 5 it will return 2
- 9 will return nil
- #### Standard linear Search
	- ![](<../Photos/Pasted image 20251007140422.png>)
	- We do the loop and check if by the end the length of j is less than or equal to the length of A then we know its in the list and we return it
	- #### What is the worst case? average case?
		- Element is not in the sequence so O(n)
		- Average case we only check halk so n/2 which is still O(n)
- #### Searching but for a sorted sequence
	- If we have a sorted sequence we can get a better solution with the use of a binary search which will O(logn)
	- ![](<../Photos/Pasted image 20251007140803.png>)
	- Pretty standard algorithm in my neetcode notes
	- Its log n because you half the search space upon every iteration and is a divide and conquer approach
	- So if we have a sequnce of 8 we will get 3 iterations of the loop
		- ![](<../Photos/Pasted image 20251007141052.png>)
	- We then perform the analysis concerning a computational model
		- We will usually use a generic uniprocessor random-access machine
		- Makes it so all memory is equally expensive to access
		- We have no concurrent operations and hence all instructions executed one after another
		- We also say that all reasonable instructions take unit time
			- Except function calls
		- We assume constant word size unless we are explicity manipulating bits
- #### Input size
	- Time and space complexity this is generally a function of the input size
		- How we characterize input size depends
			- Sorting: number of input items
			- Multiplication: total number of bits
			- Graph algorithms: number of nodes and edges
- #### Running time and precision
	- Number of primitive steps that are executed
		- Except for time of executing a function call most statements roughly require the same amount of time but we can be more precise with assembly level if needed
		- ![](<../Photos/Pasted image 20251007141734.png>)
	- #### Analysis
		- ![](<../Photos/Pasted image 20251007141828.png>)

#### Analysing Insertion Sort
- I will do a trace of this algorithm in one note to fully understand it - examples in one note
- #### What are the pre conditions? 
	- There must be at least 2 elements
- ### How many times will this execute?
	- It will execute n-1 times
- #### What are the post conditions
	- The sorted list
- #### What is the invariant
	- A list A[1... i - 1]

- #### Effort
	- ![](<../Photos/Pasted image 20251007150757.png>)
	- This is a cost analysis
		- Line 1
			- The loop is checked n times so c1 per check 
		- Line 2
			- Executes once per iteration of the outer loop so from 2 to n which is n-1 times
		- Line 3
			- Same as line 2
		- Line 4
			- T represents the total number of while loop checks across all iterations and this depends on the input 
			- We check this condition until its false for each i
			- T-(n-1) represents how many times the while loop body which is one less the while loop being checked
		- Line 5
			- This exectures one less time than the while condition as the last check will fail
		- Line 6
			- Similar concept as 5
		- line 8
			- Similar concept as 2 and 3
- #### Modelling the behaviour
	- So after this he creates a model using all these lines
	- ![](<../Photos/Pasted image 20251007192508.png>)
	- So all of them added together and we ask ourselves what could T be?
		- Well the inner loop is never executed so the sequence is sorted and it runs O(n)
			- ![](<../Photos/Pasted image 20251007192626.png>)
			- So we loop through just each element
			- Another way of writing it would just be this which is just the lines that are not part of the while loop
			- ![](<../Photos/Pasted image 20251007192759.png>)
			- This can be rearranged into this
			- ![](<../Photos/Pasted image 20251007192842.png>)
			- And he concludes we get an-b which is just a linear function
		- ![](<../Photos/Pasted image 20251007193331.png>)
		- The first is just used for the sum of the first n integers just an equation
		- The second is the same as the top but without the first term
		- The third is showing the same thing but a different idea
	- #### He then does a proof for the complexity of the worst case
		- ![](<../Photos/Pasted image 20251007194000.png>)
		- Concludes its O(n^2)
		- average case you need to consider probabilities and we are not focusing on this

#### Upper and lower complexity
- When you use big O we see it as an upper bound
- #### Formal definition
	- ![](<../Photos/Pasted image 20251007194204.png>)
	- F(n) is my actual runtime function for example insertion sort is an^2 +bn + c
		- We just want to say g(n) = n^2 as this is easier 
	- Our claim is that f(n) is O(n^2)
	- We need to find some c to make the inequality work and n0 is our starting point
	- For example
		- ![](<../Photos/Pasted image 20251007194908.png>)
		- from this point forwards f(n) will never grow faster than some constant multiple of g(n) and so its bounded by it
	- #### proof in the video
		- ![](<../Photos/Pasted image 20251007195358.png>)
	- #### Claude notes 
		- ![](<../Photos/Pasted image 20251007195616.png>)
		- ![](<../Photos/Pasted image 20251007195642.png>)
	- Step 1 of the proof is to making everything positive we want an upper bound so after this step a,b,c >= 0
	- ![](<../Photos/Pasted image 20251007195822.png>)
	- If you look at line 2 in the picture we see we have confirmed we have positive values and we need to find some k 
	- #### The trick
		- For big values of n we can convert everything into N^2 terms
		- SO can we replace bn with something involving n^2 yes we can
			- ![](<../Photos/Pasted image 20251007200013.png>)
			- This makes sense what about the c term
				- ![](<../Photos/Pasted image 20251007200057.png>)
			- Now we put this together and we get
				- ![](<../Photos/Pasted image 20251007200130.png>)
			- We have proved it our k = a + b + c and our n0 is 1
			- If you apply this with any number you get the write solution
			- ![](<../Photos/Pasted image 20251007200324.png>)

#### Lower bound notation
- ![](<../Photos/Pasted image 20251007200642.png>)
- #### Explanation
	- Big theta is my function will never be better than this so a minimum guarantee of how slow your algorithm is
	- The slides onwards I go over in one Note due to math nature

- ## Reading for this week
	- Some sections of this may be in One note due to math nature
	- Bubble sort motiviating example is in One note
- ### Random access machine
	- Before we can talk about how fast or efficient an algorithm is we need to agree on what kind of computer model we are using to measure time and space
	- We imagine a simple idealized computer called random access machine its not real its theoretical but its good enough
	- #### Rules
		- Every piece of memory takes the same time to read and write unlike CPU with cache
		- Instructions are done one after another no multi tasking
		- Each primitive instruction takes one unit of time
			- Adding two values
			- comparing two values
			- reading writing a variable
			- all take exactly one time unit
		- So we can count steps instead of measuring seconds
	- #### Assumptions on data types
		- Basic data types take up constant of memory
		- The size of an array depends only on how many items it holds not the size of each item
		- Not exact definition of primitive and these can change
- #### Definition 1
	-   
		Let 𝐼𝐴 ⊆ N be the set of valid sizes for the input data of the algorithm
		- Bear in mind these may differ for each algorithm not every algorithm works on every inout size
	- #### Complexity Estimate
		- just saying f is a function that taken an input from  𝐼𝐴 returns a non negative real which represents time or spaced used
	- Note section
		- We assume complexity measures are define dfor all naturals in practice its all domains but here we restrict
	- The rest is just formal definitions which we know
- #### Asymptotic complexity
	- Stuff covered in the videos so math definitions for Big O theta and Omega
- #### Propositions 3 and 4
	- Covered in OneNote
- #### The rest
	- Due to the math nature I cover some of the rest like exercise 5 in One Note
- Corollary 7
	- ![](<../Photos/Pasted image 20251011102527.png>)
	- **n plain English:** "Everything grows at least as fast as f also grows at least as fast as g" **is equivalent to** "Everything grows at most as fast as g also grows at most as fast as f"
	- If f grows faster than g:
		  Ω perspective: Things that keep up with f also keep up with g
		  O perspective: Things bounded by g are also bounded by f
		  ![](<../Photos/Pasted image 20251011102932.png>)
	- #### Exercise 8 - quick partition algorithm
		- This is the partition step in Quick sort
		- We pick a pivot element and then rearrange the array such that all elements towards the left are smaller
		- All the elements towards the right are bigger
		- Return the pivots final position
		- #### Setup
			- We move the pivot element to the end of the array
		- #### Two pointer technique
			- Pointer i starts from left moving right
			- Pointer j start moving right movingleft 
			- When pointers find misplaced elements we swap them
			- When the pointers meet we scanned the whole array and we place the pivot between two groups and return its position by the end we know that the pivot is in its final sorted position
			- Traced in one Note
	- ![](<../Photos/Pasted image 20251011122855.png>)

- #### Stuff from lecture
	- ![](<../Photos/Pasted image 20251018144129.png>)
	- He runs through this example where we first find the cost of each lile so how many instructions are being done
	- We label those
	- Then how many times it runs for each 
	- To get an estimate we add them all together and get
		- ![](<../Photos/Pasted image 20251018144231.png>)
		- However this does not make mathemeatical sense and should be represented as 
			- ![](<../Photos/Pasted image 20251018144331.png>)
			- We no longer have equals but more of a bound due to the conversion of the big O notation
			- If we multiply this out we get
				- ![](<../Photos/Pasted image 20251018144438.png>)
				- The dominant term is obvious
			- ![](<../Photos/Pasted image 20251018144717.png>)
			- However intutively he uses the propositions in the notes for example 1 is O(1) using the reflexivity proposition which in proposition 18 we know is part of the complex hierarcy O(n)
			- And if we use the proposition 11 which I think the closure of addition we know adding O(n) with itself gives O(n)
		- ![](<../Photos/Pasted image 20251018145017.png>)
		- Moving on to the other side we do the same thing again now to establish O(n) is part of nlogn there is no one proposition that tells us this however
		- Using multiplication proposition we can do this
			- **![](<../Photos/Pasted image 20251018145133.png>)
			- So we know that anything times itself is the same thing
			- But if split it up in that way we can say that 1 is part of O(1) which is part of O(logn) and if we multiply we get nlogn so we used P18 and P9
			- ![](<../Photos/Pasted image 20251018145256.png>)
			- We carry on and we finish with this
			- ![](<../Photos/Pasted image 20251018145318.png>)
			- We use all the notes properties we can figure out the Big O complexity
	- ![](<../Photos/Pasted image 20251018150047.png>)
	- SO before this example he makes a point that sometimes it can get tricky to find the maximum C or minimum C but in order to prove that something belongs to a particular complexity class we just need a pairing that works
	- #### When is hour function increasing
		- SO find n0 we differentiate once and set it greater than 0
			- ![](<../Photos/Pasted image 20251018150242.png>)
			- Now we could solve this OR
				- ![](<../Photos/Pasted image 20251018150403.png>)
				- If we rewrite like this and we know we need to take both n as positive what is our minimum n
					- ![](<../Photos/Pasted image 20251018150457.png>)
					- We can just do trial and error he tries 12 and it fails and then keeps increasing until we get 17
					- So our n0 is 17 - lecture ended but there are examples of me doing this in OneNote.