
#### Parametric vs ad-hoc polymorphism
- ![](<../Photos/Pasted image 20260309193924.png>)
- The function f says - I dont care what a is it can be a number, string a custom user object -> the function will work the same way regardless. a is a type variable which means any type at all
	- f _ = true just means no matter the input output true 
- Why it works for different input
	- **`f 7`**: Here, the type `a` becomes a number (like an `Integer`).
	- **`f True`**: Here, the type `a` becomes a `Bool`.
- Because f is defined using a type variable it is polymorphic 
- #### Parametric polymorphism
	- The definition of must be the same for every type
		- This specific kind of polymorphism where the function logic must be identical regardless of the input type is parametric polymorphism
- #### Reading polymorphic types
	- ![](<../Photos/Pasted image 20260309194936.png>)
	- #### Implicit for all
		- When you see a type variable like `a` or `b` in a signature, the speaker explains that there is an **implicit "for all"** wrapped around the _entire_ thing.
			- **Signature:** `f :: a -> Bool`
			- **Actual meaning:** `for all a, (a -> Bool)`
			- Its saying that when that function is used a specific type is chosen for a once and it must stay that way for the entire execution of that function call
	- #### The problem with Function G
		- G wants to take a function h and apply it to both a number 7 and a boolean true
		- What does the signature actually mean?
			- The for all is on the outside so
				- For any specific type b you choose, if you give me a function that goes from that specific b to a bool, I will give you a bool back
		- Why it crashes?
			- If you decide that b is a String, then h must be String -> bool
				- You cannot give it 7 or true
			- Because the for all is at the very beginning, G has to work for any single type b the caller chooses. It cannot assume that the function h it receives is polymorphic enough to handle both an Int and a Bool at the same time
		- The rigid error
			- The compiler has locked in a specific type for b
			- You are trying to treat that rigid, single type as if it could be two different things (both a number and a boolean)
	- #### Another example
		- ![](<../Photos/Pasted image 20260309202110.png>)
		- When you write `p :: (a, a)`, you are telling Haskell:
			- You are saying that for any type a that anyone could ever choose I can give you a pair of that type
				- This means `p` would need to simultaneously be:
					- `("hello", "hello")` -> a pair of Strings
					- `(42, 42)` -> a pair of Ints
					- `(True, True)` -> a pair of Bools
			- Why it fails
				- You have only given Haskell a pair of booleans but your type signature promised a pair of anything
		- Same problem with
			- ![](<../Photos/Pasted image 20260309203025.png>)
			- This fails for the exact same reason h is promised to work on any type b but you are calling it with both 7 (a number) and True (a Bool) that forces b to be two different types at once which is impossible
		- Parametric polymorphism is more of a promise to the caller but not a convenience for the implementer
- #### Ad-hoc Polymorphism
	- More similar to the one we know which is where the same symbol does genuinely different things depending on the type like
		- ![](<../Photos/Pasted image 20260309203448.png>)
		- Under the hood these are completely different operations - the hardware instructions are different 
- #### Practical difference
	- With parametric polymorphism, Haskell can guarantee behaviour without knowing the type
	- With ad hoc, Haskell needs to look up the right implementation at compile type based on the type


- ## TypeClasses
	- Some more examples of ad hoc
		- We establish how things work differently per type like for example in the print function
		- ![](<../Photos/Pasted image 20260309204014.png>)
		- Or in the equality symbol
			- ![](<../Photos/Pasted image 20260309204031.png>)
		- Each of these needs a different underlying implementation, but they all share the same interface which is a common name like print or ==
	- The key question he asks
		- How do we describe a collection of operations which certain types can implement but each type might implement in its own way?
		- So you need some way to say that
			- Int supports == (because you compare bit by bit)
			- [Int] supports == (compare element by element)
			- Float supports + (floating point addition)
			- Int supports + (integer addition)
			- Functions do not support == (how do you compare two functions)
		- The answer to this is type classes
		- #### Example
			- ![](<../Photos/Pasted image 20260309204808.png>)
			- He defines a type class as
				- ![](<../Photos/Pasted image 20260309205105.png>)
				- This says: "A type a is Descriptive if it can provide a function called describe that takes a value of any type and returns a String"
				- Its like a contract no implementation yet just a promise of what must exist
			- Writing an instance
				- ![](<../Photos/Pasted image 20260309205222.png>)
				- This is Bool signing the contract -> it provides its own specific implementation of describe
			- Then he uses it
			- A class in this sense is more like a java interface rather than a java class
		- He repeats the process for an Int
			- ![](<../Photos/Pasted image 20260309205448.png>)
			- Why do we need to specify the type of 1 as int?
				- Its because numerical constants themselves are overloaded in haskell so without the annotation it would not work !!
			- ![](<../Photos/Pasted image 20260309205826.png>)
			- Here we can define a function that is polymorphic, but only works for types that have a Descriptive instance
			- ![](<../Photos/Pasted image 20260309210110.png>)
			- The way to read this is
				- For any type a if a is Descriptive then descrLen takes an a and return an Int
			- The => separates the constrains from the types so
				- ![](<../Photos/Pasted image 20260309210215.png>)
			- ![](<../Photos/Pasted image 20260309210502.png>)
			- This fails and the error says "No instance for Descriptive a"
			- Why does it fail?
				- To describe a list you need to describe each element of the list. But the elements have type a, and a could be anything -> including types that have no describe function at all
			- The fix?
				- A Constrained instance
				- ![](<../Photos/Pasted image 20260309211225.png>)
				- Just like with a function you can constrain an instance
				- If a is descriptive then lists of a are also descriptive
- #### TypeClasses part 2
	- ![](<../Photos/Pasted image 20260309212020.png>)
	- We define a class that requires two function `===` and `=/=`
	- But we give a default implementation for =/= which just says not equal means not (equal) so when you write an instance, you have to implement === and you get =/= for free
	- ![](<../Photos/Pasted image 20260309212226.png>)
	- This just spells out all the cases for comparing bools
		- Only cases where its true is false === false and true === true
		- Everything else is false
	- Using it
		- ![](<../Photos/Pasted image 20260309212430.png>)
		- Notice =/= was never defined in the instance -> it came for free from the default implementation in the class

- #### Functions with several class constrains
	- ![](<../Photos/Pasted image 20260309212747.png>)
	- Sometimes a function needs a type to satisfy more than one contract at once
	- #### Breaking down the function signature
		- (Descriptive a, MyEq a)
			- Whatever type a is, it must have a describe function and a === function
		- Given that is satisfied here is the actual type of the function
			- It takes 4 things of type a and returns a string
		- Then we define the function which is readable 

	- ![](<../Photos/Pasted image 20260309213430.png>)
	- The previous version forced all four arguments to be the same type a but when we look at what the function actually does
		- We only ever compare w and x
		- y and z are only ever described with describe
	- ![](<../Photos/Pasted image 20260309213617.png>)

- ### Built in Typeclasses
	- ![](<../Photos/Pasted image 20260310131945.png>)
	- What show is?
		- ![](<../Photos/Pasted image 20260310132141.png>)
		- Its exactly like the descriptive class we have already been working on but this is the real built in version that Haskell actually uses but instead of describe the function is called show
	- ![](<../Photos/Pasted image 20260310132733.png>)
	- so show [1,2,3,4,5,6] -> converts the list to the string `"[1,2,3,4,5,6]"`
	- take 5 takes the first 5 characters of that string and then print displays it
		- ![](<../Photos/Pasted image 20260311102145.png>)
	- ![](<../Photos/Pasted image 20260311102244.png>)
	- Gives us the length of the string 17
- ![](<../Photos/Pasted image 20260311102520.png>)
- When you define your own data type, Haskell has no idea how to print it unless you tell it how so here when we call print(R)
	- Internally we are calling show R but there is no show instance for Pcolour - you never wrote one so haskell simply does not know how to convert it to a String
- Default implementations
	- ![](<../Photos/Pasted image 20260311102858.png>)
	- Just showing how we can just derive the default implementation of show and now we can actually print R
- What if we do not want the default implementation
	- ![](<../Photos/Pasted image 20260311103136.png>)
	- Example of him creating his own and using red green blue
- Explains that haskell does not automatically give the default implementation of the show type class because sometimes we have a better idea in mind about how to show an element of that type

- #### Custom instance of Eq
	- Lecturer starts by building up to why you would ever want a custom Eq instance. The key inight is that sometimes two things should count as equal even if they do not look identical
	- #### Example
		- The data type he explains is
			- A toy (leaf node) or
			- A stick with two mobiles hanging from each end (a branch)
			- Its a recursive tree structure in that a `Stick` holds two smaller `Mobiles` which could themselves be sticks holding more mobiles
		- #### Problem with normal equality
			- For most types two things are equal if they look exactly the same. 
			- But mobiles are physically different - a stick cam rotate, swapping its left and right sides
			- So for example
				- ![](<../Photos/Pasted image 20260311104033.png>)
		- #### Why we need the custom Eq
			- The default equality would say these rotated mobiles are different because they dont match structurally. But physically they are the same mobile just rotated
			- So you need to write a custom Eq instance that says
				- Two sticks are equal if their children match in either order
	- ![](<../Photos/Pasted image 20260311104717.png>)
	- Toytype is simple -> just three possible toys. It uses deriving (Eq) which just means "just use normal equality"
	- Mobile is recursive -> either a Toy holding a Toytype, or a stick holding two sub mobiles
	- The Custom Eq instance
		- Case 1 -> Two toys are equal if their Toytube is equal hence why we needed the default eq
		- Case 2 -> Two sticks are equal if their children match in either orders so normal orientation or rotated
	- A toy and a stick can never be equal so we return false
- So then he tests a simple case which is the mobile comparing to itself which will correctly return True
- ![](<../Photos/Pasted image 20260311105215.png>)
	- ![](<../Photos/Pasted image 20260311105255.png>)
	- So this also passes
- ![](<../Photos/Pasted image 20260311105325.png>)
- ![](<../Photos/Pasted image 20260311105419.png>)
- Outer stick will hit the rotated case `(w==z && x==y)`:
- `w` = `Toy Meteor` vs `z` = `Toy Meteor` ✅
- `x` = `Stick (Toy Bird) (Toy Cloud)` vs `y` = `Stick (Toy Cloud) (Toy Bird)` here we need to check recursively
	- `Bird` vs `Cloud` in swapped positions
	- So works
- ![](<../Photos/Pasted image 20260311105704.png>)
- This will not work because they are not longer swapped they are just not equal
- Even though we have not defined non equality we can do
	- ![](<../Photos/Pasted image 20260311105753.png>)
- Inheritance not covered in the course for Haskell

### Paradigms Lectures Recap
- #### 2nd lecture
	- ![](<../Photos/Pasted image 20260315185635.png>)
	- Int list is built using two parts. Any punctuation is arbitrary 
		- **Base Case (B.C.):** The simplest possible version of the set.
			- `[]` $\in$ `IntList` (The empty list is a list).
		- **Step Case (S.C.):** How to build a bigger list from a smaller one.
			- If you are **given** a list $L$ and an integer $z$, then $(z : L)$ is also an `IntList`.
			- **Terminology:** $z$ is the **head** (the new item) and $L$ is the **tail** (the existing list).
		- Example
			- - Start with `[]` (Base case).
			- Add $-5$ to get `(-5 : [])`.
			- Add $2$ to get `(2 : -5 : [])`.
	- #### Defining recursive functions
		- Once the set is defined you define functions to handle each case of the set
			- **Base Case:** What is the sum of an empty list?
				- `sum [] = 0`
			- **Step Case:** How do we sum a list with a head ($z$) and a tail ($L$)?
				- `sum (z : L) = z + sum L`
				- 
	- ![](<../Photos/Pasted image 20260315190756.png>)
	- In Haskell, the keyword `data` is used to define a new type (a set).
		- **Finite Sets (Enumerations):** He uses the example of a traffic light: `data Light = Red | Green | Amber`. This just lists the possible values.
		- He then translates the math definition from previous slide into this
			- data IntList = Empty | Colon Int IntList
				- **`Empty`**: This is the **Base Case**. In math, it was `[]`. In Haskell, we give it a name like `Empty`.
				- **`|`**: This "pipe" symbol means "or." It separates the different ways you can build an `IntList`.
				- **`Colon Int IntList`**: This is the **Step Case**.
					- **`Colon`** is the "tag" (or constructor). It tells Haskell, "We are using the step-case method here."
					- **`Int`**: This says the first piece of data must be an integer (the **head**).
					- **`IntList`**: This is the recursive part. It says the second piece must be another `IntList` (the **tail**).
			- Using the definition
				- - **Mathematical version:** `2 : (-5 : [])`
				- **Haskell version:** `Colon 2 (Colon (-5) Empty)`
				- If in doubt bracket everything especially negatives
	- ![](<../Photos/Pasted image 20260315191239.png>)
	- - **Base Case:** `mySum Empty = 0`
	    - This is a direct translation of "the sum of nothing is zero."
	- **Step Case:** `mySum (Colon z l) = z + (mySum l)`

	    - Haskell uses **Pattern Matching** here. When you pass a list to `mySum`, it checks: "Is it `Empty`? Or is it a `Colon` with a head (`z`) and a tail (`l`)?"
	        
	    - If it matches `Colon`, it adds the head to the result of calling `mySum` on the remaining tail.
- ![](<../Photos/Pasted image 20260315191653.png>)
- We now show that the code above is how list works under the hood but in reality we should just be using list
- The professor introduces `mySumb` to demonstrate the built-in list notation. It works exactly like the `IntList` he built, just with different "punctuation."
	- ![](<../Photos/Pasted image 20260315191917.png>)
- The lecturer notes that `[1, 2, 3]` is just a shorthand for `1 : 2 : 3 : []`. The computer sees them as the exact same structure.

- #### Challenge in lecture
	- ![](<../Photos/Pasted image 20260315192129.png>)
	- He sets up this challenge to highlight the limitations of simple recursion. Basically trying to prove that some functions are harder to define than sum
	- He wants you to create a function that calculates the average of a list.
		- **Base Case:** `mean [] = 0` (defined this way just to avoid errors on empty lists).
		    
		- **The Problem:** To find a mean, you need two pieces of information: the **sum** of the elements and the **count** (length) of the elements.
		- Why is it hard?
			- In the step case mean (z:l), knowing the mean of the tail l is not enough to calculate the mean of the whole list
				- Basic recursion works best when the answer for a large structure can be built directly from the answer of the smaller structure and for mean you need more state (the current sum and the current count)
		- Division technicality
			- In Haskell, you cannot divide two `Int` values using the `/` operator because division usually results in a decimal, and Haskell is strictly typed.
				- - **The Fix:** You must use `fromIntegral`.
					- **Syntax:** `(fromIntegral x) / (fromIntegral y)`
					- This casts the integers into a format that allows 
	- **Strategy:** If a function feels too complicated for code, try defining the logic on paper first.

- ## Lecture 3
	- ![](<../Photos/Pasted image 20260315193538.png>)
	- Here the lecturer demonstrates that while you can try to do everything in one recursive block, it is often cleaner to break the problem into two tasks that we already know how to solve recursively: Sum and Length
		- - **`mySum`**: Recursively visits every element to add them up. ($O(n)$ complexity).
		- **`myLen`**: Recursively visits every element to count them. ($O(n)$ complexity).
		- **`mean`**: Instead of being its own "recursive machine," it simply calls the two helper machines and divides their results.
		- #### Quick note
			- In standard Haskell, you'd need to convert the `Int` from `myLen` into a `Float` or `Fractional` type to perform division. He bypasses this briefly, but the takeaway for you is: **Haskell is strict about types—you can't just divide an Int by an Int and expect a decimal without a "cast."**
		- #### Why the Mean was a mean exercise
			- - **The Pattern:** You try to write a recursive function by looking at the "step case" ($z:l$).
    
			- **The Wall:** You realize that to calculate the mean of $(z:l)$, just knowing the _mean_ of the tail $l$ isn't enough. You need to know both the _sum_ and the _count_ of $l$.
			    
			- **The Refactor:** You write helper functions (`mySum` and `myLen`) to "hand you" that missing information.
	- #### Why you would struggle
		- ![](<../Photos/Pasted image 20260315194528.png>)
		- He  uses the mean problem to show information loss and he explains that sometimes, the recursive call on the tail does not give you enough data to solve the problem for the head
		- #### Why he go stuck
			- - **The Scenario:** You have a list where $z$ is the head and $L$ is the tail. You want to find the `mean (z:l)`.
    
			- **The Stuck Point:** You are "allowed" to use `mean l` (the mean of the tail). But the mean is **lossy**.
			    
			- **Example:** A tail of `[1]` has a mean of 1. A tail of `[1, 1, 1, 1]` also has a mean of 1.
			    
			- **The Conflict:** To calculate the new mean when you add a head ($z$), you need to know how many elements were in that tail. The value `1` doesn't tell you if it came from one element or a million elements.
		- To rescue it he performs a creative insight by pulling a helper function to recover the lost information
			- $$\text{mean}(z:L) = \frac{z + (\text{mean } L \times \text{length } L)}{\text{length } L + 1}$$
			- Note how he writes `(mean l) * (myLen l)`. He reminds the class again to **bracket the result**, not the input.
		- #### Extra arguments
			- Sometimes even a helper function is not enogh because the data is not in the input at all. We go into the next exercise where we will need accumalators (extra arguments passed along the recursive chain)
- #### New problem
	- ![](<../Photos/Pasted image 20260315195205.png>)
	- ![](<../Photos/Pasted image 20260315195501.png>)
	- #### Pmax Concept
		- The goal is to transform a list so that every position stores the high water mark (the largest value seen from the start up to that point)
		- Example is
			- - **Example:** `pmax [2, 1, 3, 2, 1]`
			    1. First element is **2**. Max so far: **2**.
			    2. Next is 1. Max so far is still **2**.
			    3. Next is 3. Max so far is now **3**.
			    4. Next is 2. Max so far is still **3**.
			    5. Next is 1. Max so far is still **3**.
			- **Result:** `[2, 2, 3, 3, 3]`
		- #### Why simple recursion fails
			- If you just look at the tail of `[9, 1, 1, 1]`, the tail is `[1, 1, 1]`. By the time the recursion reaches those `1`s, it has "forgotten" that a `9` appeared at the very start.
		- #### New syntax pattern
			- He introduces a new syntax pattern with functions with two arguments and provides an example
				- konst n (x:l) = n : (konst n l)
				- **`n`**: This is the **Accumulator**. It carries a piece of information (the "state") through every recursive step
				- **For `pmax`**: You would pass the "current maximum" as that extra argument.
	- #### Solution 
		- ![](<../Photos/Pasted image 20260315200500.png>)
		- #### Big haskell problem
			- **Immutability:** In Haskell, you cannot "change" a list. If you have the list `[1, 2, 3]`, you can't reach in and turn the `1` into a `2`.
			- **The Result:** To "change" a list, you must build an entirely **new** list based on the old one. This is why the recursive call doesn't just modify the current list—it creates a brand new structure element by element.
		- #### Solution hrmax
			- **The Base Case:** `hrmax [] m = []`
				- If the list is empty, we are done. We don't care what the current max (`m`) was.
			- The step case
				- ![](<../Photos/Pasted image 20260315200923.png>)
				- If the current element z is bigger than our memory m, then z is the new high value. We put z in the new list and pass z as the memory for the rest of the list
				- If m is still bigger
					- We put m in the new list and keep passing m down the line
		- #### Accumalator trick
			- The lecturer emphasizes that this is a "general principle": **When you realize your recursive function doesn't have enough information to make a decision, add an extra argument to store that information and pass it along.**
- #### Lecture 4
	- ![](<../Photos/Pasted image 20260315201952.png>)
	- The answer is 4,4,4,4 because no item is greater than it
	- The Stuck strategy for the Lab
		- - **Try it Naively:** Try to write the function with just the base case and step case.
    
		- **Identify the Gap:** When you get stuck, don't panic. Literally write down: _"What information am I missing to make this decision?"_
		    
		- **Add the Context:** Once you identify the missing info (like "the max of the elements that came before"), create a helper function that takes that info as an extra argument.
	- #### Rmax
		- Rmax stand for running maximum and the reason he introduces is because if you only had hrmax you would need to type
			- hrmax [1, 2, 3] 0 
			- he problem is that the `0` is **internal logic**. The person using your code shouldn't have to know that the algorithm needs a `0` to start. They just want to pass a list and get a result. `rmax` hides that "internal" detail.
		- Rmax is really like a wrapper which just hands it off to hmrax but with the starter memory value 
			- ![](<../Photos/Pasted image 20260315203126.png>)
- #### Another Strategy for the lab
	- ![](<../Photos/Pasted image 20260315203833.png>)
	- In a language like Python, you use a `for` loop and a variable (like `cmax` for the current max) to keep track of state. Haskell doesn't have "changing" variables, so the lecturer suggests this translation rule:

	- **Every variable** in your pseudo-code becomes an **Extra Argument** in your Haskell function.
	- #### Example
		- ![](<../Photos/Pasted image 20260315204807.png>)
		- The variables are the list itself and cmax then in haskell you turn those into -> hrmax list cmax
	- #### Advice for lab
		- The lecturer suggests using this as an **"Emergency Strategy."**

		1. Try to think "Haskell-first" (The Wrapper/Helper pattern).
		    
		2. If your brain is totally frozen, write the pseudo-code with loops.
		    
		3. Map every loop-variable to a function argument.
		    
		4. Once it works, **refactor** it. You’ll often realize that half of those arguments aren't actually doing anything useful once the recursion is running.

- #### New example
	- ![](<../Photos/Pasted image 20260315210927.png>)
	- Now we start to model more complex, real world data structures in this case a branching plant
	- #### Modelling the FL Data type
		- The goal is to represent a tree structure where the "leaves" are flowers (either open or closed) and the "nodes" are branching points. He explores two ways to mathematically define this set.
		- #### Strategy A: Multiple Base cases
			- **Base Case 1:** `Open` $\in$ `FL`
			- **Base Case 2:** `Closed` $\in$ `FL`
			- **Step Case:** Given $L, R \in$ `FL`, then `Branch L R` $\in$ `FL`.
		- #### Strategy B: Factoring out "Stages" (Haskell way)
			- Here we separate the state of the flower from the structure of the tree
				- **Define Stages:** `Stages = {Open, Closed}`
				- **Base Case:** If $s \in$ `Stages`, then `Flower s` $\in$ `FL`.
				- **Step Case:** If $L, R \in$ `FL`, then `Branch L R` $\in$ `FL`.
		- #### Structural Decisions
			- - **Full Binary Tree:** If you only have `Branch L R`, every junction _must_ have two paths.
    
			- **Irregular Tree:** To model a branch that doesn't split (just a "stick"), you would need an extra step case like `Stick L`, which only takes one sub-tree instead of two.
	- #### Connection to the lab
		- The lecturer explicitly notes that this is "miniature" version of your lab task.

		- **Lab Task:** A **four-branching** tree structure (Quaternary tree).
		    
		- **Lecture Example:** A **two-branching** structure (Binary tree).
		    
		- **The Logic:** Instead of `Branch L R`, your lab code will likely look like `Branch T1 T2 T3 T4`.
	- #### Translating Strategy B
		- ![](<../Photos/Pasted image 20260315212912.png>)
		- ![](<../Photos/Pasted image 20260315212642.png>)
		- Here we go with the implementation of a full binary tree to avoid logic of sticks
		- - **`Stage`**: A simple enumeration of states.
    
		- **`Flower Stage`**: The **Base Case**. It wraps a `Stage` value.
		    
		- **`Branch Plant Plant`**: The **Step Case**. It is recursive because it contains two more `Plant` structures.
		    
		- **`deriving (Eq, Show)`**: The lecturer repeats that this is a "magic incantation."
		    
		    - **`Eq`** allows you to use `==` to compare two plants.
		        
		    - **`Show`** allows Haskell to use the `print` function to display the plant in the console
	- #### New challenge: Symmetry
		- - A `Flower Open` is symmetric with another `Flower Open`.
    
		- A `Branch (Flower Open) (Flower Closed)` is **not** symmetric because the leaves don't match.
		- For a complex `Branch L R` to be symmetric, the sub-tree `L` must be the mirror of sub-tree `R`
		- ![](<../Photos/Pasted image 20260315213315.png>)
	- #### Strategies
		- ![](<../Photos/Pasted image 20260315214449.png>)
		- There is a mistake here stage should be flower
		- #### The mirror helper function
			- This will take two plants and checks if one is the reflection of the other
				- **Base Case (Flowers):** `mirror (Stage x) (Stage y) = x == y`
					- Two flowers are mirrors if their stages (Open/Closed) are identical.
				- Step case is
					- mirror (Branch a b) (Branch x y) = (mirror a y) && (mirror b x)
					- To understand why it looks like this understand that if we wanted to see if they were mirror images you would not compare left with left. You woulc compare the outside branches and the inside branches hence
						- **`mirror a y`**: We take the **Left** branch of the first plant (`a`) and compare it to the **Right** branch of the second plant (`y`).
						- **`mirror b x`**: We take the **Right** branch of the first plant (`b`) and compare it to the **Left** branch of the second plant (`x`).
				- Anything else is false
			- #### Splant wrapper
				- Just like with rmax we use a simple wrapper to kick off the process
					- **Single Flower:** `splant (Stage x) = True`
						- A single flower is naturally symmetric on its own.
					- **Branching Plant:** `splant (Branch a b) = mirror a b`
						- To see if a plant is symmetric, we just ask if its left branch (`a`) is a mirror of its right branch (`b`).
- ### Lecture 4
	- ##### Discussion at the start
		- Quick note on the error he made
			- **The Error:** He had written `mirror (Stage x) (Stage y)` instead of `mirror (Flower x) (Flower y)`.
			- **The Lesson:** In Haskell pattern matching, you must match on the **Constructor** (the tag, like `Flower` or `Branch`), not the **Type** (the set name, like `Stage` or `Plant`).
	- #### Defining the shady function
		- We move on to a new function called shady
			- A plant is shady if the outermost flowers (the extreme left and extreme right) are open and every single flower in the middle is a bud (Closed)
				- **The Logic:**
					- **Extreme Left:** The flower reached by only taking `Left` branches.
					- **Extreme Right:** The flower reached by only taking `Right` branches.
					- **Middle:** Any flower reached by a mix of `Left` and `Right` moves.
	- #### Strategies to solve this
		- He presents a number of strategies to solve this and I think the stack approach is probably the best
			- As you go down the tree, you pass a "stack" (a list of moves like [Left, Left, Right]) as an extra argument
				- **Logic:** When you hit a flower, you look at your stack. If the stack is all `Left`s or all `Right`s, it's an "extreme" flower.
				- Pro: Very precise keeps all strucural information
- #### His attempt at implementing
	- ![](<../Photos/Pasted image 20260316102203.png>)
	- The lecturer identifies a core problem with simple recursion for this specific task. He points out that if you just use shady (Flower x) = True, you lose the ability to tell where that flower actually is in the plant.
	- Suppose the step case was shady (Branch l r) = (shady l) && (shady r)
	- ![](<../Photos/Pasted image 20260316103155.png>)
	- #### Useless information problem
		- Imagine you have a small plant: Branch (Flower Open) (Flower Bud)
		- #### The call
			- ![](<../Photos/Pasted image 20260316102902.png>)
		- ### Why?
			- The sub tree l knows its a flower and knows its open but it only returns a single boolean True
			- By the time True gets back to the parent Branch it has no idea which flower returned true so it is blind
	- #### Another attempt at the problem
		- ![](<../Photos/Pasted image 20260316103548.png>)
		- Now we decide to give the function an extra argument to carry information
		- We add a boolean argument called e
			- Intent e stands for extreme
				- If **`e`** is `True`, the function is told: _"You are an extreme flower (on the far left or far right edge)."_
				- - If **`e`** is `False`, the function is told: _"You are a middle flower."_
			- #### The base case
				- - **`if e`**: "If I'm told I'm an extreme flower, I'm only happy (True) if I am `Open`."
			    - **`else`**: "If I'm told I'm a middle flower, I'm only happy (True) if I am a `Bud`.
			- #### The new issue
				- ![](<../Photos/Pasted image 20260316104041.png>)
				- Basically e is not enough information for certain cases including branching cases
		- #### What if we use two booleans
			- ![](<../Photos/Pasted image 20260316104415.png>)
			- #### Base case
				- - **`if (el || er)`**: "If I am on the extreme left **OR** the extreme right, I am an 'Edge' flower. I must be `Open`."
    
				- **`else`**: "If I am neither, I am a 'Middle' flower. I must be a `Bud`."
			- #### Step case
				- **To the Left Child (`l`):**
					- It passes **`el`** (The left child is on the extreme left only if the parent was).
					    
					- It passes **`False`** for the right flag (Because a left child can never be the extreme right edge of the whole plant).
				- **To the Right Child (`r`):**
					- It passes **`False`** for the left flag (A right child can never be the extreme left edge).
					    
					- It passes **`er`** (The right child is on the extreme right only if the parent was).
			- He mentions that the ingenious solution is always related to figuring out what parameters to pass in the recursion so here we try zero then 1 then 2 and now it works. We only got to this solution from a series of misfortunes we didnt get to it straight away.
			- Complete solution with the wrapper to get it started 
				- ![](<../Photos/Pasted image 20260316105051.png>)

- ## Other strategies
	- ![](<../Photos/Pasted image 20260316105408.png>)
	- The shady_l strategy is horrible so lets just ignore it lets look at shady_s
	- Instead of squashing the tree you pass a stack (A list of moves) down through the recursion
		- #### Step case
			- ![](<../Photos/Pasted image 20260316105845.png>)
			- When moving left we push true onto the stack
			- When moving right we push false onto the stack
		- #### Base case (using the path)
			- When we reach a flower, we look at our backpack of moves
			- **Extreme Edge:** If `list_all s True` (all moves were Left) or `list_all s False` (all moves were Right).
			- **The Decision:** If on an edge, the flower must be `Open`. If the moves were a mix, it's a middle flower and must be a `Bud`.
		- This is the best way