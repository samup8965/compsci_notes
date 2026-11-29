- ![](<../Photos/Pasted image 20260325160306.png>)
- The wedding planner is a distributed booking system designed to cooridinate two seperate service entities: a Hotel and a Band
	- The goal is to ensure sychronized reservations, meaning a user should not end up with a hotel room but no music (or vice versa) for their wedding date
- #### System architecture
	- Client application: The entry point for the user
	- Booking Orchestrator: The brain or intermediary. It handles the logic of talking to both services simultaneusoly 
	- External APIS: Two distinct services -> Hotel API and Band API
	- Persistence -> Each service (hotel and band) maintains its own independent database to track availability and held slots
- #### Coordination challenges
	- Atomic Bookings -> Ensuring that both hotel and the band are booked for the same slot
	- Retries: Managing communication failures with the external APIS
	- Concurrency -> Handling multiple users trying to book the same slots at once
	- Service Availability -> Ensuring the system behaves correctly even if one of the APIs is temporarily down
- #### Functional Requirements (User capabilities)
	- Application must support the following specific operations
	- ##### Status and Availability
		- - **View Held Slots:** Check which slots are currently "held" (pending or reserved) for both the hotel and the band.
    
		- **Broad Availability:** View the **first 20** available slots for both services individually.
		    
		- **Matching Availability:** View the **first 5** slots where _both_ the hotel and the band are available at the same time.
	- #### Booking and Management
		- - **Manual Booking:** Allow a user to specify and book a specific available slot.
    
		- **Automated Reservation:** A "quick-book" feature to reserve the **earliest matching slot** available.
		    
		- **Cancellations:** * Cancel a specific held slot.
		    
		    - Cancel any "unneeded" reservations (cleanup logic).
- ![](<../Photos/Pasted image 20260325161400.png>)
- Some of the technical hurdles I will face when building the orchestrator: Since you are coordinating across a network with multiple competing users, the system is designed to be unfriendly to test your error handling logic
- #### Technical challenges
	- ##### **1. Concurrency and Competition**

		- **The Problem:** You aren't the only one using the system. Your classmates' clients are also trying to book the same slots.
		    
		- **The Impact:** A slot that appears "available" when you query it might be "taken" by the time you send the reservation request.
	- ##### 2. Service Reliability - Made hard on purpose
		- He says that the hotel and Band services are configured to be difficult
			- **Service Unavailability:** They will randomly drop requests or go offline.
			- **Arbitrary Delays:** Processing times are inconsistent, meaning some requests will take much longer than others.
			- **Network Delays:** Communication overhead will cause latency between the orchestrator and the APIs.
			- **Reliability Note:** Once a server **acknowledges** a message (sends an ACK), you can assume the message is safe and won't be lost.
		- #### Message and Ordering
			- **Request Processing Order:** The services **do not** guarantee First-In-First-Out (FIFO) processing. A request sent at 10:00:01 might be processed after one sent at 10:00:05.
			- **Retry Logic:** Because responses aren't always immediate or successful, your orchestrator must implement robust retry mechanisms to handle "timeouts" or "service unavailable" errors.
	- ##### 3. Strict System Constraints
		- ![](<../Photos/Pasted image 20260325162033.png>)
	- He mentions that we will use a Service-Oriented Architecture (SOA) approach. This means that the booking Orchestrator is the central coordinator that treats the Hotel and Band as independent black-box services reached via their APIs

- ![](<../Photos/Pasted image 20260325162228.png>)
- #### Some core principles of SOA
	- #### Loosely Coupled Services
		- - **Definition:** Services are independent. They do not rely on the internal workings or state of other services to function.
    
		- **Lab Application:** The **Hotel API** and the **Band API** are separate entities. The Hotel service doesn't need to know the Band service exists, and vice versa. They each manage their own data and logic independently.
	- #### Collection of Business Functions
		- - **Definition:** Each service is built to handle a specific, discrete task or "business function."
    
		- **Lab Application:** * The **Hotel API** provides functionality specifically for room availability and booking.
    
	    - The **Band API** provides functionality specifically for musical performance slots.
	- #### Network Communication
		- - **Definition:** These services aren't part of the same codebase or memory space; they communicate over a network (often using standard protocols like HTTP).
    
		- **Lab Application:** Your Orchestrator must send requests across the network to reach these APIs, which is why you must account for the network delays and "service unavailable" errors mentioned earlier.
	- #### The role of the Orchestrator
		- The booking Orchestrator is the glue that creates a complex application out of simple services
			- Facilitation: It manages the conversation between Hotel and Band APis
			
- ![](<../Photos/Pasted image 20260325163200.png>)
- ##### **1. Loose Coupling**
	- **The Concept:** Services operate with minimal dependencies. One service doesn’t need to know the inner workings (code, database structure) of another.
	    
	- **Benefit:** You can update or maintain the **Hotel API** without needing to change anything in the **Band API**. This flexibility prevents a "domino effect" where one small change breaks the entire system.
- ##### 2. Reusability
	- - **The Concept:** Services are built as modular components that can be plugged into multiple different applications.
    
	- **Wedding Planner Example:** * The **Hotel API** could be reused for a business conference booking app.
    
    - The **Band API** could be reused for a summer music festival management system.
- ##### 3. Interoperability
	- - **The Concept:** Services can talk to each other even if they are written in different programming languages (e.g., Python vs. Java) or run on different operating systems.
    
	- **How it works:** They use **Standard Protocols**. The lecture specifically mentions:
    
	    - **HTTP/HTTPS**
	        
	    - **SOAP** (Simple Object Access Protocol)
	        
	    - **REST** (Representational State Transfer)
- ##### 4. Independent Functionality
	- - **The Concept:** Each service is a specialist. It has a "single responsibility."
    
	- **Development Impact:** This simplifies the process because developers can focus entirely on one task->like **Payment Processing** or **User Authentication**->without worrying about the rest of the application's logic.
- ![](<../Photos/Pasted image 20260325163728.png>)
- Here we talk about why SOA is the standard blueprint for modern distributed systems. We connect some high level principles to practical realities of insfrastructure like the cloud and hybrid environments
- ##### **1. Decentralization & Independent Scalability**
	- **Decentralization:** Services can be hosted anywhere—on-premises, in the cloud, or a hybrid of both. This matches the nature of distributed systems where nodes are spread across different machines.
	    
	    
	- _Example:_ If there is a surge in wedding bookings, you scale the **Hotel API** horizontally (Add more servers instead of making one server bigger) to handle the load without wasting resources on the **Band API**.
- #### Service independence

- - ** Distributed systems often involve different teams using different tools.
    
	- **Language Independence:** One service can be in **Java** while another is in **Python**. As long as they both use a standard protocol (like **HTTP/REST**), they can interact seamlessly.**
- #### Interoperability

- #### Fault tolerance and Reliability

	- - - **Isolation:** Because services are independent, a failure in one doesn't necessarily cause a "cascading failure" across the whole system.
    
	- _Example:_ If a **Payment Service** goes down, the **Inventory Management** service can still allow users to browse products, keeping the system partially functional rather than totally offline.

- #### Agility and Flexibility
	
	- - **Modular Upgrades:** You can replace or upgrade a single service (e.g., swapping an old Band database for a newer one) without rewriting the Orchestrator or the Hotel service.
    
	- **Growth:** As the system evolves, new services can be "plugged in" with minimal rework of existing components.
- #### Communication over Network
	- The "glue" of these systems is the use of standardized communication. The professor identifies four key standards that allow geographic and network transparency:
	
	- **HTTP / HTTPS**
	    
	- **SOAP**
	    
	- **REST**
- #### Orchestration and Integration
	- In a distributed environment, individual services are simple. Complexity arises from how they work together.

	- **Orchestration:** A central coordinator (like your **Booking Orchestrator**) manages the "workflow." It ensures that independent services collaborate to achieve a single business goal (e.g., a complete wedding booking).
- ![](<../Photos/Pasted image 20260325164728.png>)
- We look a the theoretical components of SOA to the specific implementation of your wedding planner. We look at what is needed for your project and what exists in larger, enterprise grade systems
- ##### Services (Self-Contained Units)
	- Application: The Hotel API and the Band API are our primary services
	- Role: They are like our black boxes that manage their own logic. You dont see their code only their outputs
- #### Service Contracts
	- In SOA, a contract defines how to talk to a service without knowing its internal code
		- REST API -> This is the contract for the lab and they are defined by API documentation
	- Specifics: The contract tells your Orchestrator
		- Endpoints - The URLS you hit
		- Methods -> Using Get to view slots or POST to make a booking
		- Data format -> Usually JSON or XML (defining the structure of the request and response)
- #### Message and Communication
	- - **Protocol:** You are using **REST over HTTP**.
    
	- **Comparison:** The slide mentions **SOAP** and **ESB (Enterprise Service Bus)**.
    
    - **REST** is preferred here because it is "lightweight."
        
    - **ESB** is a complex routing layer used in massive corporations, but for this lab, your Orchestrator talks _directly_ to the APIs.
- #### Service Registry and API Gateway (Not using this)
	- - **Service Registry (UDDI):** A "phone book" where a system looks up where a service is located. In your lab, you already have the API addresses, so no discovery registry is needed.
    
	- **API Gateway:** A central entry point that handles security and routing.
	    
	    - _Note:_ While a gateway _could_ aggregate responses from the Hotel and Band into one, your **Orchestrator** is doing that work directly via RESTful calls.
- ![](<../Photos/Pasted image 20260326100721.png>)
- Now we look at how this architecture compares to other popular ones
	- ![](<../Photos/Pasted image 20260326101045.png>)
	- #### Monolithic (Traditional approach)
		- A monolith is a single, unified unit where the UI, business logic and data access are all bundled together
			- Initial Benefit: They are usually easier to build and deploy at the very beginning of a project
			- The drawbacks
				- Scalability: You cannot scale just one part. If the Hotel booking logic is under heavy load, you have to duplicate the entire application across more servers, wasting resources on the components that are not busy
				- Flexibility: Everything is tightly coupled. A change in how the Band database works could accidentally break the hotel booking logic because they share the same codebase
				- Deployment: Even a tiny bug fix requires taking down and redeploying the entire application, increasing risk and downtime
		- #### SOA (The wedding planner approach)
			- SOA breaks the single unit into smaller independent services like HOTEL API and BAND API that communicate over a network
				- **Selective Scalability:** If 1,000 people are checking hotels but only 10 are booking bands, you only need to add more "Hotel" resources.
				- Agility: You can add a third service like a payment API without touching the existing hotel or band code. Can simply plug it in
				- Independent maintenance: You can update the Bands API internal logic on a tuesday without the Hotel API ever knowing 
- ![](<../Photos/Pasted image 20260326102338.png>)
- The main distinction is that microservices take the principles of SOA to an extreme, granular level
	- ##### Granularity
		- SOA: Services can be relatively large and handle multiple related business functions (Travel service that handles flights, cars and insurance)
		- Microservices are small and narrowly defined. Each service does exactly one thing 
	- #### Autonomy
		- SOA: Services are independent but often share a database or rely on a shared state
		- MicroServices: Each service is totally independent and typically has its own private database. They do not share state with others
	- ##### Communication Protocols
		- SOA: Often uses heavyweight and complex protocols like SOAP and may rely on a centra Service Bus to route messages
		- Microservices: Use lighweight protocols like REST or gRPC. They are usually deployed in Docker containers and managed by tools like Kubernetes
	- #### Comparison in Use cases
		- ![](<../Photos/Pasted image 20260326103238.png>)
- ![](<../Photos/Pasted image 20260326103337.png>)
- #### Core concept: Event and Handlers
	- EDA: Services communicate by emitting and listening for events (a change in state)
	- Workflow: A service performs an action and broadcasts that an event has happened (Booking confirmed). Other services like a Payment or Notification service "listen" for that specific event and react automatically
- #### Communication style
	- ![](<../Photos/Pasted image 20260326103908.png>)
- #### Application and Use cases
	- EDA is ideal for: High volumes of real time data where speed is critical and waiting for a response would cause bottlenecks
		- Example: Sensor data processing (IoT), real time notifications or logging systems
	- SOA is ideal for: Business-critical tasks that require structured, reliable and direct communication between services
- #### Why SOA wins for wedding planner
	- The lab requires structured orchestration between the hotel and band
	- Each task is business critical and needs a direct confirmation you can just broadcast a booking and hope the band hears it, you need to know its done

- ![](<../Photos/Pasted image 20260326104315.png>)
	- ![](<../Photos/Pasted image 20260326104602.png>)

- ![](<../Photos/Pasted image 20260326104641.png>)
- We look in more detail the internal structure of the booking Orchestrator
- #### Core implementation Services
	- Hotel Service
		- - **Role:** Manages the logic for room slots.
    
		- **Capabilities:** Users interact with this via its REST API to check availability, make reservations, or cancel bookings.
		    
		- **Independence:** It operates on its own database, isolated from the band logic.
	- Band service
		- - **Role:** Manages the musical performance slots.
    
		- **Capabilities:** Similar to the Hotel Service, it provides availability info and reservation controls via a REST API.
	- Booking Orchestrator - Main Task
		- - **Role:** The "Central Nervous System" of the distributed system.
    
		- **Function:** It acts as the intermediary. It must talk to both APIs to ensure the wedding event is booked as a single, coordinated package.
- #### Couple of main files
	- - **`api.ini`**: This is likely a configuration file. It probably stores the **endpoints** (URLs) and perhaps authentication keys for the Hotel and Band APIs so they aren't hard-coded into your script.
    
	- **`reservationapi.py`**: This appears to be the core logic module. It likely contains the functions that perform the `GET` and `POST` requests to the external services.
	    
	- **`exceptions.py`**: A critical component for a distributed system. Since services can fail or time out, this file will define how your application handles specific errors (e.g., `ServiceUnavailableError` or `SlotTakenError`).
- ![](<../Photos/Pasted image 20260326105203.png>)
	- Here we go into how to keep the wedding planner application fast and responsive despite the unfriendliness of the network delays, arbitrary processing times
	- #### Some key performance Considerations
		- #### Latency
			- The time delay between a request being sent and a response being received. In a distributed wedding system, this is compounded by the fact you are calling tow external services
			- The problem: High latency leads to a poor user experience, especially during high demand wedding seasons
		- ##### Some ways to go about it
			- Caching (Reducing redundant work)
				- **Concept:** Storing frequently accessed data (like available slots) in local memory temporarily.
				- Application in the lab: Instead of calling the Hotel API every single time a user refreshes the view slots
			- Asynchronous Communication (Parallelism)
				- Concurrency over Sequentialism
					- ![](<../Photos/Pasted image 20260326113035.png>)
- ## Replica Management Video 1
	- #### Introduction
		- Replica management is the strategy of copying the same content across multiple machines to make a system faster
		- Some core purposes
			- - **Performance:** Placing data closer to users reduces latency.
			- **Availability:** If one server fails, others can take over, preventing downtime.
			- **Scalability:** Distributing the load across multiple replicas prevents a single server from being overwhelmed.
		- Fundamental Design challenges
			- This is not a magic fix it introduces a set of difficult architectual questions that must be balanced against real world constraints like cost, legal requirements and user access patterns Some questions to ask include
				- What content should be replicated?
				- Where should the replicas be placed?
				- How should replicas be managed over time?
			- We look at server placement 
			- Then content placement
    

	- #### Aims
		- ![](<../Photos/Pasted image 20260326113450.png>)
	- ![](<../Photos/Pasted image 20260326114027.png>)
	- We move now to server placement which focuses on the where of replication he frames like an optimization problem where you have potential locations but you pick the best ones based on specific goals
	- #### Criteria for finding Optimal Server Locations
		- #### **Proximity to Users**
			- **The Goal:** Reduce the physical and network distance between the data and the person requesting it.
			    
			- **Metric:** This is often measured in **Latency** (milliseconds) rather than just miles/kilometers. A server in a different country might be "closer" in terms of high-speed fiber than a local server on a congested network.
		- ##### **Network Structure**
			- **The Goal:** Place replicas at strategic "junctions" or "hubs" in the network (like an Internet Exchange Point).
			- **Benefit:** This ensures that the data doesn't have to jump through too many "hops" (routers) to reach various groups of users.
	- ![](<../Photos/Pasted image 20260326122148.png>)
	- Some more technical optimization factors
	- #### Network topology
		- - **Goal:** Minimize the "hops" data takes to travel.
		- **Logic:** The physical structure of the network (how routers and cables are connected) dictates bandwidth and latency. Placing a server at a major exchange point is usually better than a "leaf" node.
	- #### User distribution
		- - **Goal:** Reduce access delays for the highest concentration of users.
		- **Logic:** If 80% of your traffic comes from London, the "best" technical location is in or near London, regardless of where the main server is.
	- #### Fault Tolerance
		- - **Goal:** Regional resilience.
		- **Logic:** You must spread replicas across different geographic locations or power grids. This ensures that a localized disaster (like a flood or a massive power outage in one city) doesn't take down the entire distributed system.
	- #### Load balancing
		- - **Goal:** Avoid "Hot Spots."
		- **Logic:** Even if a location is perfect for latency, you shouldn't put all your data there if it will overwhelm the local network capacity. Spreading load prevents bottlenecks.
- #### Non-Technical And Strategic Constraints
	- Technical perfection hits real world laws like
		- **Financial Cost:** Electricity, cooling, and bandwidth prices vary by country. A technically "optimal" spot might be too expensive to maintain.
		- **Legal & Compliance (e.g., GDPR):** Laws may strictly forbid you from storing a user's data outside of their specific country or region, regardless of which server is "faster."
		- **SLAs (Service Level Agreements):** Contractual obligations to customers regarding uptime and speed often dictate that you _must_ have a replica in a certain region to guarantee a specific response time.
	- There is a heuristic reality where its not just finding the best spot but balancing all the things above
- ![](<../Photos/Pasted image 20260326123246.png>)
- We formalise the problem into key metrics and researchers break down the best location into two formal categories
	- Cost related: Financial investment, energy consumption, maintenance
	- Network-Related Criteria
		- - **Latency:** Time for data to travel.
		- **Bandwidth:** Data flow capacity.
		- **Distance:** Physical or network-logical separation.
		- **Hop Count:** The number of intermediate routers/nodes between the server and the user.
	- Many models were based off this and divided into the categories in the second slide - some optimise on different things based on the list above and mix and match
- #### QoS-Aware (Quality of Service)
	- Focus: Optimizing based on network metrics like throughput and latency
	- Bound Qos: A subset that looks for a guarantee like the bandwidth must never drop below X Mbps
	- Reality Check: These are computationally difficult (NP-hard) problems. Because measuring exact latency to a client you do not control is impossible researchers use heuristics rather than perfect math
- #### Consistency Aware
	- **Focus:** The cost and strategy of keeping data synchronized.
	- Update strategies -> Should updates be instant, periodic, or delayed. Does the replica check the source of truth or just ask its neighbour
	- Constraint -> to build a good model here you need to know exactly how often users read vs update data. In the real world, these patterns are highly unpredictable
- #### Energy Aware
	- - **Focus:** Minimizing power consumption.
	- **The "Idle" Problem:** A server with no active clients still burns electricity.
	- **Strategy:** Placing replicas on nodes that support smart power modes (sleep/wake) or shifting workloads based on where the "sun is up" (and clients are active).
- #### Other
	- - **Financial Negotiation:** The cost of "peering" or renting space in different network provider data centers.
	- **Connectivity:** How well a specific part of the ISP's network talks to the rest of the world.    
	- **Multi-Parameter Optimization:** Trying to balance all of the above (e.g., "Find the cheapest location that still gives me $< 50$ms latency").

- ![](<../Photos/Pasted image 20260326124806.png>)
- primary technical drivers
	- The idea technical scenario focuses strictly on speed and proximity
		- - **Network Speed:** Placing servers at high-speed backbone intersections.
		- **User Proximity:** Geographic alignment with where the most traffic originates.
- But there are real world constraints which we touched on and these are non-negotiable factors that override technical perfection
	- - **Cost:** Some locations are simply too expensive for the budget.
	- **Legal/GDPR:** You may be legally barred from placing a replica in a certain country, even if it has the best network infrastructure.
	- **SLAs:** Contractual uptime and latency promises made to customers.
- #### Optimization reality
	- Finding the perfect 5 or 10 locations is a mathematically hard problem distributed systems rely on heuristics
		- **The "Good Enough" Rule:** Instead of a perfect formula, engineers use shortcuts and approximations to find a viable solution.
- Which then brings us onto the specialized placement models but they all hit the same data quality wall
	- - **QoS-Aware:** Hard to measure exact latency/bandwidth.
	- **Consistency-Aware:** Hard to predict future read/write patterns.
	- **Energy-Aware:** Hard to know server power states across a global network.
- #### Conclusion
	- The takeaway is pragmatism over precision 
	- These models are a guide, not a formula so the goal is not mathematical perfection but just finding the best possible comprimise
- ![](<../Photos/Pasted image 20260326125449.png>)
- Now we address the what and how of managing data once the server locations have been established
- #### Concept of No one size fits old
	- A single replication strategy is rarely effective because different data has different needs such as
		- - **Access Patterns:** Some data is read millions of times but never changed.
		- **Update Frequencies:** Some data changes every second (like stock prices).   
		- **Availability Requirements:** Some data is "nice to have," while other data is mission-critical.
- #### Three types of Replicas
	- Distributed systems use a tiered approach and each type serves a specific purpose
		- #### Permanent Replicas
			- The foundation -> These are the stable, long term copies of data
			- Purpose -> They provide the baseline availability and are usually maintained by the system admins
		- #### Server-Initiated Replicas
			- - **The "Adapters":** These are created dynamically by the servers themselves.
			- **Purpose:** They adapt to changing demand. If a server in Europe notices a sudden spike in traffic for a specific file, it might "push" a replica to a server in Asia to handle the load locally.
		- #### Client-Initiated Replicas (Caches)
			- These are created by the client or a proxy near the client
			- **Purpose:** To bring data as close to the user as possible (literally on their machine or local network). This is commonly known as **caching**.
- Now we go into more detail of each

- ![](<../Photos/Pasted image 20260326130255.png>)
- #### Core characteristics
	- - **Longevity:** They are established for the long term to provide baseline availability.
	- **Static Nature:** They do not frequently change location or configuration; they represent the "official" infrastructure.
	- **Management:** They are typically overseen by **System Administrators** or **Service Providers**.
	- There are two ways these permanent replicas are distributed
		- ##### Cluster based Distribution
			- **The Setup:** Replicas are kept within a **single data center** on a limited number of servers.
			- The Goal -> Internal reliability and high performance for a specific region
			- Mechanisms -> It relies on load balancing to distribute incoming client requests some techniques mentioned are
				- - **Round Robin:** Cycling through servers one by one.
				- **Least Connections:** Sending traffic to the server currently handling the fewest tasks.
				- **Weighted Distribution:** Sending more traffic to more powerful servers.
		- #### Mirroring
			- Complete copies of the data/website are placed on **geographically distributed** servers (Mirror Sites).
			- The goal here is global accessibility and reduced latency
			- He shows an example on the slide showing **Official CD Mirrors for Ubuntu**, where 453 mirrors are registered globally (e.g., Argentina, Armenia) to ensure users don't have to download large files from across the world.
			- Users will then choose a mirror based on proximity or the current server load to ensure the fastest download
- ![](<../Photos/Pasted image 20260326130919.png>)
- Unlike permanent replicas, which are set by admins, server intiated replicas are created by the system itself based on monitoring
	- - **Automation:** The system constantly tracks **access patterns**.
	- **Triggers:** New copies are spawned in response to:
	    - Sudden traffic increases from a **new geographic region**.
	    - Temporary **spikes in demand** (e.g., a viral video or news event). 
	    - General shifts in how users are interacting with the data.
	- #### Life Cycle: Temporary and Elastic
		- - **Duration:** These are often **temporary**.
		- **Cleanup:** Once the demand subsides (the traffic spike ends), the system automatically removes these replicas to save on storage and synchronization costs.
		- ##### Summary
			- ![](<../Photos/Pasted image 20260326131548.png>)
- ![](<../Photos/Pasted image 20260326131607.png>)
- #### Concept of client Caching
	- - **Definition:** Local storage facilities (on the client's machine or a nearby proxy) that temporarily store data the user has recently requested.
    
	- **The "Cache Hit":** When a user needs data and it is found in the local cache, it is called a **Cache Hit**. This is the ideal scenario because it eliminates the need to cross the network entirely.
	    
	- **Centralized Cache Servers:** As shown in your slide's diagram, multiple clients can share a single **Cache Server**. This reduces redundant requests from different users in the same network (e.g., an office or dorm) and lowers overall network traffic.
- #### Challenge with this
	- The biggest risk in client side replication is that the data on the original server might change while the client is still looking at the old version. To manage this systems use cache eviction and Validation strategies
	- #### Eviction policies
		- When cache is full the system must decide what to throw away to make room for new data
			- - **Least Recently Used (LRU):** Discards the items that haven't been accessed for the longest time.
    
			- **Least Frequently Used (LFU):** Discards the items that are requested the fewest number of times.
	- #### Freshness mechanisms (Deciding if its still good)
		- **Time-Based Expiration:** Data is given a "TTL" (Time To Live). After a set period (e.g., 5 minutes), the data is automatically marked as invalid.
		- **Validation Mechanisms:** The client sends a small request to the server to ask, "Has this data changed since $X$ time?" If not, the server sends a tiny "Not Modified" response, and the client continues using the cache.
- ![](<../Photos/Pasted image 20260326132219.png>)
- Here we see a clear hierarchy of the content replication and placement strategy. Its not about picking one method but about combining all three to balance the conflicting goals of performance, availability, and consistency.
- #### Picture to summarise
	- ![](<../Photos/Pasted image 20260326132549.png>)

- # Video 2 - Content Distribution
	- ##### Introduction
		- Once replicas are placed, two fundamental questions must be addressed
			- Update management -> How do we keep the replicas up to date
			- Object consistency -> When replicating full objects with methods and internal state rather than simple values, how do we ensure consistency across the entire system
		- We look at content distribution and the mechanisms used to manage the consistency of replicated objects

	- #### Aims
		- ![](<../Photos/Pasted image 20260326143113.png>)
	- ![](<../Photos/Pasted image 20260326143037.png>)
	- In this first area we focuss on the efficient and reliable delivery of data from producers to consumers. Three key design choices shape how distributed systems handle this
		- State versus Operations
			- Deciding whether a system should share complete data snapshots or only the specific actions that modify the data.
		- Push versus pull protocols
			- Deciding if senders should proactively distribute updates (Push) or if receivers should request them (Pull).
		- Unicast versus Multicast
			- Deciding if updates should be sent point-to-point (Unicast) or delivered to multiple recipients simultaneously (Multicast).
		- We look at these in turn
- ![](<../Photos/Pasted image 20260326150028.png>)
- There are three main approaches to managing updates and ensuring consistency
	- 1. Send notification
		- - **Mechanism:** Sends a small notification to other replicas when an update occurs, informing them that data has changed. It can specify exactly which part of the data store needs synchronization.
		- **Action:** Upon receipt, the replica fetches the data from the primary source or another replica.
		- **Advantages:** Reduces network traffic; replicas control when they synchronize.
		- **Disadvantages:** Potential for temporary inconsistencies during the delay between notification and update; adds logic complexity for fetching/integrating data.
		- **Best Use Case:** When the **read-to-write ratio is small** (many updates relative to few reads).
	- 2. Transfer Data
		- - **Mechanism:** Directly transfers the updated data from the source to all other replicas
		- **Advantages:** Minimizes inconsistencies; simplifies update handling as data is delivered directly.
		- **Disadvantages:** Consumes significant bandwidth for large data sets; complexity increases as the number of replicas grows.
		- **Mitigation:** Multiple updates can be aggregated into a single message to improve efficiency
	- 3. Propagate Update (Active Replication)
		- - **Mechanism:** Propagates the update **operation itself** (e.g., insert, delete, or update commands) rather than the data. Each replica executes the operation locally.
		- **Advantages:** More efficient than transferring entire data sets since only operation details are sent.
		- **Disadvantages:** Challenging to ensure all replicas execute the operation correctly; higher processing power required at each replica; failure to apply correctly leads to inconsistencies.
- ![](<../Photos/Pasted image 20260326150508.png>)
- #### Push-Based (Server-Based)
	- - **Mechanism:** Updates are sent from the primary server to all replicas or caches as soon as they occur.
    
	- **Consistency:** Useful for **strong consistency** since replicas are updated immediately.
	    
	- **State at Server:** The server must maintain a registry (list) of all client replicas and caches. It operates in a **stateful mode**.
	    
	- **Scalability Challenge:** Managing millions of client caches can be a significant management burden. The server is a critical point of failure.
	    
	- **Response Time:** If the actual data is pushed, the client has it **immediately**. If only an invalidation notice is pushed, the client must fetch the data on the next request.
- #### Pull-Based (Client-Based)
	- - **Mechanism:** Replicas or caches request updates when they detect data might be stale.
    
	- **Consistency:** Generally leads to **weaker consistency** guarantees.
	    
	- **State at Server:** None. The server does not need to track which clients have which data.
	    
	- **Network Traffic:** Reduces unnecessary traffic by only sending data when requested.
	    
	- **Validation:** Clients periodically send requests to the server (polling) or request updates when data is time-sensitive (TTL).
	    
	- **Response Time:** Always includes the time it takes to make the request, transfer the data, and receive the response.
- ![](<../Photos/Pasted image 20260326150958.png>)
- #### Core Mechanism of Leases
	- **The Contract:** The server agrees to push updates to the client automatically for a specific time period.
	- **Lease Active:** The client receives updates with zero additional response time, similar to a pure push system.
	- **Lease Expired:** The server stops pushing updates. The client must then either
		- Poll the server to check if cached data is valid.
		- Pull the latest updates.
		- Request a lease renewal.
	- Short leases are used for frequently changing data; long leases are used for static data
	- #### Lease duration strategies
		- ![](<../Photos/Pasted image 20260326151352.png>)
- ![](<../Photos/Pasted image 20260326151430.png>)
- This design choice involves how updates are communicated across the network
- #### Unicasting
	- - **Mechanism:** Sends an update individually to each target recipient. One message is sent per receiver.
    
	- **Example:** To update ten servers, ten separate messages are sent.
	    
	- **Best Use Case:** Works well in **pull-based scenarios** where only one server or client requests an update at a time.
	    
	- **Advantage:** Direct point-to-point messaging minimizes unnecessary communication overhead for single requests.
- #### Multicasting
	- - **Mechanism:** Delivers a single message to multiple recipients simultaneously.
    
	- **Efficiency:** Reduces bandwidth usage by avoiding the need to send multiple copies of the same message.
	    
	- **Best Use Case:** Particularly well-suited to **push-based strategies** where a server proactively sends updates to many servers at once.
	    
	- **Mechanism details:** The server addresses a single message to a **multicast group**, and the network infrastructure distributes it to all members.
	- #### Implementation factors
		- - **Infrastructure:** Efficiency depends on the network's ability to handle multicast routing.
	    
		- **Complexity:** Requires additional setup, such as managing multicast groups.
		    
		- **Trade-off:** The complexity overhead is justified when updates must be regularly delivered to many servers at once at scale.
- #### Summary for content distribution
	- ![](<../Photos/Pasted image 20260326151800.png>)
	- Our overall aim is to ensure efficentm consistent and scalable data delivery while minimzing overhead, latency and system complexity
	- Quick summary of them all
		- State, operations, and notifications
			- - **Focus:** Determines **what** is actually transmitted during an update.
			- **Trade-off:** Network efficiency vs. consistency and processing overhead.
		- Push vs. Pull protocols
			- - **Focus:** Determines **who** initiates the updates.
			- **Trade-off:** Consistency and responsiveness vs. scalability.
			- **Hybrid Approach:** The **Lease** strategy offers a practical middle ground, combining the strengths of both.
		- Unicast vs multicast
			- - **Focus:** Determines **how** updates are delivered across the network.
			- **Application:** * **Unicast:** Best for on-demand, pull-based scenarios.
			    - **Multicast:** Offers efficiency gains when pushing updates to many recipients simultaneously
- ![](<../Photos/Pasted image 20260326152208.png>)
- Synchronizing objects is significantly more difficult that synchronizing simple values or records for several reasons
	- Internal state: Objects contain their own internal state which must remain consistent across all replicas
	- Method invocations: Unlike simple data, objects have methods. The system must ensure these invocations are handled in a controlled and orderly way
	- Concurrent use: Multiple users might attempt to interat witht he objects methods and state simultaneously
	- Locking limitations -> You cant just lock a value here but you must manage the consistency of the entire object structure

- ![](<../Photos/Pasted image 20260326152608.png>)
- #### Standard approach with records
	- - **Standard Approach:** Shared data across replicas is managed using **explicit locks**.
	- **Mechanism:** A process must acquire a specific lock before it can access or modify the data, ensuring only one process has access at a time.
	- **Granularity:** In simple shared data, this typically involves locking a **single record or value**.
- #### Complexity of Locking Objects
	- Applying entry consistency to objects is more difficult for several reasons:

		- **Encapsulation:** An object contains multiple pieces of data and methods. This may require **fine-grained locks** on individual attributes within the object rather than just one global lock.
		    
		- **Internal State Consistency:** When locking an object, the **entire internal state** must be verified as consistent across all replicas before access is granted.
		    
		- **Beyond the "Lock Bit":** The professor emphasizes that it is not as simple as checking a single lock bit; the system must ensure the object's complex structure is synchronized across the network.

- ![](<../Photos/Pasted image 20260326152910.png>)
- #### Serialization
	- - **Definition:** Ensuring that methods of an object execute one after another, with **no concurrent execution** on a single object.
    
	- **Mechanism:** When one method starts, no other method can run until the first finishes.
	    
	- **Implementation:** This is achieved through the use of **local locks**.
- #### Consistent ordering
	- - **Definition:** Ensuring that all replicas in the distributed system process method invocations in the **exactly the same sequence**.
    
	- **The Challenge:** This is more difficult than serialization. Without a consistent order, the internal state of the objects across different nodes will eventually diverge, a phenomenon known as **"state drift."**
	    
	- **Limitation:** The professor notes that **local locks alone cannot solve this issue**; a more advanced mechanism is required to synchronize the order of operations across the network.
- ![](<../Photos/Pasted image 20260326153131.png>)
- ![](<../Photos/Pasted image 20260326153227.png>)
- ## **The Two-Step Design Process**

	- The professor explains that designing replicated objects involves two distinct phases:
		1. **Single Object Design:** First, a single object is designed with internal state management. **Local locks** are used to protect it against concurrent access, ensuring internal consistency.
		2. **Replication:** Once the single object is stable, it is replicated across multiple nodes.
    

#### **The Role of Middleware**

Replication introduces the challenge of network delays, where requests may arrive at different replicas in a different order. To solve this:

- **Total Ordering:** The **Middleware** is responsible for ensuring the total ordering of requests across all nodes.
    
- **Deterministic Scheduling:** The service **thread scheduler** maintains this order during processing.
    
- **Concurrency:** This setup allows requests for different objects to be processed concurrently, while ensuring that invocations on the same object always follow the correct sequence.
- ![](<../Photos/Pasted image 20260326153539.png>)
- #### Summary
	- Moving from simple data to replicated objects significantly changes the rules of distributed systems:

	- **Objects vs. Values:** An object is a collection of behaviors and state. You cannot simply lock a variable; you must protect the **entire internal state** and all associated methods consistently across all replicas.
	    
	- **The Two Pillars of Consistency:**
	    
	    1. **Local Locks:** Provide **serialization** at each individual replica.
	        
	    2. **Middleware:** Enforces **total ordering** across the entire network.
	        
	    
	    - _Note:_ Without both, replicas will eventually diverge.
	        
	- **Efficiency and Coordination:** Following the work of Basile et al., the goal is to minimize communication overhead. Synchronization should only be forced when threads are actually **competing for the same resource**, balancing strict consistency with high performance.
- #### Some final takeaways
	- ![](<../Photos/Pasted image 20260326153800.png>)
