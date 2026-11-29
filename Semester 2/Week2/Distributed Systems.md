

![](<../Photos/Pasted image 20260211131010.png>)
Distributed Systems face synchronization challenges because
- Components are autonomous (no single global clock)
- Components need to coordinate through message exchange
- Components must share resources properly

![](<../Photos/Pasted image 20260211133753.png>)
- Synchronization is a dual concept depending on what is being aligned
	- Data Synchronization
		- The goal is coherance: It invnolves ensuring multiple copies of the same dataset stored in different devices remain identical
		- Like syncing photos between a phone and a laptop
	- Process Synchronization
		- The goal is **collaboration**. It involves multiple processes working together to achieve a specific task or sharing common resources.
- #### The challenge with it
	- **The Dependency:** Process synchronization relies entirely on **inter-process communication**. - so multiple processes needing to act together to achieve a overall purpose
	- **The Problem:** In distributed systems, you cannot assume the network is fast or reliable.
	- Since synchronization requires "fast and reliable communication" to work perfectly, but distributed networks are often slow or unpredictable, achieving synchronization is inherently "challenging."
- #### Focus of course
	- course will focus on **Process Synchronization**. Specifically, it will cover how processes:
		1. Communicate to execute a collaborative job.
		2. Manage access to shared resources.

#### Synchronization is needed specially when
- ![](<../Photos/Pasted image 20260211134345.png>)
- #### Ordering of Events
	- The problem is that in a distributed system the order in which messages are sent is not guaranteed to be the order in which they arrive.
	- The risk: If the outcome of a task (like data analysis) depends on processing packets in a specific sequence, out of order arrival will lead to incorrect results or errors
	- The Goal: Processes must agree on a consistent timeline of events to ensure data integrity
- #### Accessing to shared resources
	- This case focuses on **cooperation** when multiple processes need to use the same physical or logical tool (e.g., a printer or scanner).

	- **The Requirement:** Processes must grant each other **temporary exclusive access**. They cannot all use the resource at the exact same time.
	    
	- **The Risk of Uncontrolled Access:** If access isn't managed, the system can enter a **Deadlock**
- #### Deadlock?
	- - **Process A** holds the Printer but needs the Scanner.
    
	- **Process B** holds the Scanner but needs the Printer.
	    
	- **The Result:** Neither will "let go" of what they have until they get what they need. Because both are waiting for the other to move first, they both wait forever


- ![](<../Photos/Pasted image 20260211135000.png>)
- Why do traditional methods of keeping time fail in a distributed environment. 
- #### Core conflict
	- The goal
		- Synchronization requires coordinated actions.
	- The tool
		- Coordination requires communication over a network.
	- The flaw
		- Networks are inherently **unreliable**
- #### Why sending a message is not enough as a method
	- The speaker argues that simply sending a "sync message" from Node A to Node B is a poor solution because of **Variable Latency**:

	- A message sent to two different nodes will arrive at different times.
    
	- Even multiple messages sent to the _same_ node can take different paths or speeds.
    
	- Messages might not arrive at all (packet loss).
    
	- **The Verdict:** Because you can't predict travel time, you can’t use the arrival of a message as a reliable "ticking clock."
- #### Problem with physicial time (Timestamps)
	- The speaker then addresses why adding a timestamp (e.g., "This message was sent at 10:01 AM") doesn't solve the problem.

	- **The Synchronization Paradox:** For a timestamp to mean anything to the receiver, the receiver’s clock and the sender’s clock must already be perfectly synchronized.
	    
	- **The Reality of Independent Clocks:** In a distributed system, nodes are independent. Their internal clocks "drift" at different rates.
	    
	- **The Verdict:** You cannot guarantee that two nodes see "10:01 AM" as the same moment in time
- #### There is only one thing that is certain
	- A message will only arrive at its destination after its sent


- ![](<../Photos/Pasted image 20260211135557.png>)
- Here is an example of obtaining the ordering of events
- The scenario is that we have two independent processes each with its own internal steps
	- Process P which you see
	- Process Q
- What is unknown here?
	- P1 and Q1: Since they are on different nodes and have not communicated yet we have no way of knowing which started first
	- P3 and Q3 even though P3 might look earlier on a diagram, we do not know the network speed. P3 could happen while the message from P2 is still in flight
- What do we know
	- **$P_2 \rightarrow Q_2$:** We know for a fact $Q_2$ happens after $P_2$ because $Q_2$ is the act of _receiving_ a message that $P_2$ _sent_.
	- **$Q_3 \rightarrow P_4$:** Similarly, $P_4$ must happen after $Q_3$ because $P_4$ depends on the message sent at $Q_3$.
	- **Transitive Logic ($Q_3 \rightarrow P_5$):** Since $Q_3$ happens before $P_4$, and $P_4$ happens before $P_5$, we can logically conclude that $Q_3$ happens before $P_5$.
- Partial ordering
	- In a distributed world, "time" isn't a clock on the wall; it is a web of causes and effects. If Event A didn't cause Event B, and they didn't exchange messages, we simply cannot say which one happened "first."

- ![](<../Photos/Pasted image 20260211140230.png>)
- Just some intuitive ordering rules
	- If two events happen within the same process, the order is straightforward. If Event A is an instruction executed before Event B on the same node, then **A happens before B**.
	- - **The Send Event (A)** always happens before the **Receive Event (B)**.
		- The speaker notes that because a message takes a "finite, non-zero amount of time" to travel, A and B can _never_ happen at the same time.
	- Transitivity
		- 1. **A $\rightarrow$ B**
		1. **B $\rightarrow$ C**
			Then it is mathematically certain that **A $\rightarrow$ C**. This allows us to track the "flow" of information across many different nodes in a network.
	- Concurrency
		- If two events, X and Y, occur on different processes and **never exchange messages** (directly or indirectly):
		- We cannot say X happened before Y.
		    
		- We cannot say Y happened before X.
		    
		- **Definition:** These events are **concurrent**.
		
		**The Speaker's Insight:** "Concurrent" doesn't necessarily mean they happened at the exact same millisecond; it means the system has **no causal link** between them, so the order doesn't actually matter to the outcome of the program
		- Note how the definition here of concurrency is slightly different to what we know


- #### Logical Clocks
	- ![](<../Photos/Pasted image 20260211140916.png>)
	- We discuss here the solution to problems previously discussed. The Lapmort logical clock. This sytem replaces "wall clock time" with a numerical counter that ensures everyone in a distributed system agrees on the order of events
	- #### What is a logical clock
		- - **Not "Real" Time:** It does not use seconds or minutes. It is a "pseudo-time" based on an incremental counter.
		- **Goal:** To turn the "partial ordering" (the "happens-before" relationship) into a set of numbers that every node can follow.
		- **The Tool:** Every processor ($i$) maintains its own local counter, called $LC_i$
	- #### Three rules of Lamport Clocks
		- Whenever _anything_ happens inside a processor (an instruction executes, a file is saved, etc.), the processor increments its clock:
$$LC_i = LC_i + 1$$
- When Process X sends a message to Process Y, it doesn't just send the data; it attaches its current logical clock value ($LC_x$) to the message like a "timestamp."

- #### Sending rule - important
	 - This is the most critical part. When Process Y receives that message, it must synchronize its clock to ensure it "happens after" the send event. It performs a comparison:
		
		-  **If Y’s clock is already ahead:** It does nothing (it keeps its current value).
		    
		 - **If Y’s clock is behind:** It "jumps" its clock forward to match the sender's time plus one.
		
			**The Logic:** As the speaker notes, if $LC_y < (LC_x + 1)$, then $LC_y$ is updated to $LC_x + 1$. This ensures the "Receive" event always has a higher number than the "Send" event.

- #### Notes on Lamports Logical Clock
	- ![](<../Photos/Pasted image 20260211141516.png>)
	- #### Note 1
		- The act of receiving a message acts as a synchronization anchor. If a receiver’s clock is "slow," the message forces it to snap forward. This ensures that the **"Happened-Before" relationship** is physically represented by the numbers; the receiver can never claim a message arrived before it was sent
	- #### Note 2
		- - **The Rule:** If $A \rightarrow B$ (A caused B), then the clock value of A will **always** be less than the clock value of B ($C(A) < C(B)$).
		- **The Trap:** The reverse is **not** true. Just because $C(A)$ is smaller than $C(B)$, you cannot assume A caused B. They might be concurrent events on different nodes that simply happened to have those numbers.
		- **The Verdict:** You cannot prove causality just by looking at the timestamps alone.
	- #### Note 3
		- - **What we get:** A clear "before and after" for events that interact with each other.
		- **What we miss:** A "perfectly synchronized global time." We still don't know the exact order of events that never communicate.


- ## Video 2
	- ![](<../Photos/Pasted image 20260211141905.png>)
	- Now we look more at shared resources
		- The speaker defines the goal as stopping events from happening simultaneously when they share a resource. In a distributed system, this is vital for **data integrity**.
	- #### Example given
		- The speaker uses a ticket-selling scenario to show how many moving parts must act as one "unit":
		- **The Shared Resource:** A database of available tickets.
		- **The Participants:** The ticket database, the buyer's bank, the vendor's bank, and delivery systems.
	- #### Two critical systems
		- - **Race Conditions (The "Last Ticket" Problem):** Two different clients select the same "last ticket" at the exact same time. Without coordination, the system might accidentally sell the same ticket to both people.
    
		- **Partial Failures (The "Lost Money" Problem):** A transaction starts, money leaves the buyer's account, but a system crash prevents it from reaching the seller. The system is left in an inconsistent state where the money has essentially vanished.
	- #### Proposed Solutions
		- **Centralized Lock Server (Mutex):** A system where a single "coordinator" manages "locks." A process must "hold the lock" before it is allowed to touch a shared resource, preventing others from interfering.
		- **Two-Phase Commit Protocol (2PC):** A specialized "handshake" process used to ensure that either _all_ parts of a distributed transaction happen (money leaves A **and** arrives at B) or _none_ of them do, preventing the "system crash" issue mentioned above. - Bit like the A in ACID

- ![](<../Photos/Pasted image 20260211142509.png>)
- How the centralised Mutex works
	- **The Request:** A client asks a central server for permission to use a specific resource (like the ticket database).
	- **The Decision:** * If the resource is free, the server marks it as "busy" and sends a "Grant" message back.
		- If the resource is already in use, the server puts the client in a **waiting queue**
	- **The Execution:** The client receives the grant and enters its **"critical section"** (performing the actual work, like reserving the ticket).
	- **The Release:** Once finished, the client tells the server, "I'm done." The server then gives the lock to the next person in the queue or marks it as free
	- The goal is **Atomicity** treating the sequence (checking the ticket, moving the money, confirming the sale) as one "indivisible" operation.
	- #### 2 flaws
		- #### Single point of failure
			- Because there is only one central lock server, it is a massive bottleneck. If that one server crashes, the entire system grinds to a halt. No one can get a lock, and therefore, no one can buy a ticket.
			- #### Consistency Gap
				- This is a subtle but crucial point. While a Mutex prevents two people from buying the _same_ ticket at the same time, it **cannot** fix the system if something breaks _during_ the process.
				- **The Problem:** If the money leaves the buyer's account but the "move money to seller" step fails, the Mutex doesn't automatically "undo" the first step.
				- **The Verdict:** The Mutex handles **Mutual Exclusion** (preventing overlap), but it doesn't handle **Atomic Recovery** (ensuring a "nothing or everything" outcome)
			- #### Takeaway
				- The Centralized Mutex is a "fair" way to manage access, but it is fragile and doesn't fully solve the problem of keeping the system consistent if a crash happens mid-transaction.
- ![](<../Photos/Pasted image 20260211142956.png>)
- Bit like transaction processing so
- In the two phase commit algorithm
	- - **Succeeds entirely.**
	- **Fails entirely** (if even one part breaks), returning the system to its "original state" as if nothing happened.
	- This is called a rollback and it fixes the lost money problem by undoing the first half of a transaction if the second fails
- #### How it works
	- #### Phase 1 - Voting
		- - The Coordinator sends a request to all participants (e.g., "Can you remove £X from Account A?" and "Can you add £X to Account B?").
		- Each participant checks if they _can_ do it.
		- **The Vote:** They respond with either **Vote Commit** (Yes, I'm ready) or **Vote Abort** (No, something is wrong).
		- **Crucial Step:** They log their state before responding so they don't "forget" what they were doing if they crash.
	- #### Phase 2 - Decision Phase
		- - **The Global Decision:** The Coordinator looks at the results.
    
	    - If **all** participants voted "Commit," the Coordinator sends a **Global Commit**.
	        
	    - If even **one** participant voted "Abort" (or didn't respond), the Coordinator sends a **Global Abort**.
        
		- **The Execution:** Participants receive the decision. If it's an abort, they **roll back** to the safe state they logged in Phase 1.
	- #### Limitations and questions
		- Si**ngle Point of Failure:** The Coordinator is the "brain." If it crashes mid-process, the participants might be left hanging, not knowing whether to commit or abort.
		- **The Bottleneck:** The speed of the entire transaction is limited by the slowest node or the Coordinator’s processing power.
		- **The Election Problem:** The speaker ends with a "cliffhanger" question: **Who gets to be the Coordinator?** In a system of equal, autonomous nodes, choosing a leader is a challenge in itself.
- ![](<../Photos/Pasted image 20260211143733.png>)
- The algorithm is based on a simple hierarchy: every node in the system is assigned a unique ID number. The rule is simple: **The active node with the highest ID number becomes the coordinator.**
- #### How does election work?
	- A node (let's call it **P**) notices the coordinator has stopped responding. It starts an election by sending an "Election" message to every node with a **higher ID** than itself.
	- #### Bully response
		- If a higher-numbered node (**Q**) is alive, it sends an "OK" or "Answer" back to P. This essentially says, "I'm bigger than you, move aside."
		- Once P receives that answer, it drops out. Node Q then starts its own election by messaging nodes higher than _itself_.
	- #### Victory
		- If P sends out messages and **no one responds**, it assumes it is the highest-ranking node left alive. It declares itself the winner and sends a "Coordinator" message to every other node in the system.
- #### Limitations
	- **The Timeout Dilemma:** How long should Node P wait before assuming it's the winner?
	- If the timeout is too short, P might declare itself leader while a higher node was just slightly delayed, leading to two "leaders" (Split-Brain).
	- If the timeout is too long, the system stays leaderless and frozen for an unnecessary amount of time.
	- **The Assumption of Order:** The algorithm requires every node to have a pre-assigned, unique, and agreed-upon ID number.
	- If the highest-numbered node is unstable (constantly crashing and restarting), it will keep "bullying" the current leader and starting new elections, which causes massive overhead.

- ![](<../Photos/Pasted image 20260211144253.png>)
- #### Can we achieve Clock Synchronization
	- No, not perfectly but we can get close enough for most practical purposes
	- The speaker confirms that "true" synchronization is impossible due to the laws of physics and networking:
		- **Non-instantaneous Travel:** Messages don't move at the speed of thought; they take time to travel through wires and routers.
		- **Variable Latency (Jitter):** The time it takes for a message to travel is never constant. Because of this unpredictability, you can never know exactly how much "time" passed while the message was in flight
		- She notes that if you can tolerate a small amount of chatter as a margin of error you can achieve near synchronization
	- Two methods for near synchronization
		- Cristians algo
		- The berkeley algo
- #### Cristians algorithm
	- ![](<../Photos/Pasted image 20260211144804.png>)
	- This is an approach where a process P asks a time server S for the truth (UTC)
	- Since the message takes time to travel, setting the clock to exactly T (the time the server sent) would be incorrect by the time it arrives.
	- **The Formula:** $P_{time} = T + \frac{RTT}{2}$
	- **The Logic:** If it took 10ms for the whole trip (**Round Trip Time**), we assume it took 5ms to get there and 5ms to get back. So, we add 5ms to the server's timestamp.
	- #### Limitations
		- - **Asymmetry:** It assumes the path _to_ the server is just as fast as the path _back_. In reality, one way might be congested while the other is clear.
    
		- **Clock Drift:** If the RTT estimate is inaccurate, the clocks will continue to drift apart over time.
- ![](<../Photos/Pasted image 20260211145953.png>)
- #### How the Berkeley Algorithm works
	- **Election:** The process starts by choosing a **Master** node, typically using an election mechanism like the **Bully Algorithm** mentioned earlier.
	- **Polling:** The Master doesn't wait for requests; it actively asks all "slave" nodes for their current time.
	- **Observation:** The Master calculates the RTT for each slave to estimate their actual time, but it doesn't stop there.
	- **Fault-Tolerant Averaging:** The Master takes all the times (including its own) and calculates an average.
		- **The "Outlier" Rule:** It ignores any node whose time is wildly different from the others, assuming that node’s clock is faulty or "drifting" too fast
	- **Relative Adjustment:** Instead of sending a new "current time" (which would be delayed by the trip back), the Master sends an **offset** (e.g., "add 12ms" or "subtract 5ms").
- #### Key advantages
	- **Canceling Out Drift:** By averaging the times, the algorithm cancels out the individual "quirks" or drift tendencies of different clocks. The system as a whole stays synchronized to its own collective "middle ground."
	- **Reduced Uncertainty:** Because the Master sends a **relative adjustment** (the offset) rather than an **absolute timestamp**, the slaves don't have to worry about the delay of the message traveling back to them.


- ## Video 3
	- ![](<../Photos/Pasted image 20260211150358.png>)
	- Operating system notes cover this too
	- #### Four conditions
		- Mutual exclusion
			- At least one resource in the system is **non-shareable**. If one process is using it, no one else can.

			- _Example:_ A printer can’t print two different documents at the same time.
		- Hold and Wait
			- A process is already "holding" one resource but is "waiting" for another one to become free. It won't give up what it has until it gets what it wants.
		- No Preemption
			- Resources cannot be forcibly taken away from a process. The process must finish its task and release the resource **voluntarily**.
		- Circular wait
			- It’s a chain of dependency where:
			- Process A is waiting for Process B.
			- Process B is waiting for Process C.
			- Process C is waiting for Process A.
		- To break or prevent a deadlock a system designer must find  way to break at least one of these four conditions 
- #### Example
	- ![](<../Photos/Pasted image 20260211150929.png>)
	- The speaker sets up a classic resource conflict between two processes:
		- **Process A:** Currently **holds** the Printer but is **requesting** the Scanner.
		    
		- **Process B:** Currently **holds** the Scanner but is **requesting** the Printer.
	- #### Why its deadlock
		- - **Refusal to Relinquish:** Neither process will let go of its current resource (Printer or Scanner) until it successfully acquires the second one. This is the **Hold and Wait** condition in action.
    
		- **Mutual Dependency:** Because the resources are non-shareable (**Mutual Exclusion**), Process A is stuck waiting for B, and B is stuck waiting for A.
		    
		- **Indefinite Waiting:** Since there is no mechanism to force a process to give up a resource (**Non-preemption**), they both enter a state where they "can no longer continue to do their work."
- #### Dealing with a Deadlock
	- ![](<../Photos/Pasted image 20260211151127.png>)
	- #### Prevent
		- The goal here is to design the system so that it is mathematically impossible for a deadlock to form. Since a deadlock requires all four conditions (Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait) to be true, you only need to **break one** of them.

		- _Example:_ Forcing a process to request all its resources at the very beginning (breaking "Hold and Wait").
	- #### Avoidance
		- Unlike prevention, the system allows the four conditions to potentially exist but monitors every resource request in real-time.
		- **The Logic:** If a process asks for a resource, the system runs a "what-if" simulation. If granting the request could lead to a "unsafe state" (a potential cycle), the system denies or delays the request.
	- #### Detect
		- This strategy assumes deadlocks are rare and lets them happen.

		- **The Logic:** The system periodically runs a "cycle-detection" algorithm. If it finds a deadlock, it takes action, such as killing one of the processes or forcibly taking its resources (preemption)
	- #### Tradeoff to understand
		- - If deadlocks are **unlikely**, don't waste CPU power on constant "Prevention" or "Avoidance" checks. Just **Detect** and fix it when it happens.
    
		- If deadlocks are **frequent**, the cost of crashing and recovering is higher than the cost of "Prevention."

- ## Lecture
	- ![](<../Photos/Pasted image 20260211154005.png>)
	- a,b,c
	- ![](<../Photos/Pasted image 20260211155712.png>)
	- c,d