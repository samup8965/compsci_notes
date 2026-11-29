- 1. Understand the divide-and-conquer paradigm
2. Identify the structure of recursive algorithms that follow this paradigm
3. Understand sorting and searching algorithms with a divide-and-conquer design
4. Develop recurrences to give complexity estimates for this kind of algorithms
5. Establish the solution of recurrences using the substitution method
6. Understand how mathematical induction structures these proofs
7. Establish asymptotic bounds of recursive algorithms by solving recurrences
8. Apply the technique of changing variables for the solution of recurrences


#### Video 1 Divide and Conquer
- We need to understand the divide and conquer paradigm and how the recurrence can be obtained
- The divide and conquer paradigm involves three steps at each level of recursion
	- Divide the problem into some sub problems that are smaller instances of the same problem
	- Conquer the subproblems by solving them recursively. If the subproblem sizes are small enough
	- Combine the solutions to the subproblems into the solution for the original problem
	- ![](<../Photos/Pasted image 20251017111909.png>)
		- This is the master recurrence relation that describes how long a divide and conquer algorithm takes to run
		- T(n) the time it takes to solve a problem
		- #### Base case
			- If your problem is small enough so size n is less than some constant c you can solve in constant time so do it directly without dividing further
		- #### Recursive case
			- This describes when the problem is too large
			- D(n) - time to divide the problem into smaller pieces
			- aT(n/b) you create a subproblems
			- Each subproblem is 1/b the size of the original so we have n/b
			- We solve each recursively at n/b
			- c(n) - time to combine these back
	- #### Applied with merge sort
		- ![](<../Photos/Pasted image 20251017112359.png>)
		- here a is 2 as we divide into two halves
		- b = 2 because each half is n/2
		- D(n) is O(n) - dividing is constant
		- C(n) is O(n) merging takes linear
		- Add these together we get nlogn
	- #### Basics of Merge sort
		- ![](<../Photos/Pasted image 20251017112724.png>)
		- #### Better with an example
			- Say we have 
				- Pile 1:  2,5,8
				- Pile 2: 1,3,7
			- Step 1 compare
				- Pile 1 shows 2 and pile 2 shows 1
			- Step 2
				- take 1 from pile 2 
				- Pile 2 now shows 3
			- Step 3
				- Output pile has 1
			- Step 4 
				- Repeat this until one is empty and then add the remaining of the other
			- Why it works?
				- Both lists are sorted


### Video 2 - Analysing Merge Sort
- #### PseudoCode understanding
	- ![](<../Photos/Pasted image 20251017113509.png>)
	- First we calculate the middle index so we can split our list into two halves
	- We sort everything from the left to mid
	- We sort everything from to right
	- Then we merge the two
	- How long should it take the ?
		- The recurisve division until we reach 1 element
		- ![](<../Photos/Pasted image 20251017113728.png>)
		- Is logn n
	- #### What is the merge procedure?
		- ![](<../Photos/Pasted image 20251017114246.png>)
		- First we need the size of the left subarray
		- The size of the right sub array
		- Then we copy these values into list l and list 
			- Your probably wondering what the infinity values are at the end?
				- These are just values to let us not check if I ran out of elements they are a safety guards to prevent bounds checking errors
				- Looking at it again in the algorithm from week 2 we had 2 ifs in cases we ran of items in either list and so we just copy the remaning items over those inifnitiy symbols accomplish the same thing if you think about it
			- Anyway point is from to right we merge the lists in sorted order
	- #### How MergeSort works
		- ![](<../Photos/Pasted image 20251017115324.png>)
		- SO you can imagine in almost a depth first traversal fashion we keep splitting then we return to parent then go to the other children then return and so on
		- Picture a dfs traveral
	- #### Complexity analysis
		- ![](<../Photos/Pasted image 20251017115657.png>)
		- The reason why The mergeSort effort is T(n/2) is because that just represents one split one for the left and one for the right
		- So this shows the running of the mergeSort once which fits our definition above
- #### What is T(n) as recurrence relation
	- ![](<../Photos/Pasted image 20251017120031.png>)
	- We are saying here that bascially a recurrence relation is when you define something by referring to smaller values of itself
	- This recurrence relation lets you describe the total time by referring to the time for smaller subproblems you dont calculate it directly
- #### Some other examples of this 
	- ![](<../Photos/Pasted image 20251017120334.png>)
	- An example we have seen before
	- Another one is binary search which can be recursive aswell
		- ![](<../Photos/Pasted image 20251017120459.png>)
		- q is the value you are searching for and the rest is standard but we identify we can do this recursively
			- ![](<../Photos/Pasted image 20251017120711.png>)
		- In the next video we look at how to solve these recursive equations using techniques like
			- Substitution,Iteration,Master however this week we will only be doing substitution


- #### Proof by Induction
	- #### Why is this relevant?
		- We mentioned that there are three ways to solve these recurrence equations and one of them is the substitution method which is based on proof by induction
		- We guess a solution and try to prove if out guess is correct
		- ![](<../Photos/Pasted image 20251017121553.png>)
		- SUppose we have these programs. The program on the right is the same as the left but unrolled
		- Both versions compute the same thing x = 2x - 1 which repreated k times
		- #### Why this is relevant
			- The program has a **loop that repeats**, which means:
			- After 1 iteration: x has some value
			- After 2 iterations: x depends on the value from iteration 1
			- After 3 iterations: x depends on the value from iteration 2
			- And so on...
			- This is perfect for induction
		- #### How induction works here
			- Base case would be prove the program is correct after 1 iteration
			- Inductive step - Assume its correct after k iterations then prove its correct after k +1 iterations
			- Conclude
	- #### Example of this
		- ![](<../Photos/Pasted image 20251017122248.png>)
		- What do we do we prove the base case which is simple
		- We assume the inductive hypothesis which is assume its correct after k sums
		- Then in the step case we say well if its ture for k sums its true for k + 1 sums
		- We use the assumption of the inductive hypothesis and substitute in for it
		- Then we do some maths to show they are equal
- #### Basic substitution method 
	- ![](<../Photos/Pasted image 20251017122653.png>)
	- Make a basic guess of what the solution looks like and we use induction to prove it
	- Here we guess the form is n logn so T(n) is equal to this
		- Our guess is based on exepreice or trial an error or just intuition
	- Then we
		- We guess for some constant c
		- Assume its true for some smaller values
		- Substitute into the recurrence relation
		- SHow that it works algebraically 
		- Find what c needs to be

#### The Substitution Method
- #### Shows an example of applying with base case
	- ![](<../Photos/Pasted image 20251017143237.png>)
	- We are trying to prove that T(n) **≤ c · n · log n** for some constant c.
	- He tries with 1 and we get 0 for the base and 1 with the step which does not work
	- We try with different values and the point here is we cant be naive about which c values we choose we need to choose the one that satisifies everything
	- Here we can can choose c >= 2
	- ![](<../Photos/Pasted image 20251017144126.png>)
	- So we say that the base case holds the asymptotic notation
- #### Inductive Hypothesis
	- ![](<../Photos/Pasted image 20251017144245.png>)
	- We are assuming that this holds for T(n) ≤ c · n · log n for c > 0. This holds for all positive m < n so smaller values
	- In particular m= floor n/2
	- So then we sub that into the equation itself
	- Then we do a bit of maths to show what we want
		- ![](<../Photos/Pasted image 20251017144630.png>)
- #### How do you make a good guess?
	- Use heuristics to help you become a good guesser
	- Use recursion trees
- ### Some notes in OneNote

#### Reading 2.3 Designing Algorithms
- I go over there algorihtm in One Note
- The first few pages really just explain the merge sort in great depth saying how the merge part of the algorithm is tightly bounded by n I trace the algorithm in OneNote
- ### 2.3.2
	- When an algorithm contains a recursive call you often describe its running time by a recurrence equation or recurrence
		- This will describe the overall running time on a problem size n in terms of the running time of the same algorithm on smaller inputs
- #### Chapter 4 Divide and Conquer
	- #### What is an Algorithmic Recurrence?
		- Property 1 Small inputs take finite time
			- For all n < n₀, we have T(n) = Θ(1)
			- So for small enough inputs below some threshold n0 that algorithm takes contant time
		- Property 2
			- **For all n ≥ n₀, every path of recursion terminates in a base case within finite steps**

				Translation: The recursion doesn't go on forever - it eventually hits a base case.
				
				**Why this makes sense:**
				
				- If recursion never stopped, the algorithm would run forever (infinite loop)
				- That would mean the algorithm is broken/incorrect
				- A correct algorithm must eventually reach a base case and return an answer
	- #### Some conventions
		- Whenever a recurrence is stated without an explicit base case we can just assume is algorithmic
			- - If you see T(n) = 2T(n/2) + n with no base case given, don't worry!
			- You can assume there's some T(n) = Θ(1) for small n
			- You're free to pick any reasonable threshold n₀ where the base case kicks in
				- #### Why?
					- - The asymptotic solution (the Big-O/Theta result) usually doesn't depend on the exact base case
					- Whether T(1) = 1 or T(1) = 100 doesn't change that T(n) = Θ(n log n)
					- So we can be relaxed about base cases when doing asymptotic analysis
		- #### Convention2 - We ignore Floors and Celings
			- **We'll frequently state recurrences without ⌊floors⌋ and ⌈ceilings⌉"**

				**What this means:** Instead of writing: T(n) = 2T(⌊n/2⌋) + n
				
				We just write: T(n) = 2T(n/2) + n
				
				**Why this works:**
				
				- Floors and ceilings make the math messy
				- They usually don't affect the asymptotic solution
				- T(n) = 2T(⌊n/2⌋) + n and T(n) = 2T(n/2) + n both give T(n) = Θ(n log n)
- #### Divide and conquer and recurrences
	- **Different recurrences give different complexities** - small changes matter (8 subproblems vs 7 makes a huge difference!)
	- **Subproblems don't have to be equal sizes** - you can split unevenly (n/3 and 2n/3)
	- **Most efficient divide-and-conquer algorithms split by constant fractions** (dividing by 2, 3, etc.) rather than subtracting constants (n-1)

#### 4.3 The substitution method for solving recurrences
- #### Goes through an example Ill do it in Onenote

- #### How to make good guesses
	- In this example of T(n) = 2T(n/2 + 17) + Θ(n)
	- This looks like a merge sort as it has the shame
		- T(n) = 2T(n/2) + Θ(n)
	- So when n is large they are almost the same relative size and both roughly half the problem
	- So we make the same guess and this is right so if it looks similar guess a similar answer
- #### Another Strategy
	- If you are unsure find a loose lower bound so say just O(n) and so T(n) ≥ Ω(n) at minimum
	- Then try and find a loose upper bound
		- Could try T(n) = O(n²) as an initial guess
	- Then we could narrow the gap and keep tightening until they meet

- #### When your guesses dont work
	- Say we have T(n) = 2T(n/2) + Θ(1)
	- Our guess is Guess T(n) = O(n)
	- So we want to prove T(n) ≤ cn
		- We get this reasoning 
			- - T(n) = 2T(n/2) + Θ(1)
			- T(n) ≤ 2·c(n/2) + Θ(1) (apply inductive hypothesis)
			- T(n) ≤ cn + Θ(1)
		- We have an extra O(1) and so we cant prove it
		- Now you may just think to do n squared but that is a loose bound
	- #### Subtract a lower order term
		- ![](<../Photos/Pasted image 20251018123526.png>)
		- Same reasoning but we have the -d and for a d thats large enough we will get
		- T(n) ≤ cn - d
		- So the lesson is if the math almost works but your off by a lower order term we should subtract a lower order term in our guess
- #### Avoiding pitfalls
	- #### Using O notation in the inductive hypthesis
		- This is wrong because the constants hidden by O notation change throughout the proof
		- ![](<../Photos/Pasted image 20251018124015.png>)
		- When we do a proper attempt
			- ![](<../Photos/Pasted image 20251018124101.png>)
			- You need to prove exactly what you said in the inductive hypothesis you cannot jump to conclusions
				- ![](<../Photos/Pasted image 20251018124342.png>)
				- To solve this you must include explicit constants
				- Prove the exact form of the indictive hypthesis