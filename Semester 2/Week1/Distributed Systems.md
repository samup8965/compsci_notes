- ![](<../Photos/Pasted image 20260206131701.png>)
- Nothing to note extra here
- Computers that are generally dispersed are said to form a distributed system
- ![](<../Photos/Pasted image 20260206132037.png>)
- We use it without even knowing then she reads of the slide nothing extra needed
- ![](<../Photos/Pasted image 20260206132216.png>)
- Resource sharing
	- - Multiple people can work on the **same document simultaneously**
	- Examples: Google Docs, Overleaf (for LaTeX documents)
	- Without distributed systems, only one person could edit at a time
- Connecting Customers and Suppliers
	- - Businesses can connect with customers online
	- E-commerce, online banking, ordering systems
	- Transactions happen over the internet (the network)
	- You can buy things, do banking, order food without physically going somewhere
- Performance
	- - **1 computer:** Task takes 60 minutes
	- **100 computers:** Each does 1/100 of the work → Task takes **~0.6 minutes** (less than 1 minute!)

		**The benefit:** By splitting work across many computers, you get results **much faster**!
- Scalability
	- - Originally: 1 task, 100 computers, 0.6 minutes ✓
	- **Workload increases 10×:** Now have 10 tasks to do
	    - Solution: Use **1,000 computers** (10× more) → still takes 0.6 minutes!
	- **Workload decreases again:** Back to 1 task
	    - Solution: Go back to **100 computers** → saves money!

		**The benefit:** You can **scale up** (add computers) when busy and **scale down** (remove computers) when quiet
- Reliability and Availability
	- **The scenario:**
		- You're using 100 computers
		- Computers **fail sometimes** (hardware breaks, crashes happen)
		- If some of your 100 computers fail, your task might not finish
	- **The solution:**
		- Add **redundancy**: Use extra computers as backups
		- If you expect some computers to fail, add 100% more (so 200 total)
		- Even when half fail, you still have 100 working → task still completes in 0.6 minutes!

	- **The benefit:** The system keeps working even when individual computers fail!
- ![](<../Photos/Pasted image 20260206132920.png>)
- She summarises the things I have gone through up top

- #### What is a distributed System
	- This is a very good definition to go back to 
	- "A distributed system is a collection of autonomous computing elements that appears to its users as a single coherent system"
	- Where 
		- A computing element or a node can either be a hardware device or a software process
			- Node can be anything from high performance mainframe computer to a small device in a sensor network. Also nodes can be interconnected in any way
		- In a single coherent system users believe they are dealing with a single system
			- For this to be possible the autonomous nodes need to collaborate 
				- The way in which these nodes collaborate is established represents the most fundamental property that distinguishes between different distributed systems
			- *Each node is autonomous and so each node will have its own notion of time*
- #### Characteristics of Distributed systems
	- Its good to be able to list the main characteristics of distributed system so we can distinguish them from other systems especially centralized ones
	- ![](<../Photos/Pasted image 20260206133711.png>)
	- Distributed systems can be from a few to millions of computers
	- The way the nodes are interconnected is it wired or wireless or both
	- The way in in which node membership is handled so being is it open group (anyone can join) or closed group (with some sort of permission)
	- We note that nodes can act independently from one another but they cannot ignore one another otherwise the whole idea falls apart
	- Nodes will be programmed to achieve common goals and the way they do this is through exchanging messages
	- Distribution transparency is something we cover more later
- #### More characteristics
	- ![](<../Photos/Pasted image 20260206134220.png>)
	- More than one application running
	- No shared state
		- No single global clock that all programs can agree to follow
	- Failures occur and we may not know or be told about them
- #### More characteristics
	- ![](<../Photos/Pasted image 20260206144711.png>)
	- **Communication takes time** - Sending data between nodes can be slower than processing it locally, making network delays a major bottleneck
	- **Variable data exchange rates** - You never know exactly when data will arrive or how long transmission will take (uncertainty is inherent
	- **Asynchronous processing** - Different components work at different speeds with misaligned timelines, creating coordination challenges
	- When components need immediate information but face these delays and uncertainties, how do you design systems that still work reliably
- #### Fallacies about Distributed Systems
	- ![](<../Photos/Pasted image 20260206145146.png>)
	- **The network is reliable** ❌ (it's not—packets get lost, connections drop)
	- **The network is secure** ❌ (it's vulnerable to attacks and eavesdropping)
	- **The network is homogeneous** ❌ (different hardware, protocols, and operating systems exist)
	- **Topology doesn't change** ❌ (network structure changes as nodes join/leave)
	- **Latency is zero** ❌ (data transmission takes measurable time)
	- **Bandwidth is infinite** ❌ (network capacity is limited)
	- **Transport cost is zero** ❌ (sending data has real costs—time, money, resources)
	- **There is one administrator** ❌ (multiple admins manage different parts)
	- Why does this matter?
		- Ignoring these realities during design creates unnecessarily complex systems that fail in production and require extensive patching. The key is to **design for network dispersion from the start**
	- Talk about each fallacy one at a time
- #### Network is reliable
	- ![](<../Photos/Pasted image 20260206145818.png>)
	- **Why networks are NOT reliable:**

		**1. Changing topology**

		- Network structure varies over time, even within the same distributed system
		- Connections between nodes aren't static

		**2. Heterogeneous resources**

		- Different hardware and software from various vendors
		- Deployed and managed by different people/organizations
		- No standardization across the system

		**3. Unreliable software**

		- Retry mechanisms (for undelivered messages)
		- Acknowledgment systems (confirming receipt)
		- Message integrity verification All these are complex and prone to failure

		**4. Hardware failures**

		- Power outages affect any component
		- Multiple network switches exist between client and server
		- **Any single switch can fail**, breaking the connection

		**5. Multi-organizational complexity**

		- You have a "network of networks"
		- Each segment managed by different administrators with local scope
		- No unified control or standards

		**Bottom line:** Any sufficiently complex network that's actually useful involves too many points of failure across different organizations to be truly reliable. Plan for failures, don't assume reliability
- #### Network is Secure
	- ![](<../Photos/Pasted image 20260206150218.png>)
	- **Implications for developers:**

		1. **Build security in from day one**
		    - Security can't be an afterthought
		    - Must be part of initial design
		2. **Access restrictions are necessary**
		    - You may not be able to access certain networked resources
		    - Different user accounts have different privilege levels
		    - Security measures will limit what your application can do
	
		**Key takeaway:** Assume the network is hostile. Design with authentication, authorization, encryption, and access controls built in from the start, not bolted on later.


- #### Network is Homogeneous
	- ![](<../Photos/Pasted image 20260206150402.png>)
	- **Reality:** Homogeneous (uniform, same-kind) networks are the **exception, not the rule**.

		**Simple example:** Even a home network might connect:
		
		- A Linux PC
		- A Windows PC
		- Already not homogeneous!

		**Implications:**
		
		**Interoperability is essential** - different systems must communicate despite differences.
		
		**Solution: Standard technologies**
		
		1. **XML (not xHTML)** - A markup language that:
		    - Combines text with metadata about that text
		    - Facilitates data sharing across different systems
		    - **Drawback:** Verbose and heavyweight
		2. **JSON** - Now the preferred choice:
		    - Lighter weight than XML
		    - Easier to parse
		    - Widely used for node-to-node communication in distributed systems
		
		**Key takeaway:** Don't assume all components run the same OS, use the same protocols, or speak the same language. Design for interoperability using standard data formats like JSON or XML

- #### Fallacy 4
	- ![](<../Photos/Pasted image 20260206150558.png>)
	- **Reality:** Topology only stays static in the lab. In the real world, it's **constantly changing**.

		**Examples of changes:**
		- Servers added/removed frequently
		- Clients (laptops, mobile devices) connect/disconnect
		- Wireless ad-hoc networks form and dissolve constantly

		**Implications:**
		❌ **Don't hardcode specific endpoints or routes** - they'll break when topology changes
		✅ **Abstract away from physical structure** using:
		
		**DNS names instead of IP addresses**
		
		**What is DNS?**
		
		- **Domain Name System** - a naming system for network resources
		- Assigns human-readable names to computers, services, and other resources
		- Maps names to IP addresses behind the scenes
		
		**Example:**
		
		- ❌ Hardcode: `192.168.1.100` (breaks if IP changes)
		- ✅ Use DNS: `api.example.com` (stays valid even if underlying IP changes)
		
		**Key takeaway:** Use logical names (DNS) rather than physical addresses (IPs) so your system adapts automatically when the network topology change
- #### Fallacy 5 Latency is 0
	- ![](<../Photos/Pasted image 20260206151405.png>)
	- **What is latency?** Network latency = the time it takes for data to travel from one point to another

	**Physical reality:**
	
	- Latency is **never zero**
	- Minimum round-trip time between two points on Earth is determined by the **speed of light**
	- Even light has a measurable travel time
	
	**Implications:**
	
	Even on a **local area network (LAN)**, latency exists and matters.
	
	**Design principles:**
	
	1. **Minimize network calls** - Make as few round trips as possible
	2. **Batch data transmission** - Send as much data as you can in each call (rather than many small calls)
	
	**Example:**
	
	- ❌ Bad: 100 calls sending 1 item each = 100× latency penalty
	- ✅ Good: 1 call sending 100 items = 1× latency penalty

- ![](<../Photos/Pasted image 20260206151545.png>)
- **What is bandwidth?** A measure of **how much data can be transferred** over a period of time (measured in bits per second)

	**Reality check:**
	
	- ✅ Bandwidth has been growing constantly
	- ❌ BUT the amount of data we're sending (videos, photos, messages) is growing even faster
	- Result: Still hitting bandwidth limits
	
	**What is throughput?** A measure of **how much data successfully arrives** at its destination within a timeframe (packets per second that arrive successfully)
	
	**The problem:** When bandwidth is saturated, **packet loss** occurs—data gets dropped intentionally to avoid network congestion
	
	**Strategies to improve throughput:**
	
	1. **Use larger packet sizes** - Reduces overhead, improves efficiency
	2. **Data compression** - Send less data for the same information
	3. **Simulate production environment** - Test realistic loads during design/implementation to estimate actual bandwidth needs

- ![](<../Photos/Pasted image 20260206152010.png>)
- **Reality:** Moving data across the network has **real costs** in both time and money.

	**Time costs:**
	
	Moving from **application layer to transport layer** (in the TCP/IP model) takes measurable time.
	
	**Marshalling is required:**
	
	- **What is marshalling?** Transforming an object from memory representation into a format suitable for transmission over the wire
	- This serialization process takes time
	- Examples: Converting objects to JSON, XML, binary formats
	
	**Money costs:**
	
	Setting up and running the network infrastructure costs real money:
	
	- Leasing bandwidth
	- Hardware (routers, switches, cables)
	- Maintenance and administration
	- Cloud data transfer fees
	
	**Questions to consider:**
	
	- Have we leased enough bandwidth for our needs?
	- What are our ongoing network operation costs?
	- Can we justify the expense?
	
	**Key takeaway:** Network transport isn't free. Account for serialization overhead, bandwidth costs, and infrastructure expenses when designing distributed systems. These costs add up quickly at scale

- #### Fallacy 8: There is One Administrator
	- ![](<../Photos/Pasted image 20260206152202.png>)
	- **Reality:** Except for small LANs, networks have **multiple administrators** with varying expertise levels.

		**Problems this creates:**
		
		**1. Difficult troubleshooting**
		
		- When failures occur: "Is it their problem or ours?"
		- Hard to locate root causes across organizational boundaries
		- Different teams point fingers at each other
		
		**2. Coordination challenges**
		
		- Upgrades are complex: "Will the new MySQL version work with our Ruby on Rails setup?"
		- Different teams upgrade on different schedules
		- Compatibility issues arise unexpectedly
		
		**3. The human factor**
		
		- Different skill levels and priorities
		- Communication breakdowns between teams
		- No unified vision or control
- ![](<../Photos/Pasted image 20260206152552.png>)
- To simplify distributed application development, systems use a **separate software layer** (called **middleware**) that sits between:

- The various operating systems (below)
- The applications (above)
	
	**What middleware provides:**
	
	**1. Uniform interface** - Same interface across all heterogeneous systems
	
	**2. Key facilities:**
	
	- **Communication** - Easy message passing between nodes
	- **Security services** - Authentication, authorization, encryption
	- **Transaction management** - Coordinating multi-step operations
	- **Failure recovery** - Handling crashes and restoring state
	- **Web services composition** - Gluing existing programs together to create new applications
	
	**What is web services composition?** Building new applications by combining and connecting existing programs/services (like assembling LEGO blocks)
	
	**Why this matters:** Middleware **abstracts away** the complexity of dealing with the 8 fallacies, providing a consistent development environment regardless of underlying heterogeneity.
	
	**Note:** This is just an introduction—distributed system architectures and middleware will be covered in detail later in the course.
	
	**Key takeaway:** Middleware hides network complexity and provides standard services, making it easier to build robust distributed applications.

- ![](<../Photos/Pasted image 20260206152827.png>)
- **8 Types of Transparency:**

1. **Access transparency** - Hides differences in data representation and access methods (local vs. remote access looks the same)
2. **Location transparency** - Hides where objects are physically located (users don't need to know)
3. **Relocation transparency** - Hides that objects can be moved to different locations while in use
4. **Migration transparency** - Hides that objects may move between locations
5. **Replication transparency** - Hides that multiple copies of objects exist across nodes
6. **Concurrency transparency** - Hides that multiple independent users are sharing the same object simultaneously
7. **Failure transparency** - Hides failures and recovery of objects (system appears continuously available)
	. Good distributed systems make complexity invisible. Users interact with the system as if it were local and always available, unaware of the underlying network, failures, replication, and concurrent access happening behind the scenes.


- #### Lecture Stuff
	- 50% mark is exam
	- 50% coursework - Quizzes, Lab exercises
		- Writing a small client for a distributed system
		- Every little quiz is a preparation for the big quiz
	- She has recieved feedback from students that the slides can be quite heavy
		- Students tend to leave to book one day before the exam
		- So she puts as much as she can to avoid late revision problem
	- Books give full information thats why they are important
- ![](<../Photos/Pasted image 20260206163908.png>)
- initial guess is a,b,c - correct
- Then she goes through some of the slides that are already in the videos
- ![](<../Photos/Pasted image 20260206165753.png>)
- again a,b,c and d is false

- ![](<../Photos/Pasted image 20260206170502.png>)
- d is true?
	- **TRUE** ✓ - This aligns with the characteristics discussed: different components process at different rates (asynchrony), variable network latency, and different hardware capabilities mean execution times will vary even for identical tasks.