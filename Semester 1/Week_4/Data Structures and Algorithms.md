- #### Video 1
	- Review exponentials, logarithms, factorials and sums
- #### Some identities
	- ![](<../Photos/Pasted image 20251022134811.png>)
	- Basic identities
	- monotonically just means increasing but not strictly increasing so you can have 1,1,2,3 in a sequence that is monotonically increasing
- #### Log Identities
	- ![](<../Photos/Pasted image 20251022134918.png>)
	- A little proof for the 4th rule will make it intuitive in one note
	- The rest seem more or less simple
- #### Factorials
	- ![](<../Photos/Pasted image 20251022140358.png>)
	- We create a weak upper bound where n! is less than to n to the power of itself suppose you test it with 5
	- 5 factorial is 120 and 5 to the power of itself is 3125
	- Its weak as this is not very rigid since its way bigger
		- Hence we use this approximation equation
			- Not going to focus too much on that equation
- ### Sums
	- ![](<../Photos/Pasted image 20251022140826.png>)
	- Introducing sums
	- We say that it is a converging series if after subbing in terms it fixes on a value
	- We say it diverges if it does not even it oscillates between two values it never settles so it diverges
- #### Algebraic Regrouping
	- ![](<../Photos/Pasted image 20251022141040.png>)
	- Some notes in Onenote for this 
- Arithmetic and Geometric Sums
	- ![](<../Photos/Pasted image 20251022141734.png>)
- The pertubation method is in Onenotes

#### Iteration method
- When you have a **recurrence relation** (a formula that defines a sequence in terms of previous terms), you want to find a **closed-form formula** - an explicit expression for the nth term without recursion.
- **Example of a recurrence:** T(n) = T(n-1) + n, with T(1) = 1
- We want to find: T(n) = ? (some formula in terms of n only
#### Overall method
- Expand the recurrence
	- "Unroll" or "iterate" the recurrence by repeatedly substituting the recurrence relation into itself. You're basically writing out what happens at each step
- Work some algebra to express as a summation
	- After expanding several times, you'll notice a pattern. Express the result as a summation (using ∑ notation
- Evaluate the summation
	- Use summation formulas (like arithmetic series, geometric series, etc.) to get a closed-form answer

- #### Example 1
	- ![](<../Photos/Pasted image 20251022145958.png>)
	- Looking at the red first he writes out the result of what happens when you sub s term into itself
	- Then you notice a pattern which here the coeeficent of c and k are the same so you group them as k
	- ![](<../Photos/Pasted image 20251022150233.png>)
	- As we have been subbing we have been assuming that n >k but what happens if n is equal to k then we get s(0) which is the base case and we are simply left with cn
	- So we can say in that case s(n) = c(n) + s(0) this is the closed form solution we want
	- What does it tell us?
		- That its linear growth
- #### Example 2
	- ![](<../Photos/Pasted image 20251022150843.png>)
	- ![](<../Photos/Pasted image 20251022150949.png>)
	- So again we keep subbing into itself as we see if we can somehow relate k to this pattern we get what we are looking for
	- On each occasion the n terms keep going down until k-1 and the s term always has n-k
	- We can re write this as a summation
	- Refer to oneNote for the rest of the video notes

#### Master Method
- This is a shortcut formula for solving divide and conquer recurrences without doing all the iteration work
- ![](<../Photos/Pasted image 20251022165338.png>)
- What we have is 3 cases based on comparing some function f(n) with $n^{\log_b a}$ for some episilon greater than 0
- This theorem is used for the type of occurrences
	- ![](<../Photos/Pasted image 20251022171200.png>)
	- So we need a>= 1 which means you make at least 1 recursive per leve;
	- b > 1 means each subproblem is smaller than the original so you are dividing the problem
	- #### Breaking down into two parts
		- We have sub problems of size n/b which are solved recursively at time T(n/b)
		- We are splitting our problem into a subproblems each of size n/b
			- Each subproblem takes T(n/b)
			- We have a of them
			- So total recursive time is a × T(n/b) = aT(n/b)
		- f(n) is the cost to divide the problem and combine results
		- This is the work down outside of the recursion
			- Time to split original into subproblems
			- Time to merge the results from subproblems back together
	- #### Example with merge
		- T(n) = 2T(n/2) + Θ(n) where a = 2, b = 2, f(n) = Θ(n)
		- The recursive part: 2T(n/2)
			- You split the array of n elements into two halves
			- Each half has n/2 elements
			- You recursively sort each half
			- time to sort each half is T(n/2)
			- So we have 2T(n/2)
		- The non recursive part is fn = O(n)
			- Dividing - well splitting the array is O(1) sicne you just find the midpoint
			- Merging the two halves together is O(n)
- #### Cookbook Method
	- OneNote

#### Reading
- Most of this reading goes into more examples that are covered in the videos and so I dont find it neccessary to make extra notes on this 
- Here is one of example where master theorem does not apply 
	- ![](<../Photos/Pasted image 20251022195320.png>)
		- ## **The Key Difference**
			Master Theorem assumes: **"Problem size decreases by division"**
			
			Our problem has: **"Problem size decreases by taking roots"**
			
			These are fundamentally different behaviors, so Master Theorem's formulas don't apply!
	- #### How to rearrange and then use master theorem
		- 
- CHapter 3.3 of intoduction to algorithms has some math rules if needed
- ![](<../Photos/Pasted image 20251022202002.png>)
- nlogBa is called the watershed function
- ![](<../Photos/Pasted image 20251022202618.png>)