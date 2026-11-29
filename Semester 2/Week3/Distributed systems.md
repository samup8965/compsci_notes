### Video 1
- ![](<../Photos/Pasted image 20260218161150.png>)
- **The Purpose of Naming:** It is the primary mechanism used to uniquely identify and reference "entities" (like files or services) and "locations" (where those entities live) across a large network.
- Naming allows different processes running on various nodes (computers) to talk about the same thing without confusion.
- She notes that the infrastructure managing these names is a naming system and these systems are often just as complex as the distributed systems they support because they are distributed systems themselves
- We use the internet as a case study


#### Naming in Distributed systems
- ![](<../Photos/Pasted image 20260218161452.png>)
- Name resolution
	- She defines this as the specific process of translating (or "resolving") a name into the actual entity it represents. It is the bridge that allows a process to move from "having a name" to "accessing the resource."
- Necessity for Access
	- She emphasizes that name resolution is the _only_ way a process running on a node can successfully interact with or access an entity within the system.
- Implementation
	- A major point she makes is that the naming system isn't a single "phone book" on one computer. Instead, the functionality is **distributed across multiple machines**.
- Definition of an entity
	- She clarifies that an entity can be virtually any device or component connected to the networks that make up the distributed system.
- The main flow is
	- - **Identification:** A process holds a **unique name** for an entity.
    
	- **Resolution:** The **naming system** (operating across multiple machines) processes that name.
    
	- **Access:** The name is mapped to the entity, allowing the process to finally **interact** with the device or location.

- ![](<../Photos/Pasted image 20260218162132.png>)
- She identifies the Internet as the "biggest distributed system of all"
- She explains that naming is the "addressing mechanism" that allows computers to talk to one another. Without a unique identity, a device is effectively invisible to the rest of the network.
- #### Strategies for managing names
	- **Centralized:** A single authority or location manages all names.
	- **Free-for-all:** 
	- **Delegating Responsibilities:** Distributing the authority to name entities across different groups or nodes
- She also says that its difficult to ensure distinct names for millions of devices. Because of this scale, she notes that some naming approaches are inherently better than others
### Centralised
- ![](<../Photos/Pasted image 20260218162740.png>)
- How it works
	- **The Single Source of Truth:** This approach uses a **single point of contact** (a central authority or server) to manage the entire list of names.
- Advantage
	- Because there is only one "master list," the system can easily verify if a name is already in use before assigning it. It either validates a requested name or generates a unique one on demand.
	- Its also simple in there is just one list and its the most straight forwards way to ensure no two devices share an identity
- Disadvantage
	- **Scalability Issues:** Because this single entity must handle _every_ request from every device connecting to the network, it eventually becomes overwhelmed as the system grows.
	- **Single Point of Failure:** If this central authority goes offline or crashes, the entire naming process for the distributed system grinds to a halt.

### Free for all
- ![](<../Photos/Pasted image 20260218163116.png>)
- In this approach, every object or device simply **invents its own name** upon joining the network. There is no central authority to ask for permission.
- Advantage
	- Because there is no "middleman," the process is entirely decentralized. This solves the **scalability** issues mentioned in the previous approach; the system can grow indefinitely without a bottleneck.
- Disadvantage
	- While this method fixes the "single point of failure" problem, the lecturer identifies a major functional flaw:
		- - She points out that it is "easy to see" how this fails—two devices can accidentally (or intentionally) choose the exact same name.
		- In a large system with millions of devices, the mathematical probability of two devices picking the same name becomes a significant problem, leading to identity conflicts.

- ### Delegating Naming Responsibilities
	- ![](<../Photos/Pasted image 20260218163350.png>)
	- Instead of one single master list or a chaotic free-for-all, naming power is broken down and handed to smaller, manageable parts of the system.
	- Each sub-section of the system follows specific naming conventions. She gives examples like including an **organization name** or a **country name** within the device's identity to ensure order.
	- This uses the advantages of both as it uses localised centralization so each small part is organised while maintaining global distribution -> multiple systems work together
- #### Solving scalability and reliability conflict
	- Because there are many naming entities, no single machine is overwhelmed by the entire Internet's requests.
	- If one naming authority fails, the rest of the distributed system continues to function.
	- By following strict rules the system can still guarantee that names do not collide
- #### Real world
	- This is the most widely used approach and there are three specific mechanisms that use the delegation model 
		- MAC addresses - Hardware identification
		- IP addresses - Network level identification
		- Domain names - Human readable identification

- ### Mac addresses
	- ![](<../Photos/Pasted image 20260218164111.png>)
	- The MAC address is assigned to the network interface like WIFI or ethernet card not the computer as a whole
	- Since most computers have multiple cards there are more MAC addresses in the world than people or computers
		- What does this mean?
			- The identity is tied to a physical piece of hardware being the NIC not the entire computer
			- Since a computer can have a wifi card and an ethernet port thats 2 MAC addresses
	- Since its 48 bit theres enough for everyone to have multiple MAC addresses
	- Anatomy of a MAC address
		- OUI (Organizationally Unique identifier)
			- This part is assigned to the hardware vendor and its not unique to the device
		- NIC
			- This part is specific to the individual piece of hardware
	- Big clarification
		- A MAC address tells the system who the device is
		- A MAC address cannot tell the system where the device is located on the network
- ### IP addresses
	- ![](<../Photos/Pasted image 20260218165000.png>)
	- Dual purpose of an IP address
		- **Unique Identifier:** It tells the system _who_ the device is.
		- **Location Indicator:** It provides information about _where_ the device is on the network.
	- #### IPv4 -> IPv6
		- **IPv4:** These are **32-bit numbers**, typically written as four 8-bit numbers separated by dots (e.g., `192.168.1.1`). She notes there are **not enough** of these for everyone on Earth
		- **IPv6:** To solve the shortage, a new generation was created using **128-bit numbers**, providing a virtually inexhaustible supply of addresses.
	- #### How are IPs managed?
		- managed through a top-down delegated system, which is why they carry location data:
			- **IANA (Internet Assigned Numbers Authority):** The top-level authority that manages all numbers.
			- **Regional Internet Registries (RIRs):** IANA delegates blocks of addresses to five regional bodies (organized by geography).
			- **ISPs (Internet Service Providers):** These regional bodies further delegate ranges to local service providers, who finally assign them to you.
		- #### Takeaway
			- Because addresses are handed out based on **geographical regions** and specific service providers, an IP address can reveal the general physical or network location of a device.
- ### Domain names
	- ![](<../Photos/Pasted image 20260218165434.png>)
	- Domain names were created because humans struggle to remember long strings of numbers (IP addresses). They are designed to be easy to type into a browser and remember.
	- DNS is a distributed system built _on top_ of the internet. Its primary job is to create **associations** between these human-readable names and the actual IP addresses needed for communication.
	-  notes that the "handshake" where a name (like `www.bbc.co.uk`) is translated into an IP address happens behind the scenes.
	- DNS uses a complex delegation strategy that combines different types of categorization
		- **Geographical Delegation:** Some suffixes (Top-Level Domains or TLDs) indicate a specific country, such as `.uk` for the United Kingdom.
		- **Organizational Delegation:** Other suffixes describe the _nature_ of the entity rather than its location
			- .com -> for companies/commercial entities
			- .org For organizations
- ![](<../Photos/Pasted image 20260218165746.png>)
- **No Pre-Allocation:** Unlike MAC or IP addresses, which can be handed out in "batches" or blocks (by policy), DNS names cannot be assigned in advance.
- **Unpredictability:** Because domain names must make sense to humans (e.g., `google.com` or `pizza.org`), the system cannot guess what names people will want until they actually request them.
- Architecture of DNS
	- She explains that to handle the constant, real-time demand for translations, the DNS is built as a **hierarchical distributed system**:
		- It consists of a vast network of servers rather than one central computer.
		- There is a clear chain of command, with the **most authoritative servers** sitting at the top.
		-  A key feature she mentions is its reliability. If a specific DNS server fails, its responsibilities are automatically passed to a server higher up in the hierarchy. This ensures the system remains functional even during local outages.

#### HTTP Protocol
- ![](<../Photos/Pasted image 20260218173634.png>)
- We focus now on the rules that allow our named entities to actually talk to each other
- Protocol?
	- She defines a protocol as a formal set of **rules and specifications** that govern interaction.
	- It defines the vocabulary: Dictates the specific language or set of commands two objects must use to understand each other
	- It describes how communication should flow (who speaks first how to acknowledge a message)
- #### Example HTTP
	- **The Web vs. The Internet:** She clarifies that the **Web** is specifically a system of interconnected hypertext documents (multimedia, text, links).
- #### Client Server Architecture
	- **The Client (Web Browser):** Uses the HTTP "vocabulary" to request resources.
	- **The Server (Web Server):** Uses the same "vocabulary" to provide those resources.
- We also cover SMTP for email transfer

- ![](<../Photos/Pasted image 20260218174154.png>)
- **GET:** The most common command. It is used to **request** a specific resource (like a webpage or image) from a server.
- **HEAD:** Similar to GET, but it only asks for the metadata (headers) and **omits the actual content** (the body). This is useful for checking if a file exists or has changed without downloading the whole thing.
- **POST:** Used to **send data** to a server. This is typically used when you are submitting a form or uploading a file.
- **OPTIONS:** A diagnostic command used to ask the server which other commands (like GET or DELETE) it is **configured to allow**.
- **DELETE:** A straightforward command used to request the **removal** of a specific resource from the server.
- Not an exhaustive list
- These commands link to REST (Representational state transfer)
	- This is an architectual style that uses these HTTP verbs to manage data
- ![](<../Photos/Pasted image 20260218174511.png>)
- **No Memory:** When a protocol is stateless, the server does not remember if a client has visited before or what they previously requested.
- - Once a request is fulfilled, the server automatically disconnects from the client and "forgets" the interaction ever happened.
- Every request even if it comes from the same person is treated as a completely isolated event.
- Advantages of this
	- It allows the system to treat every request for content as an independent transaction that can be completed without needing context from the past.
	- It simplifies server design because the server doesn't have to manage or store massive amounts of "session" data for millions of users.
- Workarounds
	- How do websites remember us if its stateless
	- **Outside the Protocol:** She explains that any functionality where a server remembers a client (like a "Login" state or a shopping cart) is **implemented outside of HTTP**.
	- **Application-Level Logic:** These features are coded into the specific websites or applications themselves, rather than being a feature of the HTTP protocol itself.

- ### Email
	- ![](<../Photos/Pasted image 20260218174850.png>)
	- **SMTP (Simple Mail Transport Protocol):** This is the **outgoing** mail server protocol. It is used when a client (like Alice) wants to send an email out into the system.
	- **POP3 (Post Office Protocol 3):** This is the **incoming** mail server protocol. It is used when a client (like Bob) wants to "pick up" or download messages that are waiting for them.
	- #### Journey of a message
		- **Origin:** Alice uses her email client (e.g., Outlook) to send a message.
		- **Relay:** The message moves to Alice's **outgoing (SMTP) server**.
		- **Transit:** The message is transferred across the internet to **Bob's incoming server**.
		- **Delivery:** The message waits at Bob's server until he connects via **POP3** to retrieve it.
	- #### Why is email more complex than the web
		- While HTTP (the web) is about viewing copies of data, email is about the **guaranteed delivery of a single entity**:
		- **No Duplication:** An email should never be in two places at once; if it is, the system has failed and accidentally duplicated it.
		- **No Loss:** An email should never be in "zero" places; if it disappears from the sender's server before arriving at the recipient's, it is lost.
		- **The Single-Entity Rule:** The system must ensure that exactly one copy of the message exists and is moving toward its destination at all times.

- #### Email Associated Protocols
	- ![](<../Photos/Pasted image 20260218175314.png>)
	- Some differences and similarities between HTTP and SMTP
		- **Text-Based Simplicity:** Like HTTP, SMTP is **text-based**. This means the commands sent between the client and server are readable words (like `HELO` or `MAIL FROM`) rather than obscure binary code.
		- **Connection-Oriented:** Unlike the "stateless" HTTP (which disconnects after one request), SMTP is **connection-based**.
		- T**he "Open Session":** As long as the client remains connected, it can send as many requests or emails as it wants. The connection doesn't just disappear; it must be **explicitly terminated** (usually with a `QUIT` command).
		- ![](<../Photos/Pasted image 20260218175603.png>)
	- ![](<../Photos/Pasted image 20260218175629.png>)
	- Other part of the exchange

- ### Lecture
	- ![](<../Photos/Pasted image 20260218182904.png>)
	- c is false -> there is no single point of failure but if everyone can just choose their own name then the chances of collisions are very high and addressing mechanisms need to prevent this. No centralization but it is very distributed
	- ![](<../Photos/Pasted image 20260218184322.png>)
	- a is false - they use delegation
	- b is false - you can only uniquely identify the device
	- c - true 
	- d - false -> www.bbc.co.uk the .uk gves the location away
		- Not all of them .com, .org
	- ![](<../Photos/Pasted image 20260218185058.png>)
	- a -> true
	- b -> true
	- c -> true
	- d -> true


- ### Lab
	- #### What we are doing
		- You must build a **very simple messaging system** for healthcare professionals (e.g., doctors and nurses).
		- - It will use a **client/server architecture**
		- A **server is already provided**
		- A **Python module** is provided to help communicate with the server
		- You are **NOT allowed to modify the server**
		- We are designing a communication protocol
- We are creating a custom protocol designed to handle the limitations of the simple server 
- - Don’t copy-paste directly from the PDF
- Especially be careful with the `~` (tilde) character
- Type it manually in the terminal

- Mediated by a web server
	- Because the storage sits behind a web server it is accessible over the network
		- Program A can store something
		- Program B running somewhere else can retrieve it later
- Core flow
	- They give you this structure:
	1. Wait for user input
	2. Send message
	3. Wait for reply
	4. Display reply
	5. Repeat
    
- Need to watch out for deadlock
- You must design a way so that:
	- One doctor starts in “SEND mode”
	    
	- The other starts in “RECEIVE mode”

- #### The protocol design
	- SET turn
		- Controls which user is allowed to send a message.
	- SET message
		- Stores the current message being sent.
	- SET sender
		- Identifies who sent the current message.
		- Prevents users from reading their own message as a reply.
	-  GET turn
		**Purpose:** Allows a client to check whether it is their turn to send.
	- GET message
		- **Purpose:** Retrieves the latest message from the other user.
	- GET sender
		- Confirms that the message was sent by the other user.
- #### Logic
	- Ask client who they are
	- Initialise (If needed)
	- Main loop
		- Let user type message
		- Sture message and sender
		- Switch turn
	- If its not your tuen
		- Wait
		- When turn changes
		- Fetch message
		- Display it
		- Repeat