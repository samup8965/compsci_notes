![](<../Photos/Pasted image 20260318211546.png>)![](<../Photos/Pasted image 20260316202608.png>)
- #### Core motivations for Replication
	- Replication is used in distributed systems to maintain multiple copies of data across different nodes for three primary reasons:
		- **Availability:** Ensuring users can access data even if parts of the system fail.
		    
		- **Fault Tolerance & Durability:** Protecting data against node failures.
		    
		- **Performance:** Distributing workloads more efficiently across the system.
	- #### Scaling through Replication
		- Replication serves as a key technique for scaling, particularly for **read-heavy workloads**.

		- **Parallel Processing:** By spreading data across multiple nodes, the system can process many requests simultaneously rather than overwhelming a single server.
		    
		- **User Experience:** This distribution improves responsiveness and the overall experience for the user.
	- #### Tight Consistency
		- While beneficial for scaling, replication introduces the challenge of keeping data synchronized.

		- **The Requirement:** Every update must be applied to **all replicas** before the update is considered complete.
		    
		- **The Trade-off:** While this ensures strong (tight) consistency, it introduces **latency** and can slow down the system because of the need for global synchronization.
- ![](<../Photos/Pasted image 20260316202932.png>)
- The main reasons for replication is reliability and performance and we also discuss some of the challenges that come with it so
	- #### Increasing Reliability
		- Replication acts as a safety net for both system uptime and data integrity:

		- **Availability:** Large companies (like Amazon) use replicas so that if a primary server fails, customers can be switched to a replica immediately to avoid loss of revenue and reputation.
		    
		- **Data Durability:** Storing copies in different locations protects against data loss.
		    
		- **Error Detection & Correction:** If one replica suffers from data corruption or erroneous data, the system can compare all replicas. For example, with **three replicas**, if two match and one is different, the system can be "fairly sure" the matching pair is the correct value.
	- #### Increasing Performance
		- Replication is a core strategy for handling massive traffic and reducing delays:

		- **Load Balancing:** High traffic (e.g., 62,500 hits per minute) is managed by splitting the load across different available replicas.
		    
		- **Geographical/Regional Replication:** Replicas are strategically placed closer to the user (e.g., a UK replica for a UK customer). This reduces **latency** and improves responsiveness by shortening the distance data has to travel.
	- #### Challenges (The "Drawbacks")
		- While replication seems like an ideal solution, the lecture highlights three main complications:

		- **Network Traffic:** Significant overhead is required just to create and maintain the replicas.
		    
		- **Consistency (The Biggest Drawback):** If data changes on one replica, that change must be synchronized across all other replicas and the primary server.
		    
		- **Legal/Privacy:** Managing data across different regions introduces issues like GDPR legislation and data privacy.

- ![](<../Photos/Pasted image 20260316203935.png>)
	- ![](<../Photos/Pasted image 20260316204115.png>)
	- #### Caching: Replication on the Client Side
		- - **The Benefit:** By storing copies of files (caching) on the user's machine, subsequent visits are much faster because less data needs to be transferred over the internet. This reduces network traffic and improves local performance.
    
		- **The Drawback (Stale Data):** The primary issue is **consistency**. If the server modifies a page, the client's cached copy becomes "out of date."
		    
		- **Criticality:** While seeing an old video might be trivial, receiving **stale data** in a critical system (where information must be up-to-the-second) is unacceptable.
	- #### Technical Implementation (Response Headers)
		- **`cache-control: public, max-age=31536000`**: This header tells the browser how long it is allowed to consider the cached copy "fresh" (in this case, for one year, represented in seconds). This is a manual way of balancing performance against the risk of staleness.

- ![](<../Photos/Pasted image 20260316204338.png>)
- We look at ways to see whether replication is actually efficient for scaling
- #### Replication for Scaling Performance
	- Adding replicas balances the load and improves user experience, especially when placed strategically (geographically) close to the users. However it introduces a critical constraint: **the ratio of updates to accesses**
	- #### The N vs. M relationship
		- N: The number of times a process reads a local replica per second
		- M: The number of times the replica is updated per second
		- The efficiency of the scaling technique depends on these values
			- $N \ll M$ If the number of accesses N is much smaller than the number of updates M, the replica is updated frequently, but those updates are rarely seen by the user
			- #### Consequence
				- In this scenario, the system is wasting significant network resources and processing power synchronizing data that nobody is reading
			- #### Solution
				- If N is much smaller than M
					- Position the replica closer to the primary server rather than the user
					- Apply a different update strategy (Maybe not updating it every single time a change occurs)
- ![](<../Photos/Pasted image 20260316210741.png>)
- In an ideal tight consistency scenario, any update performed on one replica must be immediately propagated to all other replicas and the primary server before the operation is considered finished
	- The goal: To ensure that any subsequent read operation, regardless of which replica is accessed, returns the most recently updated value
	- In the diagram, the middle user performs a "Read" and recevies the successfully updated data because the propagation reached that node in time
- #### Failure: Stale Data and Latency
	- **The Issue:** Because the replica on the far right is geographically or logically "far away" relative to the others, the update propagation takes longer.
	- **The Result:** A user performing a read at that distant replica receives **stale data** (the old value) because the update has not arrived yet.
	- **Consequences:** While stale data might be acceptable for a web video, it is unacceptable for "critical" data like **monetary transactions**.
- #### Synchronous Replication is Difficult
	- ![](<../Photos/Pasted image 20260316211343.png>)

	- #### Key obstacles to Synchronous Replication
		- Updates must be performed as a **single atomic operation** across all replicas. This means either every single replica updates successfully, or none of them do. There is no middle ground allowed.
		- When a system has a large number of replicas spread across a wide-scale network, the coordination required to achieve that atomicity becomes incredibly complex.
			- **Global Synchronization:** Every node must agree and be in sync before a process can move forward.
		- Balancing these two goals is the primary challenge. Achieving strict atomicity (tight consistency) often comes at the direct expense of performance (speed and responsiveness).
- ![](<../Photos/Pasted image 20260316211721.png>)
- #### Solution: Relaxing Consistency Constraints
	- Since strict atomicity and global synchronization are too costly for high performance systems, the lecture states that the only real solution is to relax consistency constraints
	- #### What does relaxing mean?
		- By relaxing these rules the system changes how it handles data updates
			- **Non-Atomic Updates:** Updates no longer need to be executed as single, all-or-nothing atomic operations across the entire system
			- **Avoiding Instantaneous Sync:** The system stops trying to perform "instantaneous" global synchronization.
			- **Acceptance of Divergence:** It is explicitly accepted that **replicas may not always be the same** at any given moment.
	- #### Role of consistency models
		- Consistency models serve as the rules of engagement for a system that has relaxed its constrains
			- **Definition:** A consistency model defines the specific level of consistency (the "guarantee") that the system provides to the user.
			- **The Benefit:** By using a well-defined model, a system can optimize for speed while still maintaining an "acceptable level of correctness."
- ![](<../Photos/Pasted image 20260316212336.png>)
- #### Foundations
	- - **Definition:** Replication is the act of maintaining copies of data across multiple nodes.
    
	- **Importance:** It is used to enhance **reliability**, ensure **availability** (system stays up during node failures), and protect **data integrity**.
- #### Strategic Value
	- - **Scaling Technique:** By distributing workloads, the system can handle more users and improve **read performance**.
    
	- **Geographical Strategy:** Placing data closer to the user reduces latency and improves experience.
- #### Conflict
	- ![](<../Photos/Pasted image 20260316212819.png>)
- #### Proposed solutions
	- To resolve the dilemma where the cure may be worse than the disease the lecture suggests
		- Relaxing constraints -> So moving away from strict atomicity for every update
		- Consistency models: Implementing specific rules that define an "acceptable level of correctness" to regain performance
- Reading for this section contains nothing new





## Data-Centric Consistency Models
- ![](<../Photos/Pasted image 20260318191437.png>)
- Consistency models did not start with the internet or distributed databases they began at the hardware level
	- **The Goal:** To achieve **parallelism**. In these early systems, multiple CPUs shared a single common memory space.
	- **The Challenge:** When multiple cores read and write to the same shared variable concurrently, the hardware must define exactly **how and when** a change made by one processor becomes visible to the others
	- **Granularity:** Because this was happening at the hardware level, the focus was on the most basic building blocks of computing: **elementary read and write operations**
- #### Evolution and Adaptation
	- While the roots are in hardware, these foundational principles have since "evolved and adapted" to modern distributed domains:
		- Distributed databases
		    
		- Cloud computing
		    
		- Large-scale distributed systems
- #### Granularity Gap
	- - **The Issue:** The granularity of these models (focused on basic reads/writes) is often **too fine-grained** compared to the actual needs of modern applications.
    
	- **The Result:** There is often a mismatch between the strict, low-level consistency provided by hardware-inspired models and the higher-level logic required by the software applications using them.

- ![](<../Photos/Pasted image 20260318192022.png>)
- #### The logical Data Store model
	- He uses a generalised model that applies to distributed shared memory, databases, or file systems
		- - **Components:**
		    - **Processes:** Each process interacts with its own **Local Copy** (replica).
		        
		    - **Distributed Data Store:** The collection of all replicas connected via a network.
		- Notation
			- **$W_i(x)a$**: Process $i$ performs a **Write** operation on data item $x$ with the value $a$.
			- **$R_i(x)a$**: Process $i$ performs a **Read** operation on data item $x$ and receives the value $a$.
		- The process
			- When a write occurs, the local copy is updated first and then the update is propagated to all other local copies in the data store
- #### Defining the Consistency Model
	- A consistency model is described as a **"contract"** between the processes and the data store.

	- **The Rules:** It is a set of rules that processes must follow to define how updates are propagated and observed.
	    
	- **The Guarantee:** If the processes follow the rules, the data store "ensures the data store works correctly."
	    
	- **The Goal:** It specifies the behaviour required to keep data "consistent and coherent" across multiple replicas
- #### The Absence of a Global Clock
	- These models do not rely on a synchronised global clock
		- The challenge: In a distributed system, maintaining a perfectly synchronised clock across all nodes is difficult
		- Without a global clock, it is very challenging to determine the **precise order** of write operations specifically, identifying which write operation was the "last" one to occur.
		- 
	- Most models (like Sequential Consistency) are designed to work without needing to know the "true" global time.

- ![](<../Photos/Pasted image 20260318192730.png>)
- Continuous Consistency is like a framework for quantifying exactly how much consistency a system is willing to sacrifice for performance
	- #### The need for Loosening Consistency
		- We know replication is needed but there is no single best solution for the resulting consistency problems 
			- **Application Dependency:** The "right" amount of consistency depends entirely on the specific requirements of the application.
			- **Lack of General Rules:** There are no universal rules for how to loosen consistency; instead, it must be structured according to specific dimensions.
	- #### Continuous Consistency Ranges (Yu and Vahdat, 2002)
		- To provide a structured way to reason about these tradeoffs, the lecture cites the work of Yu and Vahdat, who defined three main axes (ranges) along which replicas can deviate:
			- ##### **1. Numerical Values**
				- This refers to the **difference in value** between replicas.
				
				- **Example:** In a stock market application, a replica might be allowed to deviate by no more than $0.02 from the primary value. Once the numerical difference exceeds this range, a synchronization is triggered.
				- Does not have to be an absolute value could be relative like a percentage
			- ##### Staleness
				- This refers to the **time-based deviation** between replicas.
					- **Example:** A replica might be allowed to be "out of sync" for a maximum of 500 milliseconds. If the data is older than this threshold, it is considered too stale to be read.
			- ##### Ordering of Update Operations
				- This refers to the **sequence of updates** applied to replicas.

				- **The Deviation:** It tracks the number of local updates that have not yet been seen by other replicas or the number of updates a replica has "applied" out of order compared to the primary sequence.
- ![](<../Photos/Pasted image 20260318193436.png>)
- We give some examples here of what these are to get a better understanding
- #### Numerical Deviation
	- - **Absolute vs. Relative:** * **Absolute:** A fixed number, like a stock price deviating by no more than **$0.02**.
    
    - **Relative:** A percentage, like a deviation of **0.05%**.
        
	- **Number of Updates Not Seen:** This can also be a count. If the limit is **5**, the replica can handle 4 updates privately; on the 5th update, it must propagate them.
	    
	- **Benefit:** This allows for **batching**. Instead of sending 5 separate messages, the system sends one "patch" containing all 5 updates, which reduces control overhead and improves performance
- #### Staleness Deviation
	- This is a time-based constraint where applications tolerate "old" data.

	- **Example (Weather Reports):** Since weather doesn't usually change minute-to-minute, a main replica might receive updates but wait a few hours before pushing them to others.
	    
	- **Logic:** If the data is unlikely to change rapidly, the cost of constant synchronization isn't worth the performance hit.
- #### Ordering of Update Operations Deviation
	- This relates to the sequence in which updates appear across the system
		- - **Local vs. Global:** Operations are applied **locally** first  and are only made **permanent** once a global agreement/consensus is reached between replicas.
    
		- **Example (Social Media):** If Bill and Bob reply to a post, one replica might show Bill’s comment first, while another shows Bob’s.
		    
		- **User Experience:** In non-critical systems like social media, this temporary "disorder" doesn't hurt the user experience. The system guarantees that all replicas will **eventually** agree on the same order (Eventual Consistency).

- ![](<../Photos/Pasted image 20260318194120.png>)
- We introduce a Conit (Consistency Unit), which is a practical way to bundle related data and track the three dimensions of continuous consistency using a specific data structure
- #### Conit Concept
	- Instead of tracking a single variable, a Conit can represent a set of related variables
		- - **Example:** In this fleet management scenario, the Conit consists of three variables: **d** (distance), **g** (gas), and **p** (price).
		- **Distributed Input:** Drivers can connect to different, geographically dispersed replicas to log their data (e.g., fuel stops)
- #### Tracking with Vector Clocks
	- Because there is **no global synchronized clock**, each replica uses a **Vector Clock** $(A, B)$ to track the "logical time" of operations.

	- **Replica A's Clock (11, 5):** This indicates that A is currently at its own logical time 11 and knows about operations from B up to time 5.
	    
	- **Replica B's Clock (0, 8):** This indicates B knows nothing about A's operations (0) and is currently at its own logical time 8.
- #### Measuring Deviations
	- We use the state of these replicas to calculate exact deviation values
	- #### Order Deviation
		- This is the count of operations that have been performed locally but are not yet "commited" (permanent)
			- Replica A: Has 3 unshaded operations in the list. Order Deviation = 3
			- Replica B: Has 1 unshaded operation in the list. Order Deviation = 1
	- #### Numerical Deviation
		- This is expressed as a pair: (Number of unseen operations, Sum of missing values)
		- Replica A: It has not seen operations 6 and 7 from Replica B.
			- Unseen count = 2
			- Sum of missing values = 482
		- Replica B
			- It has not seen A's operation 8,9,10
			- Sum of missing values ($50 + 78 + 558$) = **686**.

- ![](<../Photos/Pasted image 20260318195457.png>)
- #### The need for Consistent Ordering
	- In parallel and distributed systems, multiple proccesses access is shared, replicated resources simultaneously like a google doc
		- The system must behave predictably and reliably which requires establishing consistent ordering regardless of the systems asynchronous nature
			- - **Data Integrity and Coherence:** Ensuring all processes see a logical sequence of events.
    
			- **Convergence:** Ensuring that all replicas eventually "converge" to the same state.
			    
			- **The Role of Consensus:** Before **tentative updates** (discussed in the previous Conit example) can be **committed**, the replicas must reach an agreement on their global order.
- #### Key Consistency Models
	- ##### Sequential Consistency
		- - **The Rule:** All processes must see all write operations in the **same sequence**.
    
		- **Global Order:** While the order doesn't have to match a real-time clock, everyone must agree on what that single, global sequence is.
	- #### Casual Consistency
		- - **The Rule:** Only operations that are **causally related** (one happened because of another) must be seen in the same order by all processes.
    
		- **Concurrent Operations:** Operations that are not causally related can be seen in different orders by different processes.
- ![](<../Photos/Pasted image 20260318200438.png>)


## Part B
- ![](<../Photos/Pasted image 20260318201000.png>)
- We introduce the standard visual notation for distributed operations and illustrate the concept of propagation delay
	- #### Notation
		- **Horizontal Lines ($P1, P2$):** Each line represents a separate process with its own local memory/store.
		- **The x-axis ($t$):** Represents the progression of time from left to right.
		- **$W(x)a$:** Process 1 writes value **'a'** to data item **'x'**.
		- **$R(x)NIL$:** Process 2 reads data item **'x'** and sees nothing (NIL).
		- **$R(x)a$:** Process 2 reads data item **'x'** again and now sees value **'a'**.
	- #### Why do we have NIL Result (Propagation Delay)
		- Why does P2 see NIL even though P1 already finished its write
			- 1.- **Local First:** When $P1$ writes 'a', it updates its **own** local store immediately.
    
			- 2. **The Journey:** That update must then travel across the network to $P2$
			    
			- 3. **The Gap:** Between the write at $P1$ and the second read at $P2$, there is a "window of inconsistency." During this time, $P2$ is looking at its own local store, which hasn't received the news yet.
- ![](<../Photos/Pasted image 20260318201657.png>)
- We arrive at the formal definition for Sequential Consistency. This a Data Centric model meaning it focuses on how the data store itself behaves
- #### Two Core Constrains
	- All processes must agree on some single sequential order of operations. Even if messages arrive at different real world times, every replica must see the exact same story or sequence of events.
	- The sequence must respect the order in which each individual process issued its commands. If Process A writes $X=1$ and then $X=2$, no one in the system is allowed to see $X=2$ happen before $X=1$.
- #### Missing clock
	- As noted in the transcript, Lamport’s definition **does not mention time**.

	- In a distributed system, "absolute time" is hard to track.
	    
	- Sequential consistency cares about **logic and sequence**, not timestamps.
	    
	- As long as everyone agrees that "A happened before B," it doesn't matter if B actually started a millisecond before A in the physical world.

- ![](<../Photos/Pasted image 20260318203046.png>)
- We look at some examples so
	- #### Scenario A
		- In this example, $P1$ writes 'a' and $P2$ writes 'b'.

		- **The Observation:** Both $P3$ and $P4$ see 'b' first, and then they both see 'a'.
		    
		- **Why it works:** Even though $P1$ actually started its write earlier in real-time, it "took a bit longer to propagate." Because **every process in the system agrees** that the sequence was $W(b) \rightarrow W(a)$, the model is satisfied.
		    
		- **Result:** $P3$ and $P4$ end with the same value ('a'). The "story" is the same for everyone
	- #### Scenario B
		- This scenario fails because the processes cannot agree on what happened.

		- **Process 3 sees:** $W(b)$ then $W(a)$.
		    
		- **Process 4 sees:** $W(a)$ then $W(b)$.
		    
		- **The Violation:** Lamport’s rule states that the result of any execution must be as if operations were executed in **some** sequential order. In a single sequential order, 'a' cannot come after 'b' AND 'b' come after 'a' at the same time.
		    
		- **Result:** $P3$ ends with 'a' and $P4$ ends with 'b'. Because they ended in different states, the system has diverged. It is no longer "coherent."

- ![](<../Photos/Pasted image 20260318203605.png>)
- #### The setup: 3 Processes, 2 Instructions Each
	- Imagine three processes ($P1, P2, P3$) running at the same time. Each has two steps
		- Assign a value to a variable (e.g., $x=1$).
		- Print the values of the other two variables
	- If you ignored the rules, there are 720 ways to shuffle these 6 instructions. However, because of the program ordering constraints we cannot print a value before we reached that line in the code so its narrowed down to 90.
- #### Decoding Execution Three
	- We then walk through a specific sequence to show how the final output is created. Even if the steps are shuffled, as long as each process follows its internal order which is the 2 instructions we defined the result is valid
		- - **$P2$ starts:** Sets $y = 1$.
    
		- **$P3$ starts:** Sets $z = 1$.
		    
		- **$P1$ prints:** It hasn't set $x=1$ yet, so it reads $y=1, z=1$. Output: **11**.
		    
		- **$P2$ prints:** It looks at $x$ (still 0) and $z$ (already 1). Output: **01**.
		    
		- **$P3$ prints:** It looks at $x$ (still 0) and $y$ (already 1). Output: **01**.
		- #### Calculating the Signature
			- Something I struggled with is seeing the difference between the print sequence and the signature
			- They are the same just that the signature will always sort for p1,p2,p3
			- In some cases this sorting just turns out to be the same as the print sequence anyway but in execution 3 we see that it dosent and thats why its highlighted
	- #### Is execution 3 valid
		- Yes its valid eventhough the signatures do not match we only care that the result could have happened in a logical sequence and there is no global clock
		- What matters is that each program does
			- Line 1 then line 2
	- The point is that sequential ordering must accept all these different answers (90) as valid
	- #### Impossible signatures
		- Some signatures like given in the picture are impossible to have without breaking the program order

- ![](<../Photos/Pasted image 20260318211437.png>)
- Causal consistency is a lighter version of sequential consistency. It recognizes that in the real world, not all events are related so we should not waste resources forcing a single global order on everything
- #### Core principle is Cause and Effect
	- **Causal Relationship:** If Event B happened _because_ of Event A (e.g., you replied to a message, or you calculated a value based on a previous one), then **everyone** must see A happen before B.
	- **Concurrent Events:** If two events have no relationship (e.g., two different people updating their profile pictures at the same time), they are **concurrent**.
- #### Key rules
	- - **Strict Order for Causes:** Any writes that are "potentially causally related" must be seen by all processes in the **same order**.
    
	- **Flexible Order for Concurrents:** Concurrent writes (unrelated ones) **may be seen in a different order** on different machines.

- #### Examples
	- ![](<../Photos/Pasted image 20260318211847.png>)
	- #### Why does this fail Sequential Consistency immediately
		- - **The Conflict:** Process 3 ($P3$) sees value **c** then **b**. Process 4 ($P4$) sees value **b** then **c**.
    
		- **The Rule broken:** In Sequential Consistency, _everyone_ must agree on a single global order. Since they see different orders, it's a "thumbs down" for Sequential.
	- #### Why its Casually Consistent
		- #### **The first link (A $\rightarrow$ B)**

			- $P1$ writes **a**.
			    
			- $P2$ reads **a**, then writes **b**.
			    
			- **The Result:** There is a causal link between **a** and **b**. This means _everyone_ must see **a** happen before **b**. 
				- If you look at the other processes we always read a before we interact with b
		- #### Causality break with b vs C
			- In P1 it writes **a**, then immediately writes **c**. It never "stops" to read the state of the world ($b$) in between.
				- Because $P1$ is "blind" to $b$ at the moment it creates $c$, $c$ cannot have been caused by $b$.
			- Concurrent means here unaware of each other
				- Since P1 (the creator of c) and P2 (the creator of b) acted without knowing what the other was doing their writes are concurrent
	- ![](<../Photos/Pasted image 20260318213346.png>)
	- In a we do a read a then write b which establishes a causal link
	- Because a caused b, everyone must see a before b 
	- Process P3 reads b b first and a second breaking the relationship
	- #### Scenario b
		- Since we have no reads just two writes we have concurrency  so its fine
- ![](<../Photos/Pasted image 20260318213748.png>)
- Here we learning how we can look at a diagram and determine which values are guaranteed by the rules and still uncertain due to propagation delay
- #### Scenario Breakdown
	- We have the following scenario
		- - **P1** writes $x=a$.
		- **P2** reads $x=a$. **(Causal Link 1: $x$ must be $a$ before P2 continues)**.
			- Saying here that we need this value to be carried over to P2 otherwise this read leads to be null 
		- **P2** writes $y=b$. **(Causal Link 2: $x=a$ is now a causal ancestor of $y=b$)**.
	- #### Solving for P3: What is the value of x?
		- We can determine x at P3 with 100 certainty
		- **The Evidence:** Look at the first box for $P3$. It reads $y$ and gets **$b$**.
			- Simply because P3 has seen b, it has seen the effect of the casual relationship. Apparently its some rule that is you see the effect , the system must have already shown you the cause which is a here
	- #### Solving for P4
		- P4 starts by reading x and gets a so this proves that P1s update has arrived
		- However we have no confirmation that P2s update (y=b) has reached p4 yet just because P3 saw it does not mean P4 has. Replicas can be independent
			- So it could be B or NIL
- ![](<../Photos/Pasted image 20260318215243.png>)
- We move some tools developers use to enforce these rules
- #### Core problem: Race Conditions
	- When multiple threads try to write x and y at the same time, you get chaos and to prevent this we use grouping operations
- #### Synchronization Contract
	- The slide focuses on **Critical Sections**, which are pieces of code that only one process can run at a time. It uses a "Bracket" system:

	- **ENTER_CS (Acquire Lock):** Think of this as grabbing the only key to a room. If someone else has the key, you **block** (wait).
	    
	- **The Critical Section:** The "Private Room" where you update shared variables ($x, y, z$).
	    
	- **LEAVE_CS (Release Lock):** You put the key back on the hook so the next person can enter.
- #### Some concepts
	- ![](<../Photos/Pasted image 20260318220350.png>)
- ![](<../Photos/Pasted image 20260318220447.png>)
- We address some trade offs between simplicity and performance when applying locks to a system
	- ## **1. Lock Granularity: Coarse vs. Fine**

		Think of a library with thousands of books.
		
		- **Coarse-Grained Locking:** One lock for the **entire library**. If you are reading one book, nobody else can enter the building.
		    
		    - _Pros:_ Simple to manage (1 key).
		        
		    - _Cons:_ Everyone else is stuck waiting in line ($O(n)$ latency).
		        
		- **Fine-Grained Locking:** Every single **book** has its own lock. You can read a book on history while someone else reads a book on art.
		    
		    - _Pros:_ High concurrency (many people working at once).
		        
		    - _Cons:_ Very complex. If you need 10 books, you have to manage 10 keys without losing them or getting into a "deadlock" with someone else.
	- ## **2. Shared vs. Exclusive Locks**

		This is a critical distinction for distributed systems. It allows us to be more efficient than "one person at a time."
		
		- **Shared Lock (Read Lock):** Multiple processes can hold this at once. If $P1, P2,$ and $P3$ only want to **read** the value of $x$, they can all do it simultaneously.
		    
		- **Exclusive Lock (Write Lock):** Only **one** process can hold this. If $P1$ wants to **write** to $x$, it must wait until all readers have finished and "turned in" their shared locks.
- ![](<../Photos/Pasted image 20260318220845.png>)
- #### Rule of Entry Consistency
	- Updates to a data item are only guaranteed to be visible to another process after that process acquires the specific lock associated with that data item
	- #### Breakdown the Timeline
		- #### **1. P1**
			- P1 locks $x$ and $y$, writes values $a$ and $b$, and then unlocks them.
			    
			- At this point, the updates are sitting in P1's "outgoing" buffer, but they haven't necessarily updated everyone's local store yet.
		- #### "P2"
			- - **P2 locks $x$ ($L(x)$):** This triggers a synchronization for $x$ only. When P2 reads $x$, it gets the correct value **$a$**.
    
			- **P2 reads $y$ ($R(y)$):** P2 did **not** acquire the lock for $y$. Because there was no lock ($L(y)$), the system did not synchronize $y$. P2 reads its own "stale" local memory and gets **NIL**.
			    
			- **The Lesson:** In Entry Consistency, if you don't use the lock, you don't get the update.
		- #### P3
			- - **P3 locks $y$ ($L(y)$):** This triggers the synchronization for $y$.
    
			- **P3 reads $y$ ($R(y)$):** Because it held the lock, it successfully pulls the update from the network and sees **$b$**.
- ![](<../Photos/Pasted image 20260318221445.png>)
- We move from the theoretical "Entry Consistency" (where locks trigger synchronization) to the practical ways we actually **implement** those locks in a software system.
	- #### Methods of Association
		- - **Explicit Association:** The programmer manually tells the system, "I am about to use Table X or Variable Y." The system then grabs the correct lock. This is common in traditional SQL databases.
    
		- **Object-Based Approach:** Every "Object" in the code (e.g., a `UserAccount` object) automatically has its own built-in lock. Accessing any data inside that object automatically triggers the lock.
		    
		    - _Effect:_ This **serializes** access—if two threads want to update the same user profile, they must wait and go one at a time.
		        
		- **Optimistic Concurrency Control (The "Alternative"):** Instead of locking _before_ you work, you just do the work and check at the very end: "Did anyone else change this while I was working?" If yes, you throw away the work and restart.
- #### Three main Challenges
	- ![](<../Photos/Pasted image 20260318222000.png>)
	- #### Some key words used
		- - **Contention:** This occurs when many processes want the same lock at the same time. High contention leads to poor **termination** rates because processes spend more time waiting than working.
    
		- **Serialization:** While it prevents race conditions, it limits the benefits of having a multi-core or distributed system. If everything is serialized, your $N$-server system performs like a 1-server system.
- ![](<../Photos/Pasted image 20260318222134.png>)
- The easiest way to remember the difference is the "Breadth" of what is being checked.

	- **Consistency (The Entire Dataset):** Deals with the relationships between **multiple** different variables (e.g., $x$ and $y$). It asks: _"If I wrote to x and then wrote to y, in what order should other people see those two different things?"_
	    
	- **Coherence (A Single Variable):** Deals with a **single** piece of data (e.g., just $x$) that exists in multiple copies (replicated). It asks: _"Does everyone agree on what the current value of x is right now?"
	- #### Key bits
		- ![](<../Photos/Pasted image 20260318222522.png>)
	- #### Why coherence is simpler
		- Coherence is often easier to manage because you aren't worried about the "logic" of the program. You are just making sure that if Processor A changes its local copy of $x$, Processor B's local copy of $x$ gets invalidated or updated.

			**Consistency** is harder because it involves the "Signature" and "Interleaving" problems we discussed at the start. It's not just about one value being right; it's about the **order of events** across the whole system being legal.
- ![](<../Photos/Pasted image 20260318222651.png>)
- #### Read Heavy Reality
	- In most massive systems (Web, Netflix, Amazon), data is **written once and read millions of times**.

	- **The Benefit:** Since updates are rare, we don't need a strict "lock-step" system like Sequential Consistency.
	    
	- **The Simplification:** We can allow "Lazy Propagation," where an update takes a few seconds to reach every server. During those few seconds, some users see the old data, and some see the new data.
- #### Some key concepts
	- ![](<../Photos/Pasted image 20260318223143.png>)
	- #### How a winner is chosen
		- - **Timestamp (Last Writer Wins):** The update with the latest clock time stays.
    
		- **Primary Replica:** One specific server is the "boss" and its version is always the truth.
		    
		- **Overwrite:** The final update received simply wipes out everything that came before it
	- #### Different consistencies 
		- ![](<../Photos/Pasted image 20260318223537.png>)





## Client-Centric Consistency Models
- ![](<../Photos/Pasted image 20260319123604.png>)
- We illustrate why we need Client-Centric Consistency 
- #### The problem
	- Phase 1
		- Alice is at home. She connects to Replica A and changes her profile picture. Replica A is now Up to date
	- Phase 2
		- Alice flies to a new city. While she is in the air, Replica A starts "lazily" telling the other replicas about the change, but it has not reached everywhere yet
	- Phase 3
		- Alice lands and connects to Replica B. Because the update has not arrived there, Replica B shows her old picture
	- From alices perspective, the system has lost her data. It feels like a bug, even if the math says its eventually consistent
	- #### Solution: Client-Centric Consistency
		- Client centric models shift the focus. Instead of worrying about the whole world being in sync, the system focuses on Alices personal history

- ![](<../Photos/Pasted image 20260319124415.png>)
- Client centric consistency came from research on the Bayou system which was specifically designed for mobile computing where network connectivity is unreliable
	- Since these systems are built on eventual consistency, updates are propagated over time rather than appearing instantly. The contribution this model makes is the focus from global sync to what an individual client observes
- #### The four Client Centric Guarantees
	- ![](<../Photos/Pasted image 20260319124859.png>)
- These guarantees are not about global strong consistency, they are designed to reduce confusing behaviour for the user (like alices missing update) in an eventually consistent environment

- ![](<../Photos/Pasted image 20260319125219.png>)
- Monotonic reads means that a processes view of a data item never moves backward in time
- #### Core definition
	- If a process reads the value of a data item x, any sucessive read operation on x by that same process will always return that same value or a more recent value
- #### Key characteristics
	- - **The "Forward-Only" Rule:** Reads never return older data than what the client has previously seen.
    
	- **What it Prevents:** It prevents the sensation of **"Time going backwards"** for a specific client.
	    
	- **The Limitation:** It **does NOT guarantee** that you are seeing the latest global value in the entire system. It only guarantees that your personal view doesn't regress.
- #### Concrete example: Distributed Email
	- The transcript provides an example of a user traveling from San Francisco to New York:

		1. **San Francisco:** The user checks their mailbox (replicated across multiple machines).
		    
		2. **New York:** The user opens the mailbox again.
		    
		3. **The Guarantee:** All messages seen in San Francisco will still be present in New York. The user will not suddenly see an older version of the mailbox or find that previously seen messages have disappeared.

- ![](<../Photos/Pasted image 20260319125556.png>)
- ## **Understanding the Notation**
	- **$W_n(x_k)$**: Process $n$ writes version $k$ of data item $x$.
	    
	- **$R_n(x_k)$**: Process $n$ reads version $k$.
	    
	- **$x_1 ; x_2$**: Version $x_2$ **follows from** (is derived from) $x_1$.
	    
	- **$x_1 | x_2$**: Version $x_2$ is **concurrent** with $x_1$ (independent, no causal link).
	    
	- **Dashed Gray Line**: Represents **propagation time** between replicas (L1 and L2).
- #### Scenario A: Monotonic Read satisfied
	- - **L1**: $P1$ reads version $x_1$ ($R_1(x_1)$).
    
	- **Propagation**: The diagram shows $x_1$ propagating to L2, and then $x_2$ (which follows $x_1$) propagating back to L1.
	    
	- **L2**: Later, $P1$ reads version $x_2$ ($R_1(x_2)$).
	- Since $X_2$ follows from x1, P1 has moved from an older version to a more recent version satisfying the guarantee
- #### Scenario B: Monotonic Read Violated 
	- - **L1**: $P1$ reads version $x_1$ ($R_1(x_1)$).
	- **L2**: Later, $P1$ reads version $x_2$ ($R_1(x_2)$).
	- The problem
		- Look at the notation for $P2$ on the L2 line: $W_2(x_1 | x_2)$. This means $x_1$ and $x_2$ are **concurrent/independent**.
	- The violation
		- Because $x_2$ is not "more recent" than or derived from $x_1$, and the diagram shows $x_1$ was already seen by $P1$ at L1, moving to a replica where $x_1$ hasn't arrived or is replaced by an independent $x_2$ breaks the client's expected timeline.
	- Why is it not a more recent version
		- He says that if we see a concurrent writes, we assume the version has not propagated yet. If P1 sees x1, and then sees a version that does not include x1 in its history, the guarantee is broken
- ![](<../Photos/Pasted image 20260319130725.png>)
- ![](<../Photos/Pasted image 20260319131050.png>)
- This focuses on the order in which a specific clients changes are applied to the system
- #### Core definition
	- A write operation by a process on a data item x is completed before any successive write operation on x by the same process
- #### Key rules
	- Think of it with your personal git commits. Each new commit builds on top of the previous one forming a chain so commit 2 always follows commit 1
	- The rules is that a processes writes must be serialized in order across all replicas
	- What it prevents -> It prevents a later write from the same process overtaking or being overwritten by an earlier
	- However this guarantees that your writes are applied in order, but it does NOT guarantee that everyones writes are globally ordered. Unrelated writes from other users can still interleave between yours
	- So the system ensures that if a process performs multiple writes to the same data item, those writes are applied in the order they were issues even if the writes are sent to different replicas

- ![](<../Photos/Pasted image 20260319131735.png>)
	- ![](<../Photos/Pasted image 20260319132305.png>)
	- #### Some takeaways
		- The semi-colon indicates that an operation depends on or follows from a previous version. If P1s second write follows its first the model is usually satisfied
		- The vertical bar represents concurrent/independent writes. If P1s second write is concurrent with its first it violates the model because the later writes ignores the state of the earlier one
		- We emphasize that $x_3$ must casually follow $x_1$. If it follows an independent $x_2$ like in diagram C the guarantee is broken

- ![](<../Photos/Pasted image 20260319132612.png>)
- #### Core definition
	- The system ensures that if a process writes a value to a data store, it will always see that value or a more recent one in any subsequent read operations
- #### Key rules and Characteristics
	- The "immediate update rule": After you make a change, you should immediately see that change reflected in any future interactions
	- The client centric limit -> We emphasize that is only for you. While you see your new profile picture immediately upon refreshing the page, other users might still see the old picture until the update propagates through the system
	- It prevents the experience of submitting an updatem only to find it missing or revered
- #### Difference with Monotonic Reads?
	- - **Monotonic Reads:** Focuses on **any** data you have seen, regardless of who wrote it. If you see a post from Bob, you are guaranteed to never "lose" that post from Bob in future reads.
    
	- **Read-Your-Writes:** Focuses specifically on **your own** actions. It guarantees that if _you_ write something, _you_ will see it in your next read.


- ![](<../Photos/Pasted image 20260319133309.png>)
	- ![](<../Photos/Pasted image 20260319133512.png>)
	- #### Quick Summary
		- A write operation by a process on data item x will always be seen by a successive read operation on by the same process
		- A client reading an older value after it has already written a newer one
		- It does not guarantee: that older clients will immediately see the write or that the system is globally consistent

- ![](<../Photos/Pasted image 20260319133716.png>)
- #### Core definition
	- A write operation by a process on a data item $x$ following a previous read operation on $x$ by the same process is guaranteed to take place on the **same or a more recent value of $x$ that was read**.
	- If you read version 1 of a file and then save a reply or an edit the system ensures your edit is applied to a version of the database that already includes version 1
	- #### What it prevents
		- It prevents updates from being applied "out of context". You would not want your response to a message to be recorded in the system if the original message you were responding to has not even arrived at the replica yet
	- #### Limitation
		- It does **not** enforce global ordering between writes from different clients unless a specific read dependency exists between them
- ![](<../Photos/Pasted image 20260319134907.png>)
	- ![](<../Photos/Pasted image 20260319135234.png>)
	- #### The Why
		- As the transcript notes, the critical moment in diagram B is when P2 moves to L2 and performs a write $x_3$ that ignores the version x1 it just read
			- - In a consistent system, if you read a specific version of a document and then hit "Save," your new version should be a child of what you just looked at.
    
			- In **Diagram B**, $x_3$ is an independent "sibling" of $x_1$, not a descendant. This breaks the link between the information **P2** observed and the information **P2** created.
- #### Summary
	- ![](<../Photos/Pasted image 20260319135513.png>)
	- ![](<../Photos/Pasted image 20260319135805.png>)
- #
