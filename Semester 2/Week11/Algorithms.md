By the end of this week, you should be able to do the following:

1. Understand important NP-Complete problems; in particular
    
    - Logical based decision problems: Circuit SAT, SAT, 3SAT.
        
    - Graph based decision problems: Clique, Vertex Cover, Hamiltonian Path/Cycle.
        
    - Arithmetic based decision problems: Subset Sum.
        
2. Sketch NP-Completeness proofs by
    
    - Producing variations of known proofs for key NP-Complete problems.
        
    - Constructing reductions from known NP-Complete problems.
        
3. Understand the Turing Machine as a computational model.
4. Understand the Cook-Levin theorem and the constructions involved in its proof.


#### Video 1 - Reductions Recap
- ![](<../Photos/Pasted image 20260507104021.png>)
- A reduction is a method used to compare the relative hardness of two problems by mapping one into another and it is a foundation for establishing NP-completeness
	- The goal here is to reduce Problem A to problem A
	- We do this by having a function f that transforms instances of A into instances of B
	- The constraint is that f must be a polynomial-time function
- Formally written as
	- $$\forall w, w \in A \iff f(w) \in B$$
	- This is the property a reduction must satisfy
		- - If $w$ is a "Yes" instance (a true instance) for Problem $A$, then $f(w)$ must be a "Yes" instance for Problem $B$.
		- Conversely, if $f(w)$ is a "Yes" instance for Problem $B$, the original $w$ must be a "Yes" instance for Problem $A$.
	- We treat problems as sets of bit strings
	- Saying $w \in A$ means that the input $w$ satisfies the conditions of problem $A$.
- ##### The utility
	- To compare problems relative to one another and rank
	- If we can reduce a known hard problem like an NP complete problem to a new problem we can prove the new problem is hard
	- If we have an efficient way to solve problem B a reduction allows us to solve problem A by mapping it to B

- #### Video 2 on NP-Completeness
	- ![](<../Photos/Pasted image 20260507104909.png>)
	- We recap on the boolean satisfiability problem. It asks the question -> given a boolean formula, is there at least one way to assign values 0 or 1 to its variables so that the entire formula is true
		- We see examples of where it is and is not satisfiable
	- The truth table approach: For small formulas, we can simply build a truth table but if there are n variables there are $2^n$ possible assignments to check
	- This grows exponentially
	- SAT is an NP complete problem
	- No known way to solve in polynomial time
- ![](<../Photos/Pasted image 20260507105324.png>)
- The 3SAT problem is a specific variation of the general boolean satisfiability problem
	- General SAT can have any structure while 3SAT requires a specific format called conjuctive normal form
	- Despite the restricted structure 3SAT remains NP complete
- Structural requirements
	- Needs a series of clauses connected by logical AND operators
	- Each indivudual clause must contain exactly three literals connected by OR
- 3SAT is nicer to work with
	- Because clauses are connected by **AND** operators, the entire formula is true **if and only if every single clause evaluates to 1**.
	- To satisfy the formula you just need to ensure that for each clause at least one of the three literals is true
	- So we can just focus on satisfying individual clauses independently

- ![](<../Photos/Pasted image 20260507110029.png>)
- ![](<../Photos/Pasted image 20260507110059.png>)
- Determining if a level in super mario bros can be completed is a NP hard problem
	- Given a specific mario level layout is there a sequence of moves that allows the player to reach the end
	- If you could create an efficient polynomial time algorithm to decide if any mario level is beatable you could solve any problem in the NP class
- ##### The strategy
	- To prove a problem is NP-Hard we must reduce a known NP-complete problem to it. In this case we are reducing 3SAT to Super Mario bros
		- Input (problem A): A 3SAT formula
		- Mapping function f: A set of rules to transform that formula into a specific mario level
		- Output (problem B): A super mario level
	- The reduction must ensure that the level is beatable if and only if the original 3SAT formula is saitsfiable
- ##### But mario is easy how is it NP hard?
	- A common misconception is that because people can beat Mario, it cannot be NP-Hard.
	- Worst-Case Complexity: Np-completeness/hardness is determined by the most difficult possible instances
	- The hardness come from the fact that we can construct huge extremely complex levels that mirror logic of math formulas
- ##### Conceptualizing level design
	- To build the reduction the level must be constructed using gadgets that represents components of a 3SAT formula
	- What is a gadget?
		- A gadget is a specific component or section of the mario level that represents a logical part of a 3SAT formula and by combining them you build the level;
		- Variable gadgets: Parts of the level that make mario to make a choice (representing a variable being true or false)
			-  For example, a path that splits where Mario can only take one route, and taking that route "activates" a certain state in the game.
			- ![](<../Photos/Pasted image 20260507112249.png>)
			- So if he goes left we can set a variable to true and if goes right we set it to false
		- Clause gadgets: Areas of the level that can only be bypassed if at least one of the variable choices unlocked the path
		- ![](<../Photos/Pasted image 20260507112408.png>)
		- This gadget features three distinct spaces corresponding to the three literals in a 3SAT caluse
		- If mario has a variable value that satisfies a literal in that clause he can enter one of the tree spaces
			- Inside he hits a power up block
			- The start remains blocked
			- Key point is that mario only needs to visit one of the three spaces
- ![](<../Photos/Pasted image 20260507113207.png>)
- The reduction follows a specific path to ensure the mario level mimics the logic of a 3SAT formula. Process is divided into two distinct phases which is the variable assignment phase and clause check phase
- ##### Phase 1
	- Mario progresses through each variable gadget one by one
		- For each variable mario chooses to go left or right
		- Based on that choice mario falls into specific clause gadgets
		- In each clause he is able to visit, he breaks a block to release a Star
		- AFter visiting a clause and releasing the start, mario returns to the main path to move to the next variable gadget
- #### Phase 2
	- Once mario has finished visiting allvariable gadgets, he enters the check in phase at the end of the level so this is where the reduction proves the formula is satisfied
		- Check in to check out: Mario must traverse a sequence of all clauses to reach the finish
		- But each clause is filled with fire or similar hazards that are otherwise impossible to cross
		- If mario successfully released a star in phase 1 for a specific clause the star will be there waiting
			- Mario grabs the star and runs through the next clause
		- He must repeat this for every single clause and if he does not have the start then he cannot pass
- #### Crossover gadget
- ![](<../Photos/Pasted image 20260507114109.png>)
- In the previous image we see that paths or wires that connect variables to clauses often intersect. Without a specific mechanism Mario could cheat by jumping from one logical path to another such as moving from a clause back up to a variable gadget 
- The crossover gadget is used to ensure that Mario can only move in the direction intended by the path 
- #### How is this done
	- The gadget relies on marios size and his ability to break blocks to control movement
	- ##### The vertical path
		- This is the path mario takes when he is travelling from a variable gadget toward a clause gadget
		- Mario must be big to break the blocks
	- ##### The horizontal path
		- This is the path he take during the final phase of the level when he is checking all the clauses
		- As he moves horzontally he hits an enemy. This forces him into small mario
		- Because he is now small he can still jump across the horizontal gap to continue his jounrney but cant break the break the bricks below and above him
		- So he cant go back and change his decisions
- If it is satisfiable you can reach the end
	- ![](<../Photos/Pasted image 20260507115303.png>)


- #### Video 3 on Turing Machines
	- ![](<../Photos/Pasted image 20260507115756.png>)
	- To talk about algorithms and complexity we need to define formally what computation is
		- A computational model provides a mathematical description of computation
		- Without a model it is difficult to argue about
			- What can can be solved
			- How quickly?
	- Turing machine is described as a simple but powerful model that serves as standard for reasoning about algorithms
		- All "reasonable" computational models known are equivalent to a Turing machine.
		- Quantum computer model is mentioned as the primary exception that is not considered equivalent in the same sence as classical resonable models
- ![](<../Photos/Pasted image 20260507122050.png>)
- A turing machine is a mathematical abstraction of a computer consisting of three primary parts
	- Finite control -> This acts as the "brain" or CPU of the machine. It contains the logic, rules, and the current internal **state** of the machine.
	- Infinite Tape -> A read/write storage medium divided into discrete cells.
		- Input $w$: The input string is copied onto the tape at the start.
		- Blank Symbols ($\sqcup$): Cells not containing the input are filled with blank symbols, and the tape extends infinitely in one or both directions.
	- Read/Write head: Points to a single cell on the tape at any given time
		- The head can read the current symbol, write a new symbol, and move one cell to the **Left** or **Right**.
- The behaviour of the machine is determined by two factors: The current state of the finite control and the symbol currently being read by the head. Based on these the machine
	- Changes its internal state.
	- Writes a symbol to the tape.
	- Moves the head left or right.
- When a turing machine M processes an input string w there are three possible outcomes
	- **Accept:** The machine enters a specific state designated as $q_{accept}$.
	- **Reject (Halting):** The machine enters a specific state designated as $q_{reject}$.
	- **Reject (Infinite Loop):** The machine never enters an accept or reject state and continues running forever.
- ##### Deciders vs General machines
	- **Decider:** A Turing machine that is guaranteed to **always halt**. It will either accept or reject every input and will **never** enter an infinite loop.
	- **Deciding a Language:** A machine "decides" a language if it provides a definitive "Accept" or "Reject" answer for every possible string.
- ![](<../Photos/Pasted image 20260507123156.png>)
- A deterministic turing machine is formally defined as a 7-tuple
	- $$(Q, \Sigma, \Gamma, \delta, q_0, q_{accept}, q_{reject})$$
	- **$Q$ (Set of States):** A finite set representing all possible internal conditions the machine can be in.
	- **$\Sigma$ (Input Alphabet):** The set of symbols allowed in the initial input string (e.g., $\{a, b, c\}$). Crucially, this **does not** include the blank symbol ($\sqcup$).
	- **$\Gamma$ (Tape Alphabet):** The complete set of symbols that can appear on the tape.
		- It includes the entire input alphabet ($\Sigma \subseteq \Gamma$).    
		- It includes the blank symbol ($\sqcup \in \Gamma$).    
		- It may include extra symbols the machine uses for internal processing/writing.
	- $\delta$ (Transition Function):
		- $$\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$$
		- Transition function dictates how the machine reacts at each step based on two inputs
			- ![](<../Photos/Pasted image 20260507123756.png>)
	- **$q_0$ (Start State):** The specific state in $Q$ that the machine is in when it begins execution.
	- **$q_{accept}$ (Accept State):** If the machine enters this state, the computation stops and the input is accepted.
	- **$q_{reject}$ (Reject State):** If the machine enters this state, the computation stops and the input is rejected.
	- **Constraint:** $q_{accept} \neq q_{reject}$.
- ![](<../Photos/Pasted image 20260507123848.png>)
- ![](<../Photos/Pasted image 20260507124114.png>)
- We go through an example with the setup in the picture
- Initial state
	- STate is q0 and head reads 1
	- Action -> $\delta(q_0, 1)$. this tells us to transition to q2, write 1, move right
- Second step
	- State is **$q_2$**, Head reads **1**.
	- $\delta(q_2, 1)$ -> Stay in **$q_2$**, write **1**, move **Right**.
- Third step
	- Same thing
- Fourth step
	- State is **$q_2$**, Head reads **0**.
	- _Action:_ Consult table $\delta(q_2, 0)$ -> Transition to **$q_{reject}$**, write **0**, move **Right**.
- The machine halts as we entered the reject state and the computation ends and the input is rejected


- ![](<../Photos/Pasted image 20260507124616.png>)
- The chruch turing thesis is a hypothesis that links our abstract understanding of logic to ohysical machines
- The core idea -> The intuitive notion of an algorithm is exactly equivalent to what can be performed by a turing machine
	- Universal expression-> Any algorithm that a human can conceive or implement on a modern computer can be expressed as a Turing machine algorithm.
- Implications for computability
	- - **Computable:** If a problem can be implemented on a Turing machine, it is solvable.
    
	- **Uncomputable:** If a problem cannot be expressed as a Turing machine, it is not computable by _any_ means.
- Hardness and efficiency
	- Its not just about what can be solved but how fast
		- **Hardness Transfer:** If a problem is hard for a Turing machine to solve, it will be hard for any computational model, including modern high-performance computers.
		- Polynomial equivalence -> There are many versions of turing machines and other computational models however all *deterministic* versions are polynomially related
			- **Polynomial Loss:** Switching between models only results in a polynomial loss in efficiency.
			- So if a problem cannot be solved in polynomial time on a turing machine we do not know how to solve it in polynomial time on any reasonable computational model
- ![](<../Photos/Pasted image 20260507125254.png>)
- The difference with this turing machine is the transition function
	- **Deterministic:** For any (state, symbol) pair, there is exactly **one** rule to follow.
	- **Non-deterministic:** For a single (state, symbol) pair, there can be **multiple possible transitions**.
- As an example if the machine is in state q0 and reads a 0 it has three choices
	- - $(q_1, 1, R)$
	- $(q_1, 0, L)$
	- $(q_2, 1, R)$
- NTM operates by
	- The machine "picks" the path that leads to an "Accept" state if one exists.
	- Or you could also think about it like
		- The machine "spawns" multiple copies of itself at every fork in the transition function. Each copy explores a different path simultaneously, creating a **branching tree** of computation.
- Relative to NP
	- **Acceptance Condition:** An NTM accepts an input if **at least one branch** of its computation tree ends in the $q_{accept}$ state.
	- A problem is in **NP** if it can be solved in polynomial time by a Non-deterministic Turing Machine. The "time" taken is considered the depth of the shortest path to an accept state.


## Turing machine Configuration
- ![](<../Photos/Pasted image 20260507125736.png>)
- To track a turing machines computation over time we need a way to record its exact status at any single moment. This is called a configuration
- A configuration must capture three critical pieces of data:
	- **Tape Contents:** Every symbol currently written on the infinite tape.
	- **Current State:** The specific state (e.g., $q_3$) the finite control is in.
	- **Head Location:** Which specific cell the read/write head is currently pointing to.
- The standard way to write this down as a string is 
	- Insert the current state symbol ($q_i$) immediately before the symbol where the head is currently positioned.
- $$abbq_3aca$$
- Everything before $q_3$ ($abb$): 
- Symbols to the left of the head. The symbol immediately after $q_3$ ($a$): 
- The symbol the head is currently reading/writing.
- Everything after the head ($ca$): Symbols to the right of the head.

#### Example
- ![](<../Photos/Pasted image 20260507130446.png>)
- We stack configuration strings into a table
- Each row represents the configuration of the machine at a specific point intime and moving from one row to the next represents a single computation step
- Although the TM tape is theoretically infinite we
	- **Width (Tape Size):** Since a decider halts in finite time, it can only ever visit a finite number of cells. We only need enough columns to cover the maximum distance the head travels.
	- Height (running time) -> The number of rows corresponds to the total number of transitions the machine makes before reaching a halting state
- ![](<../Photos/Pasted image 20260507130831.png>)
- Entire table is the computation history


#### Cook Levin theorem

- ![](<../Photos/Pasted image 20260507151152.png>)
- We define formally what NP complete is
- A problem B is defined as NP-complete if it satisifies two things
	- **$B \in NP$:** The problem must belong to the class $NP$, meaning any "Yes" instance has a certificate that can be verified by a deterministic Turing machine in polynomial time.
	- **$B$ is NP-Hard:** For **all** problems $A$ in the class $NP$, there must be a polynomial-time reduction to $B$ ($A \leq_p B$).
- Establishing that a problem is NPC is important because it suggests it is at least as hard as every other problem in NP
- The P vs NP connections -> These problems are the best candidates for proving whether p != NP or p = np
	- If someone finds a polynomial-time algorithm for **any single** NP-complete problem, then $P = NP$ (because all other $NP$ problems reduce to it).
	- Conversly if they cant then $P \neq NP$.
- Any discovery regarding the efficency of an NP complete problem applies to every other NP class problem
- We now go into the SAT problem and we use the cook-levin theorem which is the proof used to show that the SAT problem is NP complete

- ![](<../Photos/Pasted image 20260507152908.png>)
- We say that SAT is at least as hard as all problems in NP
- The implication is that if you find a polynomial time algorithm for SAT you have solved P vs NP question for every problem in the NP class
- ##### To prove its NP complete
	- It involves two steps, but the second is harder
		- **Showing $B \in NP$ (Easy):** Demonstrate that a given certificate (solution) can be checked in polynomial time.
		- Showing B is NP hard: You must prove that every single problem currently in the NP class can be reduced to B
			- This is what the diagram shows the entire blob of NP directly into SAT
- ![](<../Photos/Pasted image 20260507153004.png>)
- Since SAT was the first problem to be NP-complete it is the starting point for other complexity proves
	- **Transitivity of Reductions:** Reductions are transitive. If $A \leq_p B$ and $B \leq_p C$, then $A \leq_p C$.
	- SO once SAT is established as the root you dont need to reduce every NP problem to a new problem 
		- You reduce SAT to the new problem
		- $$NP \text{ Problems} \leq_p SAT \leq_p 3SAT \leq_p \text{Clique} \leq_p \dots \leq_p \text{Super Mario Bros.}$$
- ![](<../Photos/Pasted image 20260507153644.png>)
- We know what this is 
- He explains what SAT is again dont need to go over


- ![](<../Photos/Pasted image 20260507153857.png>)
- **$SAT \in NP$ (Confirmed):** This is the "easy" part. If you are provided with an assignment of variables (a certificate), a deterministic machine can simply plug those values into the formula $\phi$ and verify in polynomial time if $\phi = 1$.
- Then the second requirement is that for every possible problem A in the class NP, there must be a polynomial time reduction such that $A \leq_p SAT$.
- ##### Why is this hard?
	- The difficulty is that we are trying to reduce a generic problem A to SAT without knowing the specifics of A
		- - We don't know if $A$ is about graphs, numbers, or scheduling.
		- We only know one thing: **$A$ is in $NP$.**
- #### The starting point
	- Since $A \in NP$, we can rely on the formal definition of the $NP$ class:
		- There exists some **Non-deterministic Turing Machine (NTM)**, let's call it $M$, that decides problem $A$.
		- This machine M is guaranteed to run in polynomial time $n^k$ 
- ![](<../Photos/Pasted image 20260507155142.png>)
- So we know this machine M exists
- We then build a reduction function f that takes any input w to problem A and converts it into a logical formula φ_M,w the two ingredients of this formula are
- ##### WHat does f take as input?
	- Problem A is just a decision problem
	- w is a specific instance of the problem you are trying to solve
	- ![](<../Photos/Pasted image 20260507160830.png>)
- The mapping functrion takes that specific instance and converts into a logical formula
	- ![](<../Photos/Pasted image 20260507160904.png>)
- M -> the NDTM that decides A
- w -> the specififc input we are asking about
- The formula is built to simulate what M does on input w, but expressed entirely as boolean logic rather than an actual running machine


- ![](<../Photos/Pasted image 20260507160933.png>)
- The NDTM can branch into many paths but we just pick the branch that leads to acceptance and record that
- The size is nᵏ × nᵏ
	- The machine runs in polynomial time so it can only take n^k steps limiting the rows
	- In n^k steps it can only ever wrtie n^k tape cells limiting the columns
- The first row is the initial configuration
	- - **q0** = the starting state of the machine
	- **w1 through wn** = your input w, spread across the tape one symbol per cell
	- __ = padding for the rest of the tape
- What does the last row look like?
	- The very last row must contain **q_accept** somewhere in it — meaning the machine ended up accepting.
	- A neat trick mentioned: if the machine reaches q_accept _before_ the last row, it just **keeps repeating that accepting state** in every subsequent row. This way you can always just check the last row to know if it accepted
- Why does this matter?
	- The tableau is the bridge between the machine and the formula φ_M,w. The next step is coming up a way to encode the entire table as a boolean formula so that the formula is satisifiable if and only if a valid accepting tableau exists
- One line summary
	- Finding a satisfying assignment for φ_M,w = Finding a valid accepting tableau for M on w
- ![](<../Photos/Pasted image 20260507161706.png>)
	- We want to build a formula φ_M,w that is satisfiable **if and only if** a valid accepting tableau exists. If the formula has a solution, that solution _is_ the accepting tableau.
	- The formula is split into four parts joined by AND
		- ΦM,w​=Φcell​∧Φstart​∧Φmove​∧Φaccept​ 
		- Every part of the formula must be satisifed
	- What each part does
		- ![](<../Photos/Pasted image 20260507162339.png>)
- ![](<../Photos/Pasted image 20260507162434.png>)
- Examples of what it could be
	- ![](<../Photos/Pasted image 20260507162515.png>)
	- So we see how a cell contains a symbol like a, _, q2_ but boolean variables can only be true or false so how do we encode a symbol
	- The answer is we create one boolean variable per possible symbol per cell
		- - **Notation:** $x_{i,j,s}$
			- **$i$:** The row (representing the time step / $t$).
			    
			- **$j$:** The column (representing the tape position).
			    
			- **$s$:** The symbol from the set $C = \Gamma \cup Q$ (Tape alphabet + States).
		- The logic is $x_{i,j,s} = 1$ means -> At time $i$, the tape at position $j$ contains symbol $s$.
	- But having the variables isnt enough we need to enforce the physical rules of cell which is a cell cannot contain both an a and b at the same time. $\phi_{cell}$ is the part of the formula that ensures the tableau is "well-formed."
	- In order to satisfy that two conditions must be met for every cell $(i, j)$
		- At Least One Symbol
			- The cell cant be empty so we need at least one of the possible variables for that cell to be true
				- $$(x_{i,j,s_1} \vee x_{i,j,s_2} \vee \dots \vee x_{i,j,s_m})$$
				- ![](<../Photos/Pasted image 20260507163706.png>)
		- At most one symbol
			- This is done by creating pairs for every combination of symbols and saying they cant be true at the same time
			- $$(\neg x_{i,j,s_a} \vee \neg x_{i,j,s_b})$$
			- Or he does it as this
				- ![](<../Photos/Pasted image 20260507163740.png>)
				- This evaluates to true when just one variable is true
		- Then we and it for every cell
			- ![](<../Photos/Pasted image 20260507163825.png>)
- ![](<../Photos/Pasted image 20260507170829.png>)
- φ_start simply checks that the **first row of the tableau is a valid starting configuration**. It does this by directly looking at specific cells in row 1.
- The formula is above
	- ![](<../Photos/Pasted image 20260507171032.png>)
- For the φ_accept — Checking the Last Row
	- This is even simpler it just checkts that q_accepts appears somewhere in the last row of the tableau
	- It's an OR across all columns in the last row — we don't care _where_ q_accept appears, just that it's **somewhere** in that final row
		- ![](<../Photos/Pasted image 20260507171153.png>)
- The last bit is the move of the formula
- ![](<../Photos/Pasted image 20260507171251.png>)
- Instead of checking entire rows at once we check small 2x3 windows of snapshots between them
- The window slides across every pair of adjacent rows left to right then moves down one
- If each of these is valif the whole thing is
- ![](<../Photos/Pasted image 20260507171323.png>)
- ![](<../Photos/Pasted image 20260507171341.png>)
- First: head was at q3 over b, machine moved left and wrote c 
- Second: head is elsewhere, nothing in this window changes 
- Third: head moved into this window from the right
- Some invalid examples
	- First: b changed to d but the head wasn't here  **nothing should change without the head**
	- Second: a state appeared out of nowhere with no head nearby in the row above
	- Third: two states appear in one row — **a machine can only be in one place at a time**
- Why this size as a minimum?
	- You need **2 rows** to see before and after a step
	- You need 3 columns to see the cell beng acted on plus its immediate nehighbour


- ![](<../Photos/Pasted image 20260507172113.png>)
- Each 2x3 window has exactly 6 celss and the formula names each
	- ![](<../Photos/Pasted image 20260507172239.png>)
	- The OR means this window must match at least one pattern from the list of all valid windows
- ![](<../Photos/Pasted image 20260507172407.png>)
- ![](<../Photos/Pasted image 20260507172642.png>)
- However we have the big OR because we need to list all the legal patterns from M transitions and check against them
	- ![](<../Photos/Pasted image 20260507172755.png>)
- ![](<../Photos/Pasted image 20260507172822.png>)
- We go through every sinle window positions and check it against all valid ones and all of them must be valid


- ![](<../Photos/Pasted image 20260507173010.png>)
- We have constructed a reduction f that takes any input w and maps it for a formula φ_M,w:
	- ![](<../Photos/Pasted image 20260507173204.png>)
- Reduction f works for any problem A in NP 
	- So SAT is **at least as hard** as every problem in NP. That's exactly what NP-hardness means.
- ![](<../Photos/Pasted image 20260507173250.png>)
####  Summary
- We took any arbitrary NP problem A, used the fact that some NDTM M solves it in polynomial time, and built a formula that perfectly captures M's computation as boolean logic. The formula is satisfiable precisely when M accepts -> so solving SAT solves A. Since this works for every NP problem, SAT sits at the very top of NP, making it NP-complete. This is the Cook-Levin theorem.


#### Quick note on revision lecture
- ![](<../Photos/Pasted image 20260530121451.png>)

part 5 draws on any part of the unit
- Theres 2 of them they can draw on any part of the course but they geerally focus on
	- Data structures
	- algorithmic techniques
	- graph theory
	- optimization algorithms
	- Number theory
- Not really complexity and intractibility and NP completeness but if
	- It will ask you about complexity but in theory this can be answered easily by counting loops
- At least one of them will be to design algorithms to do x
	- So its possible to do difficult complexity analysis depending on the questions
- 2 hour exam and a practice exam in canvas