#### Video 1 - Introduction to Fault Tolerance
- #### Into on what this is about
	- ![](<../Photos/Pasted image 20260423100817.png>)
	- The core problem is inevitable failures. In decentralized architectures failures are inevitable and unlike centralized systems, distributed systems must be designed with the assumption that components fail
		- Our goal is to ensure high availability and reliability
	- So we go over some categories of failures
	- We introduce failure models which are formal descriptions of failure behaviours
	- We go into how redundancy is a key technique for handling failures 
- ### Basic Concepts
	- ![](<../Photos/Pasted image 20260423100901.png>)
	- We define the four core attributes of dependability in distributed systems and these provide a framework for evaluating how well a system handles faults
	- #### Availability
		- Availability is the property of a system being ready for immediate use
			- **Definition:** The probability that the system is functioning correctly at any given specific moment
			- High availability is almost always operational when a user attempts to access it
			- Car analogy -> The probability that the car starts the moment you turn the key
	- #### Reilability
		- The ability to run continuosly without failure over a period of time
			- **Definition:** Unlike availability, reliability is defined over a **time interval**. It is the probability that a system will function correctly for a duration $[0, t]$.
			- A key distinction is that a system crashes for 1 millisecond every hour has high availability but is unreliable as it fails frequently
				- A system that never crashes but shuts down for two weeks every year has high reliability but lower availability
			- The car analogy -> The probability that the car will complete a long road trip without the engine overheating or breaking down.
	- #### Safety
		- Safety refers to the assurance that if a system fails, it **does not result in a catastrophe**.

		- **Definition:** The property that a temporary failure will not lead to disastrous consequences.
		    
		- **Context:** This is critical for "safety-critical systems" like nuclear power plants or space missions.
		    
		- **Car Analogy:** Features like airbags, seatbelts, or "fail-safe" brakes. If the engine fails, the car should be able to stop safely rather than causing an accident.
	- ##### Maintainability

		Maintainability describes **how easily a failed system can be repaired**.
		
		- **Definition:** A measure of the effort required to restore a system to its functional state.
		    
		- **Impact on Availability:** Highly maintainable systems often have high availability because they can be fixed (sometimes automatically) very quickly.
		    
		- **Car Analogy:** How easy it is to change the oil, replace a tire, or find parts. A car requiring specialized tools and rare parts has low maintainability.
- ![](<../Photos/Pasted image 20260423101636.png>)
- Now we describe the chain between faults errors and failures and we categorize the different types of faults encountered in distributed system
- #### The relationship chain: Fault -> Error -> Failure
	- Fault is the root cause of the problem like a buggy line of code a loose cable or bad weather
	- Error is the resulting state within the system that could lead to a failure like a crashed state in a program
	- Failure -> When the system can no longer meet its promises to the user 
- ##### Managing Faults
	- Building dependable systems involves four strategies for handling faults
		- **Preventing:** Ensuring faults don't happen in the first place.
		- **Removing:** Identifying and fixing faults after they appear.
		- **Forecasting:** Predicting when a fault might occur.
		- **Tolerating:** Allowing the system to continue operating despite the presence of a fault -> The focus of this course and an example
			- Error correcting code allows a system to tolerate poor transmission lines by fixing corrupted bits automatically
- ##### Classification of faults
	- Faults are categorized by their duration and frequency
		- Transient faults
			- - **Behavior:** Occur once and then disappear.
			- **Solution:** Usually resolved by simply retrying the operation.
			- **Example:** A bird flying through a microwave transmitter beam causing temporary signal loss
		- Intermittent faults
			- - **Behavior:** They appear, disappear, and reappear seemingly at random.
			- **Challenge:** These are the **most difficult to diagnose** because the system might pass tests when checked, only to fail again later.
			- **Example:** A loose connector or a "dodgy" wiring connection.
		- Permanent faults
			- - **Behaviour:** Persist until the faulty component is physically replaced or the logic is fixed.
			    
			- **Example:** A burnt-out CPU chip, a software bug in the logic, or a physical disk head crash.

- ![](<../Photos/Pasted image 20260423102631.png>)
- #### Crash Failure
	- A server halts and becomes completely unresponsive
		- **Key Characteristic:** The server works **perfectly correctly** right up until the moment it stops.
		- Like an OS blue screen or a server power loss requiring a reboot
- #### Omission Failure
	- Server fails to respond to requests
		- **Receive Omission:** The server never "sees" the incoming message (e.g., no active thread is listening to the socket).
		- **Send Omission:** The server processes the request but the outgoing message never hits the network (e.g., due to a buffer overflow).
- #### Timing Failure
	- Response is correct but it arrives outside of the required time window
		- **Too Early:** Can overwhelm the recipient's buffer.
		- **Too Late:** Can cause performance degradation or system timeouts in real-time applications (e.g., video streaming).
- #### Response failure
	- The server responds within the time limit, but the **content** of the response is wrong.
		- **Value Failure:** The data returned is incorrect (e.g., a search engine returning unrelated links).
		- **State-Transition Failure:** The server follows the wrong logic flow (e.g., it receives an unknown request and executes an action it wasn't supposed to, ending up in a faulty state).
- #### Arbitrary Failure
	- The most complex and dangerous failure type
		- **Behaviour:** The server produces arbitrary, unpredictable responses at any time.
		- **The "Insidious" Nature:** A Byzantine server might provide a response that **looks correct** but is internally flawed or malicious.
- ![](<../Photos/Pasted image 20260423103506.png>)
- In asynchronous model the system makes zero assumptions about time
	- **Characteristics:** No assumptions on process execution speed or message delivery latency.
	- Processes may appear unresponsive due to slow performance or message loss so its impossible to distinguish between a crashed process and one that is simply running slowly
- ![](<../Photos/Pasted image 20260423103520.png>)
- A synchronous model assumes strict, predictable bounds on all operations
	- **Characteristics:** Process speeds and message delivery times are known and guaranteed.
	- **Failure Detection:** If a process does not respond within a specific timeout, you can conclude with **100% certainty** that it has crashed.
	- Purely sync systems are theoretical and do not exist i the real world due to unpredictable network jitter
	- - Tr**ain Station Analogy:** Every train follows an exact schedule. If the 3:00 PM train isn't there by 3:01 PM, you know for certain it has failed.
- ![](<../Photos/Pasted image 20260423103421.png>)
- This is the realistic model for most distributed systems. It assumes the system is synchronous most of the time but allows for periods of asynchrony
	- Behaves like a sync system most of the time 
	- Occasionally operates in an async way due to network issues 
	- Failure detection -> Timeouts are used to suspect failures but they are not perfect
		- A design challenge is that fault tolerance mechanisms must account for false crash detections -> cases where a process is labelled as "dead" but is actually just slow 
		- **Train Station Analogy:** Trains usually follow the schedule, but bad weather or track obstacles occasionally cause delays. If a friend is late, you assume a delay, but you have to be prepared for the rare case that the train actually broke down.

- ![](<../Photos/Pasted image 20260423104728.png>)
- Halting failures which occue when a process stops functioning entirely. These failures are classified not just by the fact that they stop, but by how detectable they are to the rest of the system this determines how a distributed system responds and how complex the fault-tolerance mechanism needs to be
	- Fail-Stop
		- **Behavior:** The process crashes and stops immediately.
		- **Detectability:** **Reliable and immediate.** Other processes can conclude with 100% certainty that the process has stopped.
		- Example -> A server crashes and its absence is immediately visible to all neighbours. This is the ideal failure scenario for developers because it removes uncertainty
	- Fail-Noisy
		- Like fail-stop, the process eventually crashes
		- **Detectability:** **Eventually reliable, but with a delay.** There is a window of time where the system is unsure if the process is crashed or just slow.
		- This aligns with partially synchronous where timeouts eventually work but are not instant
	- Fail-Silent
		- **Behaviour:** The process halts without any notification or outward signal.
		- **Detectability:** **Hidden and undetectable.** Other processes wait for responses that never arrive, leading to wasted time and system "hangs."
		- **Example:** A database stops responding but doesn't drop the connection or send an error message, leaving clients in a state of perpetual waiting.
	- Fail-Safe
		- - **Behaviour:** The process may stop or act unpredictably, but it is **designed to do no harm.**
    
		- **Detectability:** Irrelevant to safety. The priority is that the failure does not propagate or cause data loss.
		- **Example:** A system shuts down in a way that ensures all critical data is flushed to disk and locked, preventing corruption even if the service is gone.
	- Fail-Arbitrary
		- - **Behaviour:** The process fails in any way possible outputting wrong data, acting maliciously, or crashing without warning.
    
		- **Detectability:** **Extremely difficult.** There is no guarantee of detection or reliable behavior.
		    
		- **Relationship:** This is the most severe type of failure and is synonymous with the **Byzantine failure** mentioned earlier.
- ![](<../Photos/Pasted image 20260423110006.png>)
- Failure masking is the process of hiding faults from the rest of the system so that services appear to continue without interruption. The primary mechanism for masking is redundancy, categorized into three distinct types
	- #### Information Redundancy
		- Involves adding extra bits to the data itself to protect its integrity during transmission or storage
			- **Goal:** To detect and correct data corruption.
			- **Mechanism:** By sending more data than is strictly necessary for the message, the receiver can reconstruct the original value if parts are lost or flipped.
			- Hamming codes (error-correcting codes) which can detect and fix single0bit errors in noisy communication channels (look in book)
	- #### Time redundancy
		- This involves repeating an action  or operation in the hope that a subsequent attempt will succeed
			- **Goal:** To overcome **transient** or **intermittent** faults.
			- - **Mechanism:** If a network request or database transaction fails, the system simply retries the operation.
			- We just assume the failure is temporary. If the operation works on the second or third try the fault is just masked from the user
	- #### Physical Redundancy
		- This is the most common form of redundancy, involving the addition of extra hardware or software components.
		- The goal here is to tolerate the complete failure of a component
			- Levels of implementation
				- - - **Hardware Level:** Duplicating physical devices. If one server or storage disk crashes, a duplicate is ready to take over.
        
			    - **Software Level:** Running multiple instances of the same process or service (Process Replication). If one instance hangs or crashes, the others continue to process the workload.
			- - **Lecturer's Analogy:** Having two professors for one course. If one gets sick, the other takes over, masking the "failure" from the students.
- ## Process Resilience - Video 2
	- ![](<../Photos/Pasted image 20260423111059.png>)
	- We now look at structural and algorithmic approaches to achieving fault tolerance so we move from what failure to the how of architrctual resilience
	- We will then look at all the concepts above

	- ![](<../Photos/Pasted image 20260423111422.png>)
	- One of the key properties of prcoess groups is that when an external process "P" sends a single message to the group, all members of that group receive it
		- The redundancy factor here is that this ensures that if one member crashes, others still have the necessary information (the message) to carry out the required task
	- Dynamic Nature of groups
		- Process groups are not static, they are highly adaptable during system runtime
			- **Membership Flexibility:** Processes can join or leave groups at any time.
			- **Lifecycle:** Groups can be created or destroyed dynamically based on the system's needs
			- **Overlapping Membership:** A single process is not restricted to one group; it can belong to multiple groups simultaneously to perform different roles.
	- Abstraction of Groups
		- Process groups provide a high level abstraction that hides complexity from the sender (Process P)
			- To process P, the group looks like one single destination
			- The sender does not need to know
				- How many members are in the group
				- The individual identities so like Q1..Qn
				- Where the members are phyiscially located in the network

- ![](<../Photos/Pasted image 20260423112055.png>)
- We discuss two ways to organize members within a process group, detailing the trade offs between resilience and coordination efficiency
- #### Flat groups
	- In a flat organization, all processes are equal. There is no central authority or leader.
		- **Decision Making:** Accomplished collectively, usually through voting or distributed consensus mechanisms.
		- **Advantage (Resilience):** No single point of failure. If one process crashes, the group simply shrinks and continues its work.
		- **Disadvantage (Overhead):** Coordination is complex and slow. Every member must participate in decisions, leading to high communication overhead and potential delays.
- #### Hierarchical Groups
	- This employs a model where one process acts as the leader and the other are subordinates
		- **Decision Making:** Centralized. Requests are sent to the coordinator, who assigns tasks to the most suitable worker.
		- **Advantage (Efficiency):** Decision-making is very fast because the coordinator does not need to consult the entire group.
		- **Disadvantage (Vulnerability):** The coordinator is a **single point of failure**. If it crashes, the entire group stalls.
		- **Mitigation (Leader Election):** To handle coordinator failure, hierarchical groups use **Leader Election algorithms** to promote a worker to the coordinator role. While this adds resilience, it introduces complexity in managing the election process.
- #### When to choose?
	- It depends on priority so flat groups are better when absolute resilience is required and delays are acceptable
	- Hierarchical groups are better for high-performance systems that can afford the complexity of a leader election system 


- ![](<../Photos/Pasted image 20260423112904.png>)
- Now we talk about how distributed systems track which processes belong to which groups. There are two primary architectural patterns for membership management, each with advantages and disadvantages
	- #### Centralised Group management
		- In this model, a dedicated **Group Server** acts as the authoritative registry for all group-related activities.
		- **How it Works:** The server maintains a central database of every group and its associated members. It processes every request to create groups, delete groups, join, or leave.
			- **Pros:** * **Simplicity:** Easy to implement because there is only one "source of truth."
				- **Efficiency:** Membership lookups and updates are fast and straightforward.
			- Cons
				- **Single Point of Failure (SPOF):** If the group server crashes, the entire membership system is lost. No new members can join, and existing groups may lose their context, requiring complex recovery.
	- #### Distributed Group management
		- In the distributed model, there is no central server. Instead, membership logic is handled by the **group members themselves**.
		- How it works
			- **Joining:** A process wishing to join sends a multicast message to all current members of the group.
			- **Leaving:** A process leaves by multicasting a "goodbye" message to the group

- ![](<../Photos/Pasted image 20260423113627.png>)
- While the distributed group model offers higher resilience by removing a single point of failure, there are some challenges the happen when you dont have central authority
	- Fault detection
		- Unlike a standard leave where a process sends goodbye a crash is silent
			- Other members only realize a failure has occurred when a process stops responding to communication
			- A process cannot be removed from the group registry based on a hunch, the failure must be confirmed by the remaining memebers before the group state is updated
		- Synchronous Join/Leave Operations
			- The timing of group membership changes must be precise and consistent across all members to avoid data loss or ghost messages
				- As soon as a process joins, it must be integrated into the message flow immediately, It should not muss any messages sent to the group from that exact point forward
				- Once a process leaves the group must ensure no more messages are routed to it
				- The challenge -> In a distributed environment ensuring that every member agrees on the exact message index where a member joined or left is a complex synchronization problem
		- Group collapse and rebuilding
			- A major risk in the distributed model is a **catastrophic failure** where so many processes crash that the group can no longer function or maintain its own membership list.
				- **Initiating Recovery:** A process must step up to initiate the "rebuilding" of the group.
				- **The Coordination Conflict:** If multiple surviving processes try to rebuild the group at the same time, they might create conflicting versions of the group.
				- **The Solution:** Systems often use a **Leader Election algorithm** to pick one specific process to lead the reconstruction, ensuring a single, consistent recovery path.
		- #### TLDR
			- Without a central server the surviving members must perform "dectective work" to identify crashes and use "consensus" to ensure everyone sees the same group membership at the same time
- ![](<../Photos/Pasted image 20260423114842.png>)
- We look at the mathematical requirements for achieving failure masking so the ability of a process group to hide the fact that a component has failed from the rest of the system - so we look at the replication straetgies and how much we need to replicate
	- #### Replication Strategies
		- Tbh take a look in the the book about replication stratgeies struggling to see how they fit in all of this
		- We outline two protocols for managing replicated processes within groups
			- Primary-Backup Protocol
				- -  **Structure:** Hierarchical. One **Primary** handles all write operations; others act as **Backups**.
        
			    - **Failure Handling:** If the primary crashes, backups run a **leader election** to pick a new primary.
			        
			    - **Trade-off:** Simple to manage, but backup resources are mostly idle until a failure occurs.
			- Replicated-Write protocols
				- A flat system. Uses active replication or qurom based protocols
					- Active replication is when one request comes in it is multicast to every single node in the group simultaneusly
					- Quorum_based Protocols -> Instead of requiring everyone to be involved you only need a majority so if 3 agree on a write then its sucessful -> use it to allow the system to keeo moving if some nodes are slow
				- Failure handling: All process are involved in handling operations simultaneously
				- Trade off -> Is that there is no single point of failure (resilient), but requires complex distributed coordination
	- #### K-fault tolerance
		- A system is k-fault tolerant if it can survive the failure of k components and still function correctly. The number of required replicas depends entirely on the failure model
		- ##### Silent failures
			- If processes simply stop responding without sneding bad data, you only need enough to ensure at least one is still alive
				- **Requirement:** $k + 1$ processes.
				- **Logic:** If $k$ processes crash, the $1$ remaining process can still provide the correct service.
		- Arbitrary (Byzantine) Failures
			- If failed processes can send incorrect, random, or malicious data, you need a "voting" majority to drown out the "liars."
				- **Requirement:** $2k + 1$ processes.
				- **Logic:** If $k$ processes lie, you still have $k + 1$ honest processes. Since $k + 1 > k$, the majority vote will always be the correct one.
	- #### Failure threshold
		- Every replicated system has a breaking point
			- **The Limit:** Once the number of failed components exceeds $k$, the group has reached its **Failure Threshold**.
			- **The Result:** The group can no longer be trusted. The results become unreliable, and the entity ceases to function as a "fault-tolerant" unit.

- ![](<../Photos/Pasted image 20260423121002.png>)
- Now we address the core challenge of distributed consensus, ensuring that all healthy nodes in a group agree on the exact same sequence of actions, even when some nodes are crashing
	- The goal
		- For a process group to act as a single reliable entity, every **non-faulty** process must follow the **same order** of commands.
		- **The Logic:** If Server A executes "Add 5, then Multiply 2" but Server B executes "Multiply 2, then Add 5," their internal states will diverge. To be fault-tolerant, they must be perfectly synchronized.
	- The lecturer distinguishes between an easy environment and a hard one so failure free vs faulty environments
		- **Easy (Failure-Free):** You can use a **Sequencer** (a single node that stamps each message with a number: 1, 2, 3...) or **Totally Ordered Multicast**. As long as no one crashes, everyone just follows the numbers.
		- **Hard (Faulty):** If the sequencer crashes, or if nodes crash while sending messages, some nodes might see command #2 while others never receive it. This is where consensus becomes a "fundamental challenge."
	- The flooding consensus algorithm
		- We introduce a specific method to reach agreement when failures are possible. It operates through a cycle of sharing and selection
			- **Step 1: Share:** Every process broadcasts its own list of proposed commands to every other process in the group.
			- **Step 2: Merge:** Each process collects all the lists it received from others and merges them into one large master list of "available commands."
			- **Step 3: Select:** Each process uses a **Deterministic Selection Algorithm**. Because the algorithm is identical on every server and they are working from the same merged list, they will all pick the exact same command to execute next.
	- Consensus is the glue that keeps replicas identical while simple sequencers work when everything is perfect. Flooding algorithms allow nodes to compare notes so share and merge and use pre set rules to agree on the next step even if some nodes have dropped out (This does not handle when nodes send incorrect stuff this is just when nodes stop working)
- ![](<../Photos/Pasted image 20260423122117.png>)
- Here we see a situation where a process crashes in the middle of a communication round leaving the remaining nodes with inconsistent information
- #### The scenario
	- The diagram illustrates a group of four processes ($P_1$ through $P_4$) during **Round $r$**:
		- - **The Failure:** $P_1$ crashes mid-broadcast.
		- **The Result:** $P_2$ successfully received $P_1$'s message, but $P_3$ and $P_4$ did not.
		- **The Conflict:** $P_2$ now has a "complete" set of data and is ready to **decide**. However, $P_3$ and $P_4$ are stuck; they know $P_1$ is silent, but they don't know if $P_1$ sent its data to someone else before dying.
	- #### Solution is to propagate in round r + 1
		- To maintain consistency, the system prevents $P_3$ and $P_4$ from guessing. Instead:

			- **Wait and Move:** $P_3$ and $P_4$ postpone their decision and move to the next round ($r+1$).
			    
			- **Propagation:** $P_2$, having reached a decision, broadcasts that decision to the group in the new round.
			    
			- **Consensus:** Once $P_3$ and $P_4$ receive the broadcast from $P_2$, they adopt that decision as their own. This ensures all survivors execute the **exact same command**.
- #### Handling Secondary Failures
	- The lecturer explains that the system must also be robust if the messenger P2 in this case fails
		- Message loss -> If P2 broadcast is lost it uses retransmission to try again
		- Messenger Crash -> If p2 crashes after deciding but before everyone heres it another process like p4 must take over the responsability of rebroadcasting the decision
- Here in failure detection we use timeouts to reliably identify which processes are dead
- We then use delayed execution to postpose decisions during uncertainity to prevent inconsistency
- We use propagation so making sure that eventually a decision made by one is known by all
- We also use redundancy -> rebroadcasts and retransmissions ensuring that messages get through even if links are flaky
	- The big message of this diagram is that consensus requires patience. If a node crashes and creates an information gap, the remaining nodes must use the subsequent round to fill the gap by sharing decisions already made, ensuring the group never diverges
- ![](<../Photos/Pasted image 20260423124449.png>)
- Paxos is the foundational algorithm for reaching consensus in non ideal systems. While previous models like "Fail-stop" are simple, Paxos is designed for the messy reality of networked environments
- Fail-Stop -> This assumes processes are either 100% correct or they crash and stay dead
- Fail-Noisy (More realistic) -> Processes might restart, behave erractically or have communication delays. In this model we can eventually detect a crash but there is much more uncertainty in the mean time
- #### Core mission of Paxos
	- Its built to solve the problem -> Reaching consensus in a network of unreliable processes
		- It is designed to handle nodes that
			- Crash -> Simply stop working
			- Restart -> Go offline and then come back with a blank or outdated memory
			- Behave Erratically -> Exhibit unpredictable timing or communication issues 
	- But it is difficult and hard to understand 
- ![](<../Photos/Pasted image 20260423125249.png>)
- The three roles in Paxos
	- While a single physical server can play all three roles simultaneously, logically they are distinct
		- Proposers: The "active" participants. They suggest values (commands) that they want the group to agree upon
		- Acceptors: The Judges -> They form a group that decides which proposed value to accept. A decision is only reached when a majority of acceptors agree
		- Learners: The "observers". Once the acceptors reach a majority decision, the learners discover what that value is and execute it 
	- Two phase executution
		- Unique numbering: A proposer picks a unique proposal number (n) and sends a prepare request to a majority of acceptors
		- The promise: If an acceptor receives a request with a number n higher than any they have seen before, they promise never to accept any future proposals numbered lower than n why?
			- ![](<../Photos/Pasted image 20260423130502.png>)
			- So older delayed proposals are discarded in favour of the most recent one
		- Phase 2 Accept phase
			- The request -> If the proposer gets promises from a majority, it sends an accept request with the actual value it wants decided
			- The majority -> If a majority of acceptors sign off on this (meaning they havent made a newer promise to a different proposer in the meantime) the value is officialy chosen
		- #### Why is it hard
			- ![](<../Photos/Pasted image 20260423130812.png>)
- ![](<../Photos/Pasted image 20260423130905.png>)
- ##### Beyond Crash failures
	- The lecturer emphasizes that protocols like standard **Paxos** are designed for **Crash Failures** (nodes stop working). In the real world, we must account for **Arbitrary Failures**, where a node continues to run but behaves unpredictably.

	- **Conflicting Messages:** A process might tell Node A "The value is 1" while telling Node B "The value is 2."
	    
	- **Intent vs. Accident:** Whether this happens because of a software bug (unintentional) or a hacker (intentional/malicious), the result is the same: **system state divergence**.
- #### Key failure types: Omission vs Commission
	- To handle arbitrary failures, we categorize them into two main types based on what the process didnt do versus what it did wrong
		- Omission Failures (Failures to act)
			- - **Definition:** The process fails to perform an expected action.
			- **Examples:** Failing to send a required message or failing to receive/process an incoming request.
			- **Impact:** The system waits for data that never arrives.
		- Commission Failures ("Incorrect action")
			- - **Definition:** The process performs an action, but does it incorrectly or inappropriately.
    
			- **Examples:** Sending the wrong data, sending different values to different peers, or misbehaving against the protocol rules.
			    
			- **Impact:** This is much more dangerous than omission because it can lead to **incorrect decisions** that compromise the entire system's integrity.
- ![](<../Photos/Pasted image 20260423150231.png>)
- We go through the most common scenarios for Arbitrary failures and the math bounds to survive them
- We have two diagrams which show how system state diverges (so nodes no longer agree on truth)
	- Case A
		- In this scenario, the leader ($P_1$) acts correctly, but a subordinate process ($P_2$) "forges" or corrupts the data before passing it on.

		- **Mechanism:** $P_1$ sends value **'a'** to $P_2$. However, $P_2$ sends value **'b'** to $P_3$.
		    
		- **Conflict:** $P_3$ now receives conflicting information: **'a'** from the leader and **'b'** from $P_2$. Without a majority to check, $P_3$ doesn't know which one to trust.
	- Case B

		This is the classic **Byzantine Failure** where the leader ($P_1$) is the source of the malice/error.
		
		- **Mechanism:** $P_1$ sends **'a'** to $P_3$ but sends **'b'** to $P_2$.
		    
		- **Conflict:** When $P_2$ and $P_3$ compare notes, they realize they were told different things. The system state has diverged because different nodes have different "truths."
- Now we introduce Practical Byzantine Fault tolerance (PBFT) as the solution for these cases
	- **The Tolerance Formula:** $f = \frac{n-1}{3}$
	- This means that to tolerate f malicious nodes, you need at least 3f + 1 total nodes
- Comparing Raft vs PBFT
	- **PBFT:** Built from the ground up for **Byzantine failures**. It is highly robust but very complex.
	- **Raft:** Primarily built for **Crash failures** (like Paxos). While it is easier to understand and can be "adapted" to handle some arbitrary failures, it is inherently **less robust** against active malice than PBFT


- ![](<../Photos/Pasted image 20260423150920.png>)
- We go through some of the difficulties in designing distributed systems that are resistant to Byzantine (Arbitrary) Failures. Because these systems cannot rely on nodes being honest, the logic must be significantly more defensive
- ##### Detecting Malicious Behaviour
	- The first challenge is simply knowing that a fault has occurred. In a crash-failure model, silence is the signal. In an arbitrary model, the signal is **Inconsistency**.

		- **The Problem:** A node might send messages that technically follow the protocol but contradict previous data it sent or conflict with what other nodes are reporting.
		    
		- **The Solution:** Nodes must perform constant "cross-checks." Every piece of information must be verified against the broader context of the group's state.
- #### Ensuring Consistency Despite Failures
	- - **The Problem:** If a malicious leader tells Node A "Commit" and Node B "Abort," the system's integrity is destroyed.
    
	- **The Goal:** The system must guarantee that all **non-faulty processes** reach the same final decision, regardless of the "noise" or "lies" injected by faulty nodes.
	    
	- **Mechanism:** This is achieved through **Majority Voting** and **Quorums**, ensuring that incorrect information is mathematically outvoted by the honest majority.
- #### Handling Mixed Failure Models
	- A robust system cannot just be good at catching "liars"; it must also handle "silent" nodes simultaneously.
	
	- **The Problem:** Real-world systems face a combination of **Crash** (nodes stopping), **Omission** (lost messages), and **Commission** (incorrect data).
	    
	- **The Solution:** Sophisticated protocols like **PBFT (Practical Byzantine Fault Tolerance)** are required. These are "heavier" than crash-only protocols (like Paxos) because they must include:
	    
	    - Robust time-outs for missing messages.
	        
	    - Cryptographic signatures to prevent forging.
	        
	    - Multiple rounds of peer-to-peer voting to confirm a leader's message is consistent.

- ![](<../Photos/Pasted image 20260423153858.png>)
- We outline now the formal requirements for Byzantine Agreement (BA), which is the consensus when you cant trust that every participant is telling the truth
- #### System Setup and Assumptions
	- We set up a primary backup model, but with a highly defensive set of network assumptions
		- The group: One Primary and n-1 backups
		- The input: A client sends a binary value (True or false) to the primary
		- The rules of the road
			- **Message Loss Detection:** If a message doesn't arrive, we know it’s missing (likely using timeouts).
			- **Message Integrity:** We use techniques like digital signatures or checksums. If a message is altered in transit, it is detected and thrown away.
			- **Sender Identity:** You cannot "spoof" a message. If a Backup receives a message from $P$, they are 100% sure it actually came from $P$.
	- The two rules of Byzantine Agreement
		- For a system to claim it has reached Byzantine Agreement, it must satisfy two specific conditions and these handle where either the primary is a liar or some of the backups are liars
		- Ba1: Agreement
			- All non faulty backup processes must store the same value
			- **The Problem it solves:** This stops the system from splitting into two "truths." Even if the Primary is malicious and tells $B_1$ "True" and $B_2$ "False," the non-faulty backups must talk to each other and eventually agree on **one** of those values (or a default).
		- BA2: Validity
			- If the primary is non-faulty, every non-faulty backup must store the exact value the primary sent.
			- The problem it solves -> ensures that good leaders are actually followed. If the primary is honest and sends true a group of malicious backups cannot collude to force the honest backups to store false
	- #### Why is this hard though?
		- The core difficulty lies in the **"Three-Node Problem."** Imagine a Primary, an Honest Backup, and a Malicious Backup.
			
			1. The Malicious Primary tells Honest Backup "True" and tells Malicious Backup "False."
			    
			2. When the backups compare notes, Honest Backup says "I got True," and Malicious Backup says "I got False."
			    
			3. The Honest Backup doesn't know who is lying: is it the Primary (who sent different things) or the other Backup (who is lying about what it received)?
	- #### TLDR
		- BA1 says we must all agree even if the boss is a liar
		- BA2 says if the boss is honest we must agree with the boss
- ![](<../Photos/Pasted image 20260423154913.png>)
- We show explicitly why 3K processes are not enough to handle k arbitrary Byzantine failures
	- Scenario A The faulty primary P is malicious
		- - **The Action:** $P$ tells Backup 1 ($B_1$) "**True**" and tells Backup 2 ($B_2$) "**False**."
    
		- **The Exchange:** $B_1$ and $B_2$ swap what they heard.
		    
		- **The Result:** $B_1$ has $\{T, F\}$ and $B_2$ has $\{F, T\}$.
		    
		- **The Conflict:** From the perspective of $B_1$, they don't know if $P$ is the liar or if $B_2$ is lying about what they heard. They are stuck in a 1-vs-1 deadlock with no majority to break the tie.
	- Scenario B: The faulty Backup 
		- In this case, the Primary ($P$) is honest, but $B_1$ is malicious.
		
		- **The Action:** $P$ (the honest boss) tells everyone "**True**."
		    
		- **The Exchange:** Honest $B_2$ tells $B_1$ "I got **True**." However, malicious $B_1$ tells $B_2$ "I got **False**."
		    
		- **The Result:** Honest $B_2$ now has a set $\{T, F\}$.
		    
		- **The Conflict:** $B_2$ is in the **exact same position** as in Scenario (a). They see a conflict between the Primary and their peer. They cannot tell if the Primary is honest (Scenario B) or lying (Scenario A).
	- If we add a 4th node so 3k + 1 we have the tie breaker we need
	- SO you dont just need a majority you need a super majority

- ![](<../Photos/Pasted image 20260423155744.png>)
- Reliability is never free. The more resilient a system is, the slower it becomes
	- **Message Overhead:** To reach consensus—especially in Byzantine models—processes must "gossip" extensively.
	- Decision-making is throttled by the need to wait for a majority or super-majority of responses. EVery operation that takes one step in a centralized system now takes multiple rounds of network communication
- Complexity og tight coupling
	- Every node must verify caims of every other node so processes are locked into a rigid protocol -> You cant skip these rounds as you destroy the safety guarantees
- Impracticality Threshold
	- Is higher fault tolerance always better? Not necessarily. There is some point of diminishing returns
		- **Resource Demands:** Achieving high levels of $k$-fault tolerance (like $3k+1$ for Byzantine) requires massive amounts of hardware and bandwidth.
		- **Impossible Scenarios:** In highly asynchronous or extremely large-scale systems, the sheer volume of message exchanges required for BFT can make it technically impossible to provide a responsive service.

- ![](<../Photos/Pasted image 20260423160320.png>)
- #### Some key points on reaching Consensus
	- We reinforce the 2k + 1 majority rule for crash failures, but adds a critical real-world nuance:
		- Independence -> The math works because we assume faulty processes fail randomly and independently
		- The collusion risk -> If faulty processes collude reaching consensus becomes significantly harder and hence BFT tolerance requires even more nodes
	- The three formal requirements for Consensus
		- For a consensus algorithm to be considered correct in CS it must satisfy these three properties simultaneously
			- **Agreement:** Every non-faulty process must eventually decide on the **same output**. There can be no "split" decisions.
			- - **Validity:** The chosen output must be **valid**. If every node proposes "Value A," the system cannot suddenly decide on "Value B." The result must originate from one of the proposed values.
			- 1. **Termination:** The algorithm cannot run forever. Every non-faulty process must **eventually reach a decision**.
	- Why is consensus even important
		- It is the brain behind many systems when
			- Electing a coordinator: Choosing a new leader after a crash
			- Committing a Transaction: Ensuring all parts of a distributed database agree to save or discard a change
			- Task allocation-> Deciding which worker node is responsible for which specific piece of work to avoid duplication or gaps 
	- While consensus is "straightforward" in an ideal system in the real word wheres theres imperfect real world communication and process failures it makes it one of the most studided and difficult problems in distributed computing


- ![](<../Photos/Pasted image 20260423161225.png>)
- Here we define a sort of possibility space for consensus and it explains that consensus is not always mathematically possible it depends entirely on the combination of your system timing and communication behaviour
	- #### The four dimensions of a system
		- **Processor Behaviour (Synchronous vs. Asynchronous):*
			- **Synchronous:** Processes move in "lockstep." No process can get too far ahead of another ($C + 1$ steps).
			- **Asynchronous:** Processes have no shared clock and no speed limits. One might be lightning-fast while another is incredibly slow.
		- **Communication Delay (Bounded vs. Unbounded):**
			- **Bounded:** You know the maximum time a message will take (e.g., max 50ms).
			- **Unbounded:** A message might take 1ms or 1 hour; there is no guarantee.
		- **Message Ordering (Ordered vs. Unordered):**
			- **Ordered:** If I send Message A then Message B, you receive them in that exact order ($A \rightarrow B$).
			    
			- **Unordered:** Messages can arrive in any sequence.
		- - **Message Transmission (Unicast vs. Multicast):**
		    - **Unicast:** One-to-one communication.
		        
		    - **Multicast:** One-to-many communication.
	- #### Reading the matrix: Where is Consensus Possible?
		- The X marks indicate the rare scenarios where a consensus solution actually exists.
		- In sync systems
			- Its generally possible all x's if its unbounded you need ordered messaging
		- Async systems
			- Its more difficult we need an ordered multicast
		- The impossible zones
			- Mainly for sync if we have unordered messaging and its unbounded
			- Async if the messaging is not ordered then not possible
	- #### Workarounds
		- Most systems operate in the bottom right
		- To make async with unicast work we would need to add some layers
			- TCP for ordering 
			- Could use timeouts to pretend the system is sync although we could be wrong (False crash detection)
- ![](<../Photos/Pasted image 20260423162517.png>)
- Consistency (Safety)
	- Consistency guarantees that every read receives the most recent write or an error.
	- **The Goal:** To the client, the distributed cluster should be indistinguishable from a single, perfectly reliable node.
	- **The "Safety" Aspect:** It prevents "bad" things from happening, such as a user seeing an outdated bank balance or a deleted file.
- Availability (Liveness)
	- **The Goal:** The system must stay "up" and responsive, even if some nodes are failing.
	- **The "Liveness" Aspect:** It ensures "good" things eventually happen—the client isn't left hanging indefinitely.
- Partition Tolerance
	- Partition Tolerance means the system continues to operate despite an arbitrary number of messages being dropped or delayed by the network between nodes.
	- In modern distributed systems network partitions are inevitable so partition tolerance is usually a non-negotiable requirement
- #### The CAP trade off
	- Consistency + Partition Tolerance
		- If the system cannot guarantee that all nodes have the latest data (due to a partition), it will refuse to respond to the request.
			- - **Outcome:** The system is consistent but "unavailable" during the partition.
			- **Use Case:** Financial systems or distributed locks where incorrect data is worse than no data.
			- So availability is sacrifiec
	- Availability + Parition tolerance
		- The system will provide a response even if it cannot confirm the data is the most recent.
		- **Outcome:** The system is available but "inconsistent." Nodes on different sides of the partition may provide different answers.
		- Use case Social media

- ![](<../Photos/Pasted image 20260423163258.png>)
- Without a reliable way to tell if a node is dead or alive, all the consensus and replication protocols we discussed cannot function
	- ## Active vs. Passive Detection

		The slide defines two philosophical approaches to monitoring "health" in a group:
		
		- **Active Failure Detection (Heartbeats/Probes):** * Processes actively send "Are you alive?" (ping) messages to their peers.
		    
		    - **Pros:** Reliable and consistent.
		        
		    - **Cons:** High network overhead (thousands of pings can clog bandwidth).
		        
		- **Passive Failure Detection:**
		    
		    - A process simply listens. If it hasn't heard from a peer during normal operation for a while, it assumes something is wrong.
		        
		    - **Pros:** No extra "ping" traffic.
		        
		    - **Cons:** Only works if the system is constantly busy; otherwise, silence might just mean there is no work to do
	- #### Timeout Problems
		- The industry standard for failure detection is the **timeout**, but it is a "crude" instrument.
		
		- **False Positives:** A process might be perfectly healthy but very busy (high CPU) or behind a congested network link. If it doesn't reply in time, the system "convicts" it as dead, which can lead to unnecessary leader elections or data re-balancing.
		    
		- **The Dilemma:** If you set a short timeout, you detect failures fast but get many false positives. If you set a long timeout, your system hangs for a long time before recovering.
	- #### Some alternatives to timeouts
		- Because simple timeouts are inaccurate, modern systems use more collaborative methods:
		
		- **Gossip-Based Detection:** Nodes periodically share their "heartbeat counters" with random neighbors. This information spreads like a rumor. If Node A's counter hasn't increased in a long time, the entire network eventually reaches a consensus that Node A is likely dead.
		    
		- **Indirect Probing:** This solves the **Network vs. Node failure** mystery.
		    
		    - If Process P can't reach Process Q, it doesn't immediately mark Q as dead.
		        
		    - Instead, P asks "neighbour" processes: _"Hey, can any of you talk to Q?"_
		        
		    - If the neighbours can talk to Q, P knows it's just a **network link failure** on its end. If nobody can talk to Q, it's confirmed as a **node crash**.

- #### Reliable Client-Server Communication
	- ![](<../Photos/Pasted image 20260423170009.png>)
	- We look at point to point communication failures,RPC semantics, dseign tradeoffs so now we are looking at how processes physically talk to each other

- ![](<../Photos/Pasted image 20260423170346.png>)
-  To transmit data from one point to another. We require a protocol that establishes communication between the two endpoints. 
- This is provided by the transport Layer protocols, which are responsible for setting up and managing end to end communication. 
	- TCP
		- - **Reliability:** It is the standard for distributed systems because it is "reliable."
    
		- **Recovery:** It automatically handles network errors by using **acknowledgements** (the receiver confirms it got the data) and **retransmissions** (the sender resends data if no confirmation arrives).
	- UDP - User datagram protocol
		- **No Guarantees:** It does not ensure the data arrives or stays in order.
		- - - **Application Responsibility:** If the system needs reliability, the programmer must build that logic manually into the application itself, as the protocol won't help.
	- TCP is a managed connection that fixes its own mistakes like packet loss whereas UDP is a raw connection that prioritzes speed over guaranteed delivery leaving error handling to the developer

- ![](<../Photos/Pasted image 20260423171009.png>)
- TCP
	- TCP uses a specific set of handshakes to ensure that both the client and server are perfectly in sync during and after data transfer
		- Three way Handshake (setup)
			- This is the hello phase client and server exchange SYN and ACK messages so they agree on sequence numbers 
			- Logical connection (state): This represents the active session. While the actual physical path of the data packets might change, TCP provides a **stateful abstraction**. It tracks every byte sent, ensuring they arrive reliably and are reassembled in the correct order.
			- Four-Way Handshake -> This is the "Goodbye" phase. Because TCP is full-duplex (both sides can talk at once), each side must independently signal that it is finished sending data (**FIN**) and wait for the other to acknowledge (**ACK**). This prevents data truncation during shutdown.
- UDP
	- **No Handshake:** UDP simply starts sending data immediately. There is no agreement on sequence numbers or "readiness."
	- **Connectionless:** There is no "session." Each packet (datagram) is treated as an independent entity with no relationship to the one before or after it.
	- **Manual Labor:** If your distributed system uses UDP but needs the data to arrive in order, you cannot rely on the protocol; you must write the code to handle sequence numbers and retransmissions yourself.

- ![](<../Photos/Pasted image 20260423171611.png>)
- We discuss the two primary ways communication breaks down in distributed systems and how different protocols can handle them
	- #### Omission Failures (lost data)
		- - **How it works (The Timer Logic):** As shown in the slide's visual, a process **transmits** data and starts a clock. If the **timer expires** before an acknowledgement is received, the protocol assumes the message was lost and triggers a **retransmit**.
    
		- **TCP's Role:** TCP handles this seamlessly. It uses sequence numbers and acknowledgements to mask these failures so the application doesn't even know a packet was dropped.
		    
		- **UDP's Role:** UDP does not have timers or acknowledgements. It only knows where to send the data. If a packet is lost, it is gone forever unless the application itself is programmed to track it.
	- #### Crash Failures (Broken Connections)
		- - **The Difference from Omission:** Unlike a lost packet, a crash is a total break in communication.
    
		- **TCP's Role:** While TCP is "reliable," it cannot fix a dead server. If the connection breaks, TCP will eventually throw a **transmit exception** or error. This alerts the application that the "logical connection" is dead.
		    
		- **UDP's Role:** Because UDP is connectionless, it won't throw an exception. The application will simply stop receiving data and must figure out on its own (through its own timeouts) that the other side has crashed.
- ![](<../Photos/Pasted image 20260423172135.png>)
- Remote Procedure Calls (RPC) are designed to make a call across the globe feel as simple as a call across your local CPU. However, while a local call usually only fails if the entire machine dies, RPC introduces "partial failure" modes where the network or one end of the connection fails while the other stays healthy.
- SO here we go into the five specific failure classes that break that local illusion
	- Unable to locate server
		- The first hurdle is discovery. Whether due to network partitions, outdated directory services, or the server process simply not running, the client is left shouting into the void before any data is even sent.
	- Request message Lost (omission Failure)
		- The client successfully sends the data, but it disappears in transit.
		- From a clients perspective this identical to a server crash as they are simply left waiting
	- Server crashed after receving request
		- This is a particularly tricky "halfway" failure. The server received the message and perhaps even started the work, but it crashed before it could finish or send the response. This creates a state of uncertainty: did the server perform the action (like a bank withdrawal) before it crashed?
	- Reply message Lost (omission failure)
		- In this scenario, the server successfully performed the operation and sent the answer back, but the network swallowed the reply.
			- **The Client's View:** "I didn't get an answer, so the work probably wasn't done. I should probably try again."
			    
			- **The Server's View:** "I did the work and replied. My job is finished."
	- Client Crashed After Sending Request
		- The server completes the work and sends a reply, but the client is no longer alive to receive it. These are often referred to as **orphans**—computations that continue to run and consume resources for a "dead" requester.

- ![](<../Photos/Pasted image 20260423174119.png>)
- Why cant the server be located
	- This isnt always as simple as a "server crash" it can be caused by several factors
		- **Discovery & Binding Issues:** The server might be physically down, or the network could be so unreliable that the location request fails.
		- **Outdated Information:** The client may be holding onto old "binding" information—trying to reach an IP address or port where the server no longer resides.
		- - **Version Mismatch:** This is a common software evolution problem. If the server’s interface has changed (e.g., adding a new parameter like `user_id` to a `withdraw` function), the **client stub** and the **server implementation** no longer match. The call fails because the expected interface simply doesn't exist anymore.
	- The most straightforward way to handle this is to notify the programmer
		- - **Higher-Level Languages:** Use **Exceptions** to catch the failure.
		- **Low-Level Languages (like C):** Might use **Signals** to indicate the call failed.
		- This creates a signficant design conflict
	- The goal of RPC is Transparency-making a remote call look like a local one
		- **The Conflict:** In a normal, non-distributed program, a developer never expects a local function to "not exist" or be "unreachable."
		- **The Exposure:** By forcing the programmer to write code that handles "Server Not Found" errors, the system **exposes the network**. This breaks the illusion of transparency and reminds the developer that the call is, in fact, remote.
	- Even with advanced tools like replication the inability to locate a server cannot be fully hidden from an application 
		- The need for error handling is the leak in the RPC abstraction that proves remote calls are different from local ones
- ![](<../Photos/Pasted image 20260423174900.png>)
- #### Retransmission Mechanism
	- The standard way to handle a lost request is conceptually simple but relies on a "guessing" game:

	- **The Timer:** When the client sends a request, it starts a local timer.
	    
	- **The Retransmission:** If no reply arrives before the timer expires, the client assumes the message was lost and sends the request again.
	    
	- **The "Unreachable" Error:** If multiple retries fail, the client may eventually conclude the server is down and report a **"Cannot locate server"** error—even if the server is actually healthy and the network is just highly congested.
- #### Duplicate Request Problem
	- A major complication occurs when the original request wasn't actually lost, but merely **delayed** in the network.

	- **The Scenario:** The client resends the request. Now, the server receives **two** identical messages.
	    
	- **The Risk:** Without a way to distinguish a retransmission from a brand-new request, the server might execute the same operation twice.
- #### Idempotency: The safe guard
	- To handle duplicates safely we categorize operations into two types
		- ###### Idempotent Operations (Safe to Retry)
			- **Definition:** Applying the operation multiple times yields the same result as applying it just once. Subsequent identical actions have no further effect.
			    
			- **Example:** Requesting the first 1024 bytes of a file. No matter how many times you ask, you get the same 1024 bytes.
		- ##### Non-Idempotent Operations (Dangerous to Retry)
			- **Definition:** These produce different results or side effects every time they are executed.
			    
			- **Example:** Transferring money between bank accounts. If a "Withdraw $50" request is executed twice, the balance is reduced by $100 instead of $50.
	- TCP handles lost packets at the network layers but it does not solve the problem of duplicate execution at the application layer -> Designers must either ensure operations are idempotent or implement duplicate detection 

- ![](<../Photos/Pasted image 20260423175504.png>)
- ## 1. The Uncertainty Problem

When a client sends a request and never receives a reply, they are stuck between two indistinguishable scenarios:

- **Scenario A: Crash after execution.** The server did the work (e.g., deducted money from an account) but died before it could say "Done."
    
- **Scenario B: Crash before execution.** The server received the message but died before it could actually perform the work.
    

From the client’s perspective, these look **exactly the same**. In both cases, the timer expires and no reply is received. This ambiguity is the primary reason why achieving "exactly-once" execution is so difficult.

## 2. Choosing Your "Execution Semantics"

To manage this uncertainty, designers choose a set of rules—known as execution semantics—to define how the system should behave when that timer runs out.

### At-Least-Once Semantics

- **The Action:** The client keeps re-sending the request until it finally gets an acknowledgement.
    
- **The Guarantee:** You are 100% sure the operation happens at least once.
    
- **The Risk:** If the original crash happened _after_ execution (Scenario A), you might end up executing the same command multiple times. This is only safe if the operation is **idempotent**.
    

### At-Most-Once Semantics

- **The Action:** The client gives up after the first failure and reports an error to the user.
    
- **The Guarantee:** You are 100% sure the operation will never happen more than once.
    
- **The Risk:** You might end up with **zero** executions. If the crash happened _before_ execution (Scenario B), the work was never done, and the client won't try again.
    

### No Guarantees

- **The Action:** The system makes no promises.
    
- **The Reality:** The client doesn't know if the work was done once, ten times, or not at all. This is rarely used in critical systems but has the lowest overhead.

![](<../Photos/Pasted image 20260423181347.png>)
This slide identifies why **Exactly-Once** semantics is the "Holy Grail" of distributed systems—it is what every developer wants, but is mathematically impossible to guarantee with 100% certainty in the presence of crashes.

The difficulty stems from the fact that a client cannot "see" inside the server to know exactly when it died relative to when it performed the work.


## 1. The Server's Timing Dilemma

The two diagrams at the top illustrate the two ways a server can "lie" to the client by crashing at the wrong time:

- **Left Diagram (Reply before Execute):** The server sends the confirmation (**REP**) to the client first, then tries to do the work. If it crashes _after_ the reply but _before_ execution, the client thinks the job is done, but the database was never updated.
    
- **Right Diagram (Execute before Reply):** The server does the work first, then tries to send the confirmation. If it crashes _after_ execution but _before_ the reply reaches the client, the client thinks the job failed and will likely **retry**, causing the work to happen twice.

- ![](<../Photos/Pasted image 20260423181732.png>)
- ## 3. How We Solve This in Practice

Since we cannot achieve **Exactly-Once** through pure communication logic, we use specific engineering techniques to _simulate_ it:

- **Idempotency:** Designing operations so that if they happen twice, the result is the same as if they happened once (e.g., "Set balance to $100" vs. "Subtract $50").
    
- **Logging & Checkpointing:** The server keeps a permanent record of what it has already finished so that after a reboot, it can tell the client, "I already did that."
    
- **Distributed Transactions:** Using complex protocols to ensure that the work and the reply happen as a single, atomic unit—either both happen, or neither does.


- ![](<../Photos/Pasted image 20260423181827.png>)
- ## 1. The Client's Uncertainty

When a reply never arrives, the client is blind to the actual cause. From their perspective, the following three events are **indistinguishable**:

1. **Request Lost:** The server never saw the message.
    
2. **Reply Lost:** The server did the work, but the answer vanished.
    
3. **Slow Server:** The server is still working and hasn't replied yet.
    

In all three cases, the client’s **timer expires**, and the default reaction is to **retransmit** the request.

## 2. Solving the Duplicate Execution Problem

If the reply was lost but the work was finished, a retransmission would normally cause the server to perform the action a second time. The lecture identifies two mechanisms to prevent this:

### Sequence Numbers

- **How it works:** The client attaches a unique, incrementing number to every request (e.g., `SEQ #1`, `SEQ #2`).
    
- **The Server's Job:** The server maintains a table for each client (`Client A`, `Client B`) tracking the last sequence number processed.
    
- **The Outcome:** If the server sees a request with a number it has already finished, it recognizes it as a **retransmission**. It **does not execute** the command again; instead, it simply resends the cached response from its history.
    

### Retransmission Flags

- **How it works:** The client marks the message header with a flag (e.g., `RT 1` for a retry, `RT 0` for initial).
    
- **The Outcome:** This explicitly tells the server, "I am sending this because I didn't get an answer." The server then knows to perform extra checks (like looking up the sequence number) before proceeding.

## 3. The Trade-off: Server State

The major drawback of these solutions is that they require the server to **maintain state**.

- **Memory Overhead:** The server must store results and sequence numbers for every client it talks to.
    
- **Management:** How long should the server keep this data? If it deletes the "History" for Client A too soon and Client A retries, the server won't realize it's a duplicate and might execute it again.

To handle lost replies, the server must become a **Stateful** entity. It can no longer just process a request and forget it; it must "remember" what it did just in case the network swallowed the confirmation.


![](<../Photos/Pasted image 20260423182246.png>)
An orphan occurs when a client crashes after sending a request but before receiving the reply. The server continues to grind away on a task that no one is listening to anymore.
### Why Orphans are Dangerous:

- **Resource Waste:** They consume CPU and memory for no reason.
    
- **Blocking:** They may hold locks on files or database records, preventing "living" processes from doing their work.
    
- **Collision:** If the client reboots and sends the same request again, the old orphan and the new request might conflict with each other.
## 2. Strategies for "Killing" Orphans

The lecture outlines four specific methods to clean up these orphaned tasks, though each has significant trade-offs:

### A. Extermination

- **The Action:** The client logs every RPC request to disk. Upon reboot, it reads the log and explicitly tells the server to "kill" those specific tasks.
    
- **The Flaw:** It is very slow (high disk overhead) and gets messy if an orphan has triggered its own sub-RPCs on other servers.
    

### B. Reincarnation

- **The Action:** Time is divided into **epochs**. When a client reboots, it broadcasts a new epoch number. Servers automatically kill any tasks belonging to an older epoch.
    
- **The Flaw:** It can kill "good" work that was still running correctly and fails if a network partition prevents the epoch broadcast from reaching the server.
    

### C. Gentle Reincarnation

- **The Action:** Like reincarnation, but the server is more polite. Before killing a task from an old epoch, the server tries to "ping" the client to see if it’s really dead.
    
- **The Flaw:** It requires extra network traffic and a mechanism to locate clients across the cluster.
    

### D. Expiration (Leasing)

- **The Action:** Each RPC is given a "lease" or a time limit. If the task isn't finished, the server must ask for an extension. If the client has crashed, it won't grant the extension, and the task expires naturally.
    
- **The Flaw:** It is difficult to pick a "perfect" timeout value—too short and tasks die prematurely; too long and resources stay locked.





