- ![](<../Photos/Pasted image 20260427121256.png>)
- We have a program using vectors and we show the concept of borrowing again
	- We initialise a mutable vector s with values [4,5,6]
	- The vector is modified directly using the push method increasing its length
	- We then do immutable borrowing -> A reference is created as an immutable borrow of s
		- The program then calls len on both the reference x and the original vector s
	- Then a mutable reference t is created 
	- The vector is mutated through this reference using the push method
	- The program then prints the length via t and s
	- #### Some key insights
		- .Len() is identified as a non-mutating operations
		- Because .len() can be called on an immutable borrow x the compiler guarantees that the operations does not modify the underlying object
		- ##### Borrowing logic
			- We also demonstrate that Rust allows switching between immutable and mutable borrows within the same scope, provided they follow the compilers safety rules
- ![](<../Photos/Pasted image 20260427121917.png>)
- In the updated code where we have added the print statement at the endwe get a compilation error because an immutable borrow and a mutable borrow are active at the same time and rust enforces a strict rule
	- If a mutable borrow is active, no other borrows (mutable or immutable) can exist for that same data
- ![](<../Photos/Pasted image 20260427122049.png>)
- Here we define a lifetime as the span between when a borrow is created and its last use
- The naming convention is rust is explicitly named lifetimes and its prefixed with 'm
- ![](<../Photos/Pasted image 20260427122136.png>)
- We visualise the overlap with x being 'm and 'n being t
- But since we added that print statement we cause the overlap causing the compile error

- ![](<../Photos/Pasted image 20260427122620.png>)
- We can fix this by moving the print before the start of the other reference


- #### Another example
	- ![](<../Photos/Pasted image 20260427122712.png>)
	- Here we go through the idea that a new scope can be created using a pair of braces {}
		- Variables defined inside a scope like b and y go out of scope when the closing brace is reached 
		- Any borrows of a variable like the borrow of b must have their lifetimes end when that variable goes out of scope so here y is borrowing b
	- Pattern matching
		- We use some pair syntax to perform multiple assignments simultaneously
			- Pattern matching is usually a high level language feature but its presence in a system level language like rust shows how modern it is
			- This allows for a convenient way to perform two related borrows as the same time by matching the pair of variables on the left with the pair of values on the right
	- Value Persistence
		- X is declared on line 5 outside the inner scope its a reference to a vector of 32 bit integers 
		- Then x is assigned a value which is the borrow of a on line 9 inside the inner scope
		- So because x was declared outside the braces, it survives after the inner scope so it allows the program to print the length o
	- ![](<../Photos/Pasted image 20260427122916.png>)
	- - **2**: Printed from `a.len()` (Vector `a` has 2 elements: `[6, 5]`).
    
	- **3**: Printed from `y.len()` inside the scope (Vector `b` has 3 elements: `[7, 8, 9]`).
	    
	- **2**: Printed from `x.len()` outside the scope (Reference `x` points to `a`, which has 2 elements)
- ![](<../Photos/Pasted image 20260427124101.png>)
- In this version x is assigned to b and y is assigned to a 
- This causes an error because x is declared in the outer scope and now its attempting to hold a reference to b declared in the inner scope 
	- The reference cant outlive the value its pointing to



- ##### Lifetime annotations
	- ![](<../Photos/Pasted image 20260427124830.png>)
	- We introduce lifetime parameters in functions and the core idea is that the rust compiler is smart enough to see through "tricks" like hiding a swap inside a function
	- #### The trick he tries
		- The instructor attempts to bypass the previous error by creating a function nice that swaps two references internally
			- **Inputs:** Takes two references to vectors (`x`, `y`).
			- The logic is to return them in reverse order
			- The goal is to see if calling nice(&a, &b) would confuse the compiler about which reference  belongs to which variable 
	- However the compiler rejects this function immediately. It does not even get to the swap logic because the function signature itself is ambiguous
		- The problem -> The function takes two inputs and returns two outputs. Rust does not know if the first return value is tied to the first input or the second input
		- If one input lives a long time and the other is short lived returning them without clear labels makes it impossible for the compiler to guarantee memory safety
- ![](<../Photos/Pasted image 20260427125725.png>)
- Now we define the function so that it looked like no swapping was happening even though it was
	-` fn nice<'m, 'n>(x: &'m Vec<i32>, y: &'n Vec<i32>) -> (&'m Vec<i32>, &'n Vec<i32>)`
	- This tells rust -> The first thing I return is tired to the lifetime of x 'm and the second thing I return is tied to the lifetime of y 'n
	- But in reality the body is (y, x);
	- The compiler will catch this immediately so it does not just look at the signature but ensures the code inside matches the labels
	- #### Clearer explanation
		- - You labelled the first output as having lifetime `'m`.
    
		- In the body, you put `y` in that first slot.
		    
		- However, `y` was defined as having lifetime `'n`.
		    
		- The compiler says: **"Wait, you promised data from 'm, but you gave me data from 'n."**
- ![](<../Photos/Pasted image 20260427130151.png>)
- So now we changed the signature to match the logic
	- It now says the first thing I return is y with lifetime 'n
	- Now the compiler is happy with the function itself
- Eventhough the function is valid the caller (main) is now in trouble
	- **The Call:** `(x, y) = nice(&a, &b);`
	- Because of the function signature rust knows that the first value is a borrow of b and this is assigned to x
	- The lifetime of x was declared on line 10 it is used in line 18
	- While b dropped at line 16
	- The reference is a dangling pointer
- ![](<../Photos/Pasted image 20260427130725.png>)
- If we change the inputs its just the original
- (x, y) = nice(&b, &a);
	- But then internally nice takes these as puts the second input into the first return slot 
	- And puts the first into the second slot
	- So we didnt trick anything
- ![](<../Photos/Pasted image 20260427131538.png>)
- He emphazises that rust is unique because it makes lifetimes a part of the languages formal semantics
	- A lifetime is not just some abstract concept you can think of it as a specific stretch of code or line numbers where a value exists
	- Unlike other languages where lifetimes are hidden or handles by a garbage collector 
- When to use annotations
	- The compiler can sometimes guess the lifetimes which is why simpler funcitons dont always need them
	- When the compiler cant infer the relationship like with multiple inputs/outputs we use the angle square bracket syntax to declare lifetime names similar to like variable names
		- The compiler uses these annotations to perform checks at two levels
			- Inside the function so like checking the body 
			- Then at the function call itself. So it ensures the actual variables being passed in as arguments live long enough to satisfy the contract you wrote in the function signature
- #### The trade-off
	- There is a learning curve
		- **The Cost:** It can be "extremely frustrating" when code you know is logically sound won't compile because the compiler is not sophisticated enough to see the correctness without (or even with) annotations.
		- **The Benefit:** You gain a **memory-safe** language that is as performant as C, but with modern features like pattern matching. It fundamentally eliminates a "whole class of memory errors" (like dangling pointers) common in languages like C.