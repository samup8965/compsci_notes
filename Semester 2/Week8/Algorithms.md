- We start a new topic which is algorithms from Number Theory
- We will look through several classic algorithms and motivate them through their use in an encryption scheme called El Gamal Encryption

- #### Some learning objectives for this week
	- 1. Use Euclid's Algorithm to compute the Greatest Common Divisor/Highest Common Factor of two numbers.
	1. Describe the concept of a primitive root of a prime number
	2. Describe how modular arithmetic relates to regular arithmetic and discuss how multiplication and inverses in modular arithmetic differ from the concept in regular arithmetic.
	3. Use Fast Modular Exponentiation to compute the value of  for numbers a, b and p
	4. State and justify the complexity of Fast Modular Exponentiation
	5. Use Euclid's Extended Algorithm to find the multiplicative inverse of a number in 
	6. Describe the concept of a one-way function in cryptography
	7. Explain why modular exponentiation is a good candidate one-way function
	8. Generate a public key for El Gamal Encryption
	9. Encrypt a number using El Gamal Encryption
	10. Decrypt a message using El Gamal Encyption
	11. Explain how El Gamal Encryption preserves the secrecy of messages exchanged using it
	12. Explain why the El Gamal decryption process works

- #### El Gamal Encryption
	- ![](<../Photos/Pasted image 20260323111000.png>)
	- #### One way functions
		- A one-way function is one that is easy to compute but hard to invert
			- SO you can encrypt easily but its hard to recover the original message from the encrypted version
		- ##### Formal definition
			- The more formal way of putting it is
				- It can be computed in polynomial time, BUT
				- Any polynomial time randomised algorithm F that tries to compute a pseudo-inverse for f succeeds with only negligible probability
					- So even if an attacker tries a guessing game approach guessing what inverse might be and checking -> the probability of actually landing on the correct inverse is very small
				- Important to note that the hardness applies not just in the worst case but also in the average case meaning its hard to invert on typical inputs not inputs that are made to be hard
	- ![](<../Photos/Pasted image 20260323111610.png>)
	- p is generally a prime number
	- This is a one way function because
		- computing y given a,b and p is easy
		- But finding b given y,a and p is in average case hard
	- #### How it relates to encryption
		- b is your secret message
		- You encrypt it and send it -> the result is y
		- An interceptor may have access to y,a and p which are the public key components but cannot feasibly recover b
		- However the intended recipient holds some additional information about the relationship between a and p which allows them to decrypt an recover p
- ![](<../Photos/Pasted image 20260323112449.png>)
- #### Public Keys
	- ElGamal encryption creates public keys by finding primitive roots modulo n of a prime number
		- Concepts
			- Finding primitive roots
				- Not required but know what they are
			- Checking if two numbers are relatively prime
				- Required -> need to be able to do this
		- To check whether two numbers are relatively prime we use 
			- **Euclid's Algorithm**
- ![](<../Photos/Pasted image 20260323112804.png>)
- To encrypt a message you need to
	- 1. Find a number k that is relatively prime to p-1
		- Where p is the prime number appearing in the recipients public key
	- 2. Compute $a^b  mod k$ -> this is done twice since El gamal sends two numbers as part of the encrypted message 
	- #### Why a special algorithm is needed
		Computing a^b mod k directly causes problems when numbers are very large
		- Naively computing a^b first generates **astronomically large numbers**
		- This leads to **integer overflow** issues
	- The solution is the Fast modular Exponentiation algorithm which avoids generating huge intermediate numbers by interleaving the exponentiation and modular reduction steps
- ![](<../Photos/Pasted image 20260323113724.png>)
- To decrypt a message, the recipient needs to find the inverse modulo of a number such that
	- a×b≡1(modp)
		- Meaning that inverse modulo p -> given a number a, its inverse is a number b such that we get the equation at the top
- #### Two options for this
	- Euclids Extended Algorithm - primary method for finding modular inverses
	- Fast Modular Exponentiation -> Can also be used for this 
	- Need to choose
- Putting it together we have 
	- Generating a public key
	- Encrypt a message
	- Decrypt a message

- #### Using a calculator to Calculate Modulus
	- ![](<../Photos/Pasted image 20260323114520.png>)
	- Say you have 23 mod 20 
	- 23 divided by 20 = 1.15
	- Subtract the number before the decimal point which is 1 to get 0.15
	- Then do 20 * 0.15
		- I do the same thing but instead I multiply by the one and then figure out whats left her way just tells you straight away
- #### Euclids Algorithm
	- We go through an example of using euclids algorthm to calculate the greatest common divisor/ Highest common factor of two numbers
	- ![](<../Photos/Pasted image 20260323115532.png>)
	- If the gcd(a,b) = 1 same thing for hcf then a, b are said to be relatively prime 
	- The algorithm works in a recurisve way such that
		- gcd(a,b)=gcd(b, amodb)
	- So to find gcd(a,b) you reduce it to gcd(b, a mod b) and keep repeating until you reach a base case
		- This involves lots of modulus calculations so its something to get comfortable with
	- ![](<../Photos/Pasted image 20260323120406.png>)
	- The straight forward algorithm is here
	- Apparaently the reading has another variation with subtraction (The one I hated)
	- #### Walkthrough example
		- ![](<../Photos/Pasted image 20260323120827.png>)
- ### Modular Arithmetic, Primitive Roots and Public keys
	- ![](<../Photos/Pasted image 20260323121950.png>)
	- We have the set  ℤₙ
		${Z}_n = \{0, 1, \ldots, n-1\}$

- This is the set of all integers from 0 up to n−1. Arithmetic in ℤₙ works as normal, except that when a number exceeds n, it **wraps back around to the beginning**.
- #### Addition and multiplication in Zn
	- In the picture and they work largely as normal
	- You take the modulus of each part and then combine then by either multiplying or adding and doing the modulus of the whole thing
- #### Multiplicative inverses
	- Modular arithmetic behaves differently from regular arithemetic here
		- **Multiplicative inverses are integers**, not fraction
		- Example in the picture
	- In regular arithmetic you can always find a fractional inverse but in Zn there may be numbers where no integer in the set that multiplies with to to give 1 -> the multiplicative inverse does not exist
- ![](<../Photos/Pasted image 20260323122707.png>)
- However if we have the set $\mathbb{Z}_p$ as the set of integers from $0$ up to $p-1$. Where p is a prime number this has a special property where every element except 0 has a multiplicative inverse
- #### Role of greatest common divisor
	- An element x has a multiplicative inverse in $\mathbb{Z}_n$ if and only if 
		- $$\gcd(x, n) = 1$$
		- In the case where n is a prime number and x is not a multiple of p then we automatically satify this condition because a prime number has no divisors other than 1 and itself
	- #### We use some identities
		- If $\gcd(x, n) = 1$ then there exists some integers a and y such that $ax + ny = 1$.
		- By rearranging this to By rearranging this to $ax - 1 = (-y)n$ it shows that $ax - 1$ is a multiple of n
		- And in modular arithmetic this means $ax \equiv 1 \pmod{n}$. -> because its one away right
		- Hence the value a serves as the multiplicative inverse of x
- ![](<../Photos/Pasted image 20260323123638.png>)
- We introduce some notation used to distinguish numbers that have multiplicative inverses from those that do not
- The speaker defines $\mathbb{Z}_n^*$ as the subset of numbers less than n that possess multiplicative inverses modulo n
	- In general modular arithmetic ($\mathbb{Z}_n$), not every number has an inverse.
	- The "star" symbol specifically filters the set to include only those elements that are "invertible."
- #### Application to prime numbers
	- - **The Rule:** For any prime number $p$, every number from $1$ to $p-1$ is guaranteed to have a multiplicative inverse because they are all relatively prime to $p$.
    
	- **The Set:** Consequently, for a prime $p$, the set is explicitly:
    
    $$\mathbb{Z}_p^* = \{1, 2, 3, \dots, p-1\}$$
    - Notice how 0 is not here

- #### Generators
	- ![](<../Photos/Pasted image 20260323125849.png>)
	- ![](<../Photos/Pasted image 20260323125912.png>)
	- Introduce the concept of the order of an element and how it relates to generators
	- #### Example with 2
		- - $2^1 = 2 \equiv 2 \pmod 7$
		- $2^2 = 4 \equiv 4 \pmod 7$
		- $2^3 = 8 \equiv 1 \pmod 7$ (Since $8 = 7 + 1$)
		- Because $2^3$ reaches 1, the cycle repeats 2,4,1,2,4,1 and so on hence the order of 2 in $\mathbb{Z}_7^*$ is 3 because it only covers 3 of the possible 6 numbers in the set
	- #### Example with 3
		- - $3^1 = 3 \equiv 3 \pmod 7$
    
		- $3^2 = 9 \equiv 2 \pmod 7$
		    
		- $3^3 = 6 \equiv 6 \pmod 7$
		    
		- $3^4 = 18 \equiv 4 \pmod 7$
		    
		- $3^5 = 12 \equiv 5 \pmod 7$
		    
		- $3^6 = 15 \equiv 1 \pmod 7$
		- The order of 3 in $\mathbb{Z}_7^*$ is **6**.
		- Because the order of 3 is equal to the total number of elements which is p -1 = 6, the number 3 is the generator as it hits every single number in the set before it cycles this is shown in the slide below
			- ![](<../Photos/Pasted image 20260323130420.png>)
		- Generators are useful because the increase the search someone would need to find your secret key
	- ![](<../Photos/Pasted image 20260323130534.png>)
	- Here we discuss how we create the public key which is easy to share but nearly impossible to pick without the owners secret using the concepts we have learned
	- #### Building blocks
		- We define the three main components needed for El Gamal
			- **A Prime ($p$):** A large prime number that defines the mathematical space.
			- **A Generator ($g$):** Also called a "primitive root." As discussed in the previous example with the number 3, a generator is useful because its powers cycle through every possible number in $\mathbb{Z}_p^*$. This maximizes the "search space," making it harder for an attacker to guess the secret.
			- **A Private Key ($x$):** A secret number chosen by the recipient from the set $\mathbb{Z}_p^*$. This is never shared.
		- The recipient calculates their public key using the formula
			- $$(p, g, g^x \pmod p)$$
			- Even if an attacker knows p,g and the result of $g^x \pmod p$ it is computationally complex to figure out what x is
			- We could use brute force so checking every number to find x while in real cryptography, p is so large that even the fastest computer cannot finish in reasonable time
		- #### Example
			- ![](<../Photos/Pasted image 20260323131315.png>)
			- Following the formula we assign the following values
				- **Choose a Prime ($p$):** $p = 7$.
				- Choose a generator which we know is 3 from before
				- Choose a private key -> 3 which we keep to ourselves
			- To calculate the public key we do first 
				- $g^x \pmod p$
					- - **The Math:** $3^3 \pmod 7$
					- **The Result:** $3^3 = 27$.
					    
					- **Modular Reduction:** Since $3 \times 7 = 21$, we find the remainder: $27 - 21 = 6$.
					    
					- **Final Value:** $27 \equiv 6 \pmod 7$.
			- Public key released to the world is 
				- $$(7, 3, 6)$$
			- While we know the number is 6 and anyone can see that it is difficult in a large scale system to work backward to find that the secret x was 3 
		- Why do we need fast modular exponentation
			- Well in this example we calculated  $g^x \pmod p$ quite quickly but you can imagine if x was 2048 bits long this would take forever hence why we need this technique - we learn it below
- ### Fast Modular Exponentiation and Discrete Logarithms
	- ![](<../Photos/Pasted image 20260323132028.png>)
	- We have two algorithms and the two textbooks have different representations of the fast modular exponentiation algorithm and these are actually the same algorithm but they look different
	- We start on the one with the right - introduction to algorithms
		- Both methods aim to calculate $a^b \pmod n$ (or $a^p \pmod n$ 
		- #### Right side
			- Suppose we are trying to figure out $3^{13} \pmod 7$.
			- $a = 3, b = 13, n = 7$ and c = 0 and d = 1
			- This version uses the binary representation of the exponents b
				- For example to find binary of 13 we have 1101
				- The number of bits is 4 but since we start counting from 0 k would be 3 in this instance and hence our bits are
					- $b_3=1, b_2=1, b_1=0, b_0=1$.
				- We start with the leftmost bit 
					- c = 0 still
					- d = (d * d) mod n -> $1^2 \pmod 7 = \mathbf{1}$
					- if (b_i == 1) ... d = (d * a) mod n -> $1 \times 3 \pmod 7 = \mathbf{3}$ so now d is 3. C = 1
					- Next loop
						- d = (d * d) mod n -> $3^2 \pmod 7 = 9 \equiv \mathbf{2}$
						- c = 2
						- if (b_i == 1) ... d = (d * a) mod n -> $2 \times 3 \pmod 7 = \mathbf{6}$ and c = 3
						- Next loop
							- i = 1
							- c = 6
							- d = (d * d) mod n -> $6^2 \pmod 7 = 36 \equiv \mathbf{1}$
							- b1 is not 1 so we skip and last loop
								- d = (d * d) mod n -> $1^2 \pmod 7 = \mathbf{1}$ 
								- b0 is 1 so $1 \times 3 \pmod 7 = \mathbf{3}$
								- c = 13
		- Instead of doing 13 multiplications we did 4 squarings
		- c just represents the running total of the exponent - needed for proofs
		- Here she does a run through of another example
			- ![](<../Photos/Pasted image 20260323135958.png>)
		- #### What are we actually doing though
			- When we have $a^{13}$ means $a \cdot a \cdot a \dots$ (13 times). but by using a binary representation $$13 = 8 + 4 + 1$$
			- It changes the problem to $$a^{13} = a^8 \cdot a^4 \cdot a^1$$
			- Instead of many multiplications we square the previous result which leads in 3 multiplications
			- We also mod at every step so we ensure everytime we multiply we never go past n
	- #### Left side 
		- ![](<../Photos/Pasted image 20260323135614.png>)
		- In this version we drill down to the base case and then perform the maths on the way out
		- So we have
			- - **Target:** $7^{11} \pmod{10}$
			- **$a = 7, p = 11, n = 10$**
		- The algorithm keeps calling itself over and over and halves itself depending on whether its even or odd
			- ![](<../Photos/Pasted image 20260323140352.png>)
			- Once were at the value t is returned by the previous call
			- Then we do two bits of math depending on whether its even or odd
		- #### How is it similar to the other algorithm
			- In the other one we would also multiply by if we were at a 1 bit in this algorithm we multiply by a when its odd(theres some reasoning to why being a 1 bit and odd result is having to multiply by a but I am skipping that)
- ![](<../Photos/Pasted image 20260323140950.png>)
- The discrete logarithm is the inverse of modular exponentiation
- The goal is that if you are given the base b, the result y modulo n you must find an x such that
	- $$b^x \equiv y \pmod n$$
- The easy direction as we saw is the algorithm we used by squaring and multiplying to calculate y when we know x
- There is no known algorithm to find x if you only know y
- This imbalance makes modular exponentiation a one way function 
- ![](<../Photos/Pasted image 20260323141513.png>)
- We explain the encryption phase so now that we have published the public key the sender uses it to hide the message M
- #### Ingreidents
	- To encrypt a message you need
		- **The Public Key $(p, g, y)$:** $y$ is the recipient's public value (which was $g^x \pmod p$).
		- **The Message ($M$):** This must be represented as a number.
		- **An Ephemeral Key ($k$):** This is a **random** integer picked by the sender for _this specific message_. It must be relatively prime to $p-1$.
	- #### Calculations
		- **$a = g^k \pmod p$**:
		- **$b = M \cdot y^k \pmod p$**:
	- Send the pair
	- #### Example to make it more clear
		- Say you want to send a secret message M to a friend and you look up their public key ($p, g, y$) which lets say is
			- - **$p = 7$** (The prime "clock" we are working on).
    
			- **$g = 3$** (The generator).
			    
			- **$y = 6$** (Their public value, which is actually $g^{private\_key} \pmod p$).
		- #### You as the sender
			- You the sender have a message lets say its M = 2 and to hide it you must do
				- You pick a random number k that is relatively prime to p - 1 say its 2 and we cant tell anyone this
				- Then we calculate
					- $a = 3^2 \pmod 7 = 9 \pmod 7 = \mathbf{2}$ 
					- This a is a hint that only the recipient can decode using their private key
				- Then we use you friends private key to scramble the message 
					- $b = M \cdot y^k \pmod 7$
					- - $b = 2 \cdot 6^2 \pmod 7$
    
					- $b = 2 \cdot 36 \pmod 7$
					    
					- Since $36 \pmod 7$ is $1$ (because $7 \times 5 = 35$), then $b = 2 \cdot 1 = \mathbf{2}$
			- You send the pair (2,2)
			- #### What an attacker sees
				- The attacker sees this and see b = 2 but they dont know if thats the message or scrambled
				- To unscramble it they need k
					- They need to solve -> $3^k \equiv 2 \pmod 7$ which is the discrete logarithm problem
			- ### Key takeaway
				- a -> this is the hint for the reciever 
				- b -> The scrambled message
- ## Calculating multiplicative inverse
	- ![](<../Photos/Pasted image 20260323144235.png>)
	- I cover the reasoning in the first four bullets in my notes
	- We come the conclusion though that we need to use Euclids Extended algorithm to compute and i and j and then we can use it to find the multiplicty inverse of a number
	- We also may need to do some transformations when we arrive at our numbers in case its negative 
	- ![](<../Photos/Pasted image 20260323144456.png>)
	- In this algorithm we keep track of those extra numbers i and j as we go along 
		- Base case b = 0
			- The greatest common divisor is a
		- **The Recursive Step:** It calls itself with $(b, a \pmod b)$.
	- However while we do this we return two number i and j now at the base call i and j are 1 and 0
	- In the step case
		- The new i becomes the old j
		- The new j is calculated as i - (j.r) where r is the quotient (a/b)
- #### Example of this
	- In the future doing this by hand would help
		- ![](<../Photos/Pasted image 20260323150908.png>)
		- Best way to learn this is just to trace on a piece of paper
- #### Alternative way
	- ![](<../Photos/Pasted image 20260323151015.png>)
	- We present an alternative shortcut to finding a multiplicative inverse that specifically works when your modulus is a prime number p
	- Fermat’s Little Theorem states that for any integer $a$ and prime $p$:

		$$a^{p-1} \equiv 1 \pmod p$$
		By using basic exponent rules, you can split $a^{p-1}$ into:

$$a \cdot a^{p-2} \equiv 1 \pmod p$$
#### Example
- **multiplicative inverse of 3 modulo 7**
	- - $a = 3$
	- $p = 7$
	- I have done it on paper but basically 
	- a^p-2 is the number you use and you modulo p to get your inverse
- ![](<../Photos/Pasted image 20260323153431.png>)
- #### Receiver perspective
	- We recieved the pair (a,b)
	- Where a is the hint ($g^k \pmod p$) and b is the message ($M \cdot y^k \pmod p$)
	- But we do not k (the senders secret ) and we dont know M
- #### How it works
	- She explains that even though you dont know k, you do know a and you know your own secret x
		- You calculate $a^x \pmod p$.
		- Because a is just $g^k$  then $a^x$ is actually $(g^k)^x = \mathbf{g^{kx}}$.
		- Remember that y = $g^x \pmod p$
		- Now look at the scrambled message b it was multiplied by $y^k$. but since $y = g^x$  then $y^k = (g^x)^k = \mathbf{g^{xk}}$
		- What is the result?
			- Your calculated value ($a^x$) is the **exact same** as the  ($y^k$) used to hide the message!
	- #### The inverse 
		- SO we actually have the message M multiplied by some number and we want it on its own.
		- Remember that some number we know we need to find its multiplicative inverse
			- **Calculate the value:** $S = a^x \pmod p$.
			- **Find the Inverse:** Use the **Fermat Shortcut** ($S^{p-2} \pmod p$) or **Extended Euclid** to find $S^{-1}$.
			- Once we do that we take the b we have been given and
				- **Multiply:** $b \cdot S^{-1} \pmod p$.
				- Because $S$ and $S^{-1}$ cancel each other out to become **1**, you are left with:

					$$M \cdot 1 = \mathbf{M}$$
- The next two videos go over samples of the whole process these will be on one note

#### 687-690
- Few properties of divisibility so 
	- Transitivity
		- If $a$ divides $b$, and $b$ divides $c$, then $a$ must divide $c$. (Think: if 2 divides 4, and 4 divides 8, then 2 divides 8).
	- linear combinations
		- If $a$ divides two different numbers ($b$ and $c$), it also divides any combination of them. This is why we can use the Extended Euclidean Algorithm to find inverses.
	- Mutual divisbility
		- **Mutual Divisibility:** If $a \mid b$ and $b \mid a$, the numbers must be the same (or just the negative version).
- #### Primes and composites
	- The text defines a **prime** ($p$) as an integer $\geq 2$ whose only divisors are $1$ and itself. Anything else greater than $2$ is **composite**.
	- #### Fundamental theorem of arithmetic
		- This states that every integer $n > 1$ has a unique prime decomposition
			- $$n = p_1^{e_1} \cdot p_2^{e_2} \dots p_k^{e_k}$$
			- This means there is only one way to write a number as a product of times
			- **Example:** $60 = 2^2 \cdot 3 \cdot 5$. There is no other set of primes in the universe that multiplies together to make exactly 60.
		- This unique prime decomposition is the basis for many schemes
- #### Defining GCD
	- The $\text{gcd}(a, b)$ is the largest integer that divides both $a$ and $b$ without a remainder.

	- **Relatively Prime:** If $\text{gcd}(a, b) = 1$, the numbers share no common "atoms" (prime factors) other than 1. This is a requirement for a multiplicative inverse to exist.
	    
	- **The Zero Rule:** $\text{gcd}(a, 0) = a$. This is the "stopping point" for the Euclidean algorithm.
- #### Analysing Euclids algorithm
	- The main goal of this proof is to show that the numbers involved shrink very quickly. Specifically, it claims that **after every two steps, the first argument ($a_i$) is cut at least in half.**
	- Complexity is
		- **Complexity:** $O(\log \max(a, b))$
- ## Modular Arithmetic bit
	- Most of it covered in the videos
	- Permutation property
		- In simple terms, it states that if you take a number $x$ that has a multiplicative inverse in $\mathbb{Z}_n$ and multiply it by every number in the set, you get the **exact same set of numbers back**, just rearranged (permuted).
		- #### How it works
			- Suppose we pick $x = 3$. From our earlier work, we know $\gcd(3, 7) = 1$, so 3 has an inverse. Now, let’s multiply every number in $\mathbb{Z}_7$ by 3:
			- - $3 \times 0 \equiv \mathbf{0} \pmod 7$
				    
				- $3 \times 1 \equiv \mathbf{3} \pmod 7$
				    
				- $3 \times 2 \equiv \mathbf{6} \pmod 7$
				    
				- $3 \times 3 = 9 \equiv \mathbf{2} \pmod 7$
				    
				- $3 \times 4 = 12 \equiv \mathbf{5} \pmod 7$
				    
				- $3 \times 5 = 15 \equiv \mathbf{1} \pmod 7$
				    
				- $3 \times 6 = 18 \equiv \mathbf{4} \pmod 7$
				- **The Resulting Set:** $\{0, 3, 6, 2, 5, 1, 4\}$.
			- ![](<../Photos/Pasted image 20260324102618.png>)
			- Subgroups are different to generators because they repeat more quickly for example 3 repeats every 5 steps and 10 just flips
		- When we mentioned ($Z_n^*$)
			- **Property of Closure:** If you multiply two members of the club, the result is always another member of the club. They never "escape" the set.
		- How many generators are there?
			- If $p$ is a prime, there are exactly **$\phi(p-1)$** generators in the set.

			- _Example ($p=11$):_ $\phi(11-1) = \phi(10)$.
			    
			- The numbers relatively prime to 10 are $\{1, 3, 7, 9\}$. So $\phi(10) = 4$.
	- #### Euleu theorem
		- For caluclating inverse for any number even when n is not prime
		- $$x \cdot \mathbf{x^{\phi(n)-1}} \equiv 1 \pmod n$$
		- $$\mathbf{x^{\phi(n)-1} \pmod n}$$
		- #### Example
			- $2^{-1} \pmod 9$
			- SInce nine is not a prime number we use eulers so we find $\phi(9)$
			- That means find the amoutn of numbers that are relatively prime to it so $\{1, 2, 4, 5, 7, 8\}$
			- Thats 6 numbers then take 1 
			- 2^5
			- 32 mod 9 is 5 -> Thats the answer
	- ####  $\phi(n)$ (pronounced **"phi of n"**), it refers to **Euler's Totient Function**.
		- To find $\phi(9)$, we look at all the numbers from **1 to 8** and check if they share any factors with **9** (other than the number 1).
- The algorithm for fast expoentiation is logarthmic and it never exceeds  $2 \lceil \log_2 n \rceil$
- 706 - covered in videos