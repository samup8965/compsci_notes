![](<../Photos/Pasted image 20260319143819.png>)
- ##### What is REST
	- - REST stands for Representational State Transfer
	- It is an architectural style most commonly used to build web applications
	- These can be interactive applications or automated background processes
	- The key is that some form of client-server communication is taking place
- #### Stateless Communication
	- Rest communication is effectively stateless this means that the server does not track client state
	- The client must use server responses to build and track its own model of application state
	- Example
		- The browsers back button -> it is the browser that remembers the order of links you followed not the web server
- #### REST and the WEB
	- Rest is the underlying architecture of the world wide web and it predates REST by some years
	- REST is a superset of what the web provides
		- The web is not the internet it is just a subset of it
- #### How clients operate
	- Clients can operate without knowing anything about the server they are talking to or resources it hosts
	- However the key constraint is that the server and client must agree on the media must agree on the media used for communication
	- On the web that media is mainly HTML
	- Hence why any browser can visit any website without needed prior knowledge of it
- If something confirms to REST principles its called resftul

- ![](<../Photos/Pasted image 20260319144828.png>)
- Vast majority of RESTFUL systems are implemented over HTTP and eventhough its not limited to it. It is the most commonly used transport right now
	- Other protocol REST has been implemented is Constrained application protocol
- #### HTTP verbs
	- - We manipulate resources using standard HTTP verbs: **POST, GET, PUT, DELETE**
	- A **resource** is simply an object in the system — this could be a document, image, piece of text, or anything really
	- These HTTP verbs map directly to **CRUD** operations:
	    - **POST** → Create
	    - **GET** → Read
	    - **PUT** → Update
	    - **DELETE** → Delete
- #### Idempotoncy
	- - Some HTTP verbs are **idempotent** — meaning applying them multiple times produces the **same result** as applying them once
	- For example, sending DELETE to a resource multiple times will only actually delete it once — it won't cause errors or unexpected changes on repeat
	- GET, PUT and DELETE are all idempotent and are considered **free from side effects**
- #### Self descriptive Responses
	- - Server responses must be **self-descriptive** and link to other resources where needed
	- This is necessary because, remember, the server does **not** store state for the client
	- The responses themselves must contain enough information for the client to build its own picture of the application's state
	- This concept is known as **HATEOAS -> Hypermedia As The Engine Of Application State**
	- In simple terms: the server's responses are what **drive and guide** the state of the application on the client side

- ![](<../Photos/Pasted image 20260319150010.png>)
- Resources like documents images and videos are identified by persistent identifiers
- On the web those identifiers are called URIs - Uniform Resource identifiers
- A URI is essentially a stable consistent address for a resource and it does not change
- #### Representations
	- The way a resource is represented when retrieved should be based on the request, not the name of the resource itself
		- To control this we use accept headers in the request which tell the server what format the client wants like (HTML, JSON, XML)
		- Remember that both client and server must agree on a representation but the server does not need to support every possible format 
		- Most web browser request documents in HTML, JPEG or PNG format
- #### Maintaining State
	- The state of an object is stored on the server, but its then displayed in a particular representation depending on the what the client asks for
- ![](<../Photos/Pasted image 20260319150716.png>)
	- #### Embedding Relationships between resources
		- The relationship between resources should be embedded directly within the resource itself
		- On the web this is done using the anchor tag which is just a hyperlink
		-  This means you should be able to navigate an entire website just by starting at the homepage and **following links** -> you don't need prior knowledge of the site's structure
		- This is exactly what **HATEOAS (Hypermedia As The Engine Of Application State)** refers to -> the links embedded in responses guide where you can go next
	- #### Resource Representations and Lifetime
		- - Representations can also describe **how they can be used** and **how long they are valid for**
		- This is what makes the web fast -> or slow, if it is not used well
		- The key idea is: you should only fetch a resource again if it is **out of date**
		- Example: a Facebook news feed probably doesn't update every second, maybe every minute -> so there is no need to re-fetch it constantly
	- #### HTTP Cache-Control Headers
		- - **HTTP Cache-Control headers** are used to tell the browser when to re-fetch a resource
		- For example, you can instruct the browser to only re-fetch a page if **more than a minute has passed** since the last fetch -> even if the user keeps hitting refresh
		- This helps websites **control and reduce traffic** significantly
		- However, there is an important caveat -> these cache directives **can be completely ignored by the client**, so they are not guaranteed to be followed
- ![](<../Photos/Pasted image 20260319151317.png>)
- This week's new requirements for EventLite focus on providing a **JSON API** for various parts of the application
	- - As with most things in Spring, a lot of the heavy lifting is **done for you automatically**
	- If you are already using the **@Entity** annotation and **CrudRepository** in your project (which you should be at this point), Spring can:
	    - Automatically **serve your data in JSON format** without much extra configuration
	    - Automatically **provide links where needed**, in line with HATEOAS principles

- #### Reading 1 - Representational State Transfer From fielding
	- Rest is formed as a set of constraints applied to elements within an architecture
	- By applying these constrains, specific desired properties like scalability or performance are induced in the system
	- #### Design Methodology (How)
		- - **Additive (Bottom-up):** Starting with a blank slate and adding components until needs are met.
		- **Constraint-based (Top-down):** Starting with the system as a whole and incrementally applying **constraints** to differentiate the design space.
			- REST was developed using the second process - restrains and understanding context rather than just adding features
		- #### Null Style
			- - **The Starting Point:** In the derivation of REST, the "Null style" is the baseline.
    
			- **Definition:** A system with **no constraints** and no distinguished boundaries between components.
			- We now move to some of the constraints added
		- #### 5.1.2 Client-Server
			- - **Core Principle:** **Separation of Concerns**.
    
			- **How it works:** It separates the **User Interface** concerns (Client) from the **Data Storage** concerns (Server).
			    
			- **Benefits (The "Why"):**
			    
			    - **Portability:** The UI can be moved across different platforms (mobile, web, desktop) without changing the data logic.
			        
			    - **Scalability:** Simplifying the server makes it easier to handle more requests.
			        
			    - **Independent Evolution:** Most importantly for the Web, it allows the client and server to be updated or replaced without breaking each other.
		- #### 5.1.3 Stateless
			- - **Definition:** Communication must be **stateless**. Every single request from a client to a server must contain **all information necessary** to understand that request.
    
			- **Key Rule:** The server cannot use any "context" or "session state" stored on its end. All session state is kept entirely on the **client**.
			    
			- **The Pros (The "Trade-offs"):**
			    
			    - **Visibility:** Monitoring systems can understand a request by looking at it in isolation.
			        
			    - **Reliability:** It is easier to recover from partial failures (if a server crashes, no "session" is lost).
			        
			    - **Scalability:** The server doesn't have to waste memory storing state between requests and can free up resources immediately.
			        
			- **The Cons (The "Drawbacks"):**
			    
			    - **Decreased Performance:** Can increase network overhead because repetitive data must be sent in every request.
			        
			    - **Reduced Control:** Since the client manages the state, the server has less control over consistent application behaviour across different client versions.
		- #### 5.1.4 Cache
			- #### Cache Constraint
				- - **Definition:** Data within a response must be labelled (implicitly or explicitly) as **cacheable** or **non-cacheable**.
    
				- **Mechanism:** If a response is cacheable, the client is granted the right to reuse that data for later, equivalent requests.
				    
				- **Primary Goal:** To improve **network efficiency** by reducing the need for repeated data transfers.
				- ![](<../Photos/Pasted image 20260319153755.png>)
	- #### Stuff on the "Old web"
		- Initially, the Web was very simple. It was designed primarily to share **static documents** (like basic text files).

		- **The Setup:** It used a "Client-Cache-Stateless-Server" model.
		    
		- **The Problem:** There were no "universal rules" for how different systems should talk to each other. Consistency only existed because everyone used the same code library from CERN (**libwww**). If you didn't use that specific library, things might break.
		    
		
		##### **2. The Shift to "Dynamic" Content**
		
		- As the Web grew, people wanted it to do more than just show text files. They started adding:
		
		- **Dynamic Responses:** Content created on the fly (like search results or scripts).
		    
		- **Intermediaries:** New layers like **proxies** and **shared caches** (where data is stored in the "middle" of the network, not just on your computer).
		    
		
		##### **3. The Need for REST**
		
		- The text explains that developers "exceeded the early design." The old way of doing things wasn't reliable enough for this new, complex Web.
		
		- **The Key takeaway:** They needed a way to extend the Web's protocols so that all these new features (proxies, dynamic scripts, etc.) could communicate **reliably**.
		    
		- **The Result:** This led to the creation of the additional "constraints" that define the **modern REST architecture** we use today.
	- #### 5.1.5 Uniform Interface
		- The uniform interface forces all components to use the same language to interact
		- #### Generality
			- We apply a general interface so using GET POST PUT DELETE for everything
		- ##### Decouplimg
			- This means that the what is seperated from the how so the actual code on the server are separated from the services they provide
				- So they can evolve independently without breaking the connection
		- #### Tradeoff: Efficiency vs Standardization
			- - **The Problem:** A uniform interface is **less efficient** than a specialized one. Because information is transferred in a "standardized form," it isn't optimized for a specific application's unique needs.
    
			- **The Context:** REST is optimized for **large-grain hypermedia transfer** (the Web). It is _not_ optimal for other types of architectural interactions that might need custom, high-speed interfaces.
		- #### Four Sub-Constraints
			- To achieve Uniform interface, REST relies on four specific rules
				- **Identification of resources:** (e.g., using URIs).
				- **Manipulation of resources through representations:** (e.g., using JSON or HTML to change a resource).
				- **Self-descriptive messages:** (The message contains enough info to tell the receiver how to process it, like a Content-Type header).
				- **Hypermedia as the engine of application state (HATEOAS):** (The client navigates the "state" of the app via links provided by the server).
			- ##### Summary
				- The Uniform Interface makes the Web **visible** and **evolvable** at a massive scale, but it sacrifices the **raw speed/efficiency** that a custom-built, non-standard interface might have.
	- #### 5.1.6 Layered System
		- Key message here is about hierarchy and limited visibility between the components of a network
		- #### Core rule: Restricted Knowledge
			- - An architecture is composed of hierarchical layers.
    
			- **The Constraint:** Each component cannot "see" beyond the immediate layer with which it is interacting.
			    
			- **Example:** A client doesn't know (and shouldn't care) if it is connected directly to the end server, or to an intermediary like a proxy or load balancer.
		- #### Why use Layers (The benefits)
			- - **Encapsulation:** You can hide "legacy" (old) services behind a modern interface.
    
			- **Scalability:** You can use intermediaries for **load balancing**—distributing traffic across multiple servers and processors.
			    
			- **Security:** Layers allow you to enforce security policies (like firewalls) at the boundaries of an organization.
			    
			- **Complexity Management:** It places a bound on overall system complexity by focusing on one layer at a time ("substrate independence").
		- #### Trade offs
			- - **Disadvantage:** Adding layers adds **overhead and latency** (it takes longer for data to travel through multiple "stops").
    
			- **The Offset:** This performance hit can be cancelled out by using **shared caching** at the intermediary layers. If a proxy has the data you need, it can give it to you much faster than the origin server could.
	- #### Code on Demand
		- This constraint is optional while the others are mandatory
		- This constraint allows a server to temporarily extend or customize the functionality of a client 
		- #### How it works
			- - The server sends executable code (like **scripts** or **applets**) to the client.
    
			- The client downloads and executes this code locally.
			    
			- **Modern Example:** A web browser downloading JavaScript to run a complex interactive map or a form validation script.
		- #### Benefits
			- - **Reduced Pre-implementation:** The client (browser) doesn't need to have every possible feature pre-installed. It only downloads what it needs, when it needs it.
    
			- **Extensibility:** It's easy to add new features to the system after it has already been deployed.
			    
			- **Client Simplification:** The client stays "light" because the server provides the logic on the fly.
		- #### Trade off Visibility
			- - **The Problem:** When a server sends "code" instead of "data," the **visibility** of the interaction is reduced.
    
			- **Why?** Intermediaries (like firewalls or proxies) can easily read a JSON data file, but it is much harder for them to understand or verify what a custom piece of executable code is going to do once it runs on the client.
		- #### Why is it optional
			- - This is a key exam point. REST is designed to work across multiple organizational boundaries.
    
			- **The Conflict:** One organization might want to use Java applets for better features, but another organization’s firewall might block them for security.
			    
			- **The Solution:** By making it optional, the architecture stays flexible. It supports the behavior in the general case but understands it may be disabled in certain contexts (like high-security environments).
	- ![](<../Photos/Pasted image 20260319160813.png>)
	- All the principles derived starting from NULL
- ## REST Architectural Elements
	- REST is an abstraction so it does not care about the specific code or protocol syntax it just cares about the roles components play and how they interact with data
	- #### 5.2.1 Data Elements
		- #### How rest REST moves information compared to other systems
			- - **The Key Challenge:** In a distributed system, you have to move information from where it is **stored** to where it will be **used** (usually by a human reader).
			- **The REST Approach:** Instead of moving the "processor" (the code) to the data, REST moves a **representation** of the data to the processor.
		- #### Three Options for moving Data
			- We highlight three ways a designer can handle data transfer and REST is a hybrid of these
				- #### Option 1
					- **Render on Server (Option 1):** Send a "fixed-format image" (like a finished screenshot).
	
					- _Pro:_ Client stays simple. _Con:_ Heavy load on server; limits what the client can do.
				- #### Option 2
					- **Encapsulate with Engine (Option 2):** Send the data wrapped in its own "mini-app" or rendering engine.

					- _Pro:_ High specialization. _Con:_ Massive data transfer; client is limited to that specific engine.
				- #### Option 3
					- **Send Raw Data + Metadata (Option 3):** Send the raw data and tell the client what type it is so the client can choose how to show it.

					- _Pro:_ Server stays simple and scalable. _Con:_ Both sides must understand the same data types.
				- #### What does REST do?
					- REST uses a standardized interface to send a representation of a resource. It chooses the format dynamically on what the client can handle
					- You never grab the actual file on the server you grab a representation like a JSON version or an HTML version
				- ![](<../Photos/Pasted image 20260319162135.png>)
	- ### 5.2.1.2 Representations
		- #### Anatomy of a Representation
			- - **Data:** The actual bytes being sent (e.g., the text of an article).
    
			- **Metadata:** Information describing the data (e.g., "this is a PDF file").
			    
			- **Control Data:** Information defining the _purpose_ of the message (e.g., "cache this for 10 minutes" or "this is a request to DELETE").
		- #### Media Types and Content Negotiation
			- - **Media Type:** The data format (e.g., `application/json`, `text/html`).
    
			- **Content Negotiation:** If a resource has multiple representations (e.g., a report available as both a PDF and a JSON file), the client and server "negotiate" to pick the best one for that specific message.
		- #### Performance and Incremental Rendering
			- This is a high-value exam point regarding "User-Perceived Performance":

			- **Latency Impact:** Any data that must be received before the user sees _anything_ adds to latency.
			    
			- **Incremental Rendering:** A well-designed media type (like HTML) allows the browser to start displaying the top of the page while the rest of the file is still being downloaded.
			    
			- **Contrast:** A format that requires the _entire_ file to be received before it can even start rendering (like a very large, complex image or table with dynamic dimensions) results in much worse user-perceived performance, even if the network speed is identical.
	- ### 5.2.2 Connectors
		- Talks about how connectors actually talk to each other. Connectors provide an abstract interface for communication. They hide the how so that you can swap out a client or server
		- #### Five Connector types
			- ![](<../Photos/Pasted image 20260319163330.png>)
		- #### Why Statelessness matters for Connectors
			- The text reiterates that all REST interactions are **stateless**. This accomplishes four specific functions:

			1. **Scalability:** Connectors don't have to "remember" previous requests, saving physical memory.
			    
			2. **Parallelism:** Requests can be processed at the same time without needing to know the "order" of events.
			    
			3. **Visibility:** Intermediaries can look at a single request in isolation and understand it.
			    
			4. **Caching:** All information needed to decide if a response can be reused is right there in the request.
		- #### Invocation vs Data Streams
			- Unlike traditional programming where you wait for a function to finish (batch processing), REST connectors can handle **data streams**.

			- **Key Benefit:** Processing can start _before_ the entire file or parameter is fully downloaded. This avoids the "lag" of waiting for large data transfers to complete before showing anything to the user.
		- #### **Caching: Private vs. Shared**
			- **Private Cache:** Usually implemented within the client's own space (e.g., your personal browser cache).
			    
			- **Shared Cache:** Used by multiple clients (e.g., a company's intranet cache or an ISP).
			    
			    - **Pro:** Protects servers from "flash crowds" (sudden spikes in traffic).
			        
			    - **Con:** Higher risk of "stale" data (showing an old version of a page).
			        
			- **Rule of Thumb:** By default, "GET" (retrieval) requests are cacheable; others (like POST/DELETE) are not. Authentication or specific "Control Data" headers can override these defaults.
		- #### Resolvers and Tunnels**
			- **Resolvers:** Add a layer of **indirection**. By using a name (URL) instead of a hard IP address, a resource can move to a different server without the user's link breaking.
			    
			- **Tunnels:** Used when a component (like a Proxy) needs to stop looking at the data and just "pass it through" blindly. This is common when using **encrypted connections (HTTPS/TLS)** where a proxy can't read the content anyway.
	- #### 5.2.3 Components
		- Components are the actual software actors that use the connectors we discussed
		- ![](<../Photos/Pasted image 20260319164432.png>)
		- #### Some key distinctions
			- - **User Agent vs. Origin Server:** The User Agent starts the conversation; the Origin Server is the definitive source for the resource and hides all the messy implementation details behind its interface.
    
			- **Proxy vs. Gateway:** This is a classic exam question.
			    
			    - **Proxy:** The client _chooses_ to use it.
			        
			    - **Gateway (Reverse Proxy):** The client doesn't necessarily know it's there; the network or the server forces the connection through it.
			        
			- **Intermediaries:** Both proxies and gateways act as _both_ a client and a server. They receive a request (acting as a server) and then forward it (acting as a client).
		- #### Key takeaway
			- In a typical REST interaction, a **User Agent** (Browser) might talk to a **Proxy** (Local Filter), which talks to a **Gateway** (Load Balancer), which finally talks to the **Origin Server** (Database/App). Because of the **Uniform Interface**, each piece only needs to know how to talk to the "next" layer.
- ## Rest Architectural Views
	- #### Process View
		- The process view is used to show the **path of data** as it flows through the system. However, in real-world systems, this can become "obscured by details" because of the sheer number of components involved.
	- #### Pipe and Filter Style
		- **Dynamic Connection:** Components are connected on the fly based on the specific request.
		- **Stream Transducers (Filters):** Because REST uses bidirectional streams where each direction is independent, intermediaries can act as "filters" to transform or process data as it passes through without changing the core interface.
	- #### Why REST Scales
		- In an "Internet-scale" architecture, it is impossible for any one component to know the entire map (topology) of the network. REST solves this through:

		- **Statelessness:** Since every request is independent, a component only needs to know about the _immediate_ next step in the chain.
		    
		- **Dynamic Roles:** A component can act as an **origin server** for one request and an **intermediary** for another, depending on the target.
		    
		- **Scope of Awareness:** Connectors only need to be aware of each other during the actual communication.
	- #### Review of induced properties
		- The text summarizes how specific constraints create the "feel" of the modern Web:

		- **Client-Server:** Simplifies implementation and increases the scalability of "pure" server components.
		    
		- **Layered System:** Allows the introduction of proxies, gateways, and firewalls without breaking the interface.
		    
		- **Self-Descriptive Messages:** This is the "magic" that enables intermediate processing. Because the message tells the intermediary what it is (media type) and if it can be saved (cacheability), the intermediary can do its job effectively.
- ## Connector View
	- section focuses on the **Connector View**, specifically how the **Generic Interface** allows different types of systems to talk to each other through a single, standardized "language."
	- Client connectors don't just blindly send data; they **examine the Resource Identifier (URL)** to make decisions:

	- **Selective Routing:** A client can see a specific URL and decide to send that request through a specific **Proxy** (e.g., a filter for local resources).
	    
	- **Security/Filtering:** A client can be configured to **reject** certain identifiers entirely based on the URL.
	- ## **The Big Trade-off: Generality vs. Specialized Features**

		To keep the Web simple and scalable, REST makes a specific sacrifice:
		
		- **The Sacrifice:** You lose the "fancy" features of specialized protocols (like the stateful feedback of WAIS).
		    
		- **The Gain:** You get a **single, generic interface**. This makes it possible to access thousands of different services through one single **Proxy** or browser.
		    
		- **The "Escape Hatch":** If an application absolutely needs a feature REST can't provide, it runs it as a **separate system in parallel** (e.g., how a browser launches a separate app for `telnet:` or `mailto:` links).
- ### Data View
	- #### Nature of REST Messages
		- - **Control vs. Content:** * **Small/Medium-grain messages** are used for "control" (the instructions).
    
	    - **Large-grain messages** do the "bulk" of the work by carrying a **complete resource representation**.
	        
		- **Most Frequent Semantic:** The **GET** method (retrieving a representation), which is highly cacheable.
	- #### WHere does state live?
		- REST concentrates **all control state into the representations** received by the client.
		- - **Server Side:** The server does _not_ need to know the client's history or what they did 5 minutes ago.
    
		- **Client Side:** The "Application State" is defined by the user agent's pending requests, active data streams, and the representations it has already received.
		    
		- **Steady-State:** An application is in a "steady-state" when there are no outstanding requests (e.g., a fully loaded web page).
	- #### Optimising Performance
		- - **User-Perceived Performance:** This is the time between clicking a link and seeing usable info on the next page.
    
		- **The "Network" Rule:** The most efficient request is the one that **never uses the network** (a cache hit). Even with lookup overhead, caching significantly reduces average latency.
		    
		- **"Respond First, Think Later":** REST interaction is better when the server sends the most likely representation immediately rather than wasting time "negotiating" capabilities first.
	- #### Beyond Browsers
		- The style is not limited to humans using browsers. Because of the **Generic Interface**, the "User Agent" could be:

			- **Automated Robots:** For indexing (like Google Search).
			    
			- **Personal Agents:** Looking for specific data.
			    
			- **Maintenance Spiders:** Checking for broken links.

- #### Notes for lab this week
	- #### Overview
		- Modify the JSON output of the /api/events endpoint so that each event includes a link to its venue, rather than just returning event data in isolation
			- Currently when we hit the endpoint the events have no reference/link to their associated venue in the JSOn response
	- #### Jayway JSON path syntax
		- A way to naviagte JSON files theres a gitbuh for it here
			- [GitHub - json-path/JsonPath: Java JsonPath implementation · GitHub](https://github.com/json-path/JsonPath)
				- ``.andExpect(jsonPath("$._embedded.events[0]._links.venue.href", not(empty())));`
				- For example here we are doing
					- - `$` — root of the document
					- `._embedded.events[0]` — first event in the list
					- `._links.venue.href` — the venue link's href field
					- `not(empty())` — asserts it actually has a value
	- #### Getting it to pass
		- #### What is EventModelAssembler?
			- Up to now we have been comfortable with the Request -> controller -> service -> Repository -> Database and then the controller returns a view which is a thymeleaf template
			- Whats different with REST
				- We have no Thymeleaf template instead JSON is the view so now the question becomes who is responsible for shaping the JSON
				- Thats where the EventModelAssembler comes in. Its like the JSON view builder so now we need the assembler to shape the data before we can return it
		- #### What we are doing in currently
			- Spring can automatically generate JSON for your objects but for events we have chosen to build it ourselves using the eventmodel assembler which gives us more control over what the JSON looks like
			- - In `EventsControllerApi`, there's an `EventModelAssembler` marked with `@Autowired`
			- The assembler has a `toModel()` method — this is what converts a single Event object into JSON
			- Currently, `toModel()` isn't called directly — instead `toCollectionModel()` is called on a _list_ of events, which internally calls `toModel()` on each one, then wraps them all together
		- #### To pass the test
			- The test only checks that venue.href is not empty it does not care it its the correct venue URL yet so in TDD fashion they tell us to do the simplest possible thing to make the test pass
				- Instead of immediately building the proper venue link, you just add any non empty link with the relation name venue for now
		- ![](<../Photos/Pasted image 20260319205137.png>)
		- We pass EventsControllerApi.class and then spring says 
			- Let me look at that class... it has `@RequestMapping("/api/events")` on it... so the base URL must be `/api/events`
			- Spring reads your own annotations to figure out the URL for you. So if you ever change @RequestMapping("/api/events") ot something else, the link updates automatically
		- withRel
			- Rel" is short for **relation** — it's just the _name/label_ you give the link so the consumer of the API knows what it represents. You're saying:
			- So the API response clearly communicates what each link is for rather than just being a list of unamed URLS.
	- #### The second TDD test
		- Now we should test that the link says the right thing.

- #### Acceptance tests for this week
	- The developer bit
		- Imagine you are a developer building a separate app like a university website and you want to pull in EventLite data. You do not want to hardocde URLS because those might change
			- Instead you want to hit the 
				- - Hit `/api` — the homepage
				- See a link to `/api/events`
				- Follow that to get all events
				- Each event has a link to its venue
				- Follow that to get venue details
			- We want valid JSON - no malformed responses
			- Media type of application/json so their code knows what format to expect
			- Links to all resoruces - so they can navigate without hardcoding the URLS
	- The other two
		- What these have in common is that they want to plug eventlite from the outside so they have their own websites or apps and want eventlite to feed them live data. Thats the whole point of building a REST API
		- Event organiser
			- Suppose the event organiser has their own website they want to be able to run the request
				- GET /api/events/5
				- Then get
					- { "name": "Jazz at the Deaf Institute", "date": "2026-04-15", "time": "19:30", "_links": { "self": { "href": "http://localhost:8080/api/events/5" }, "venue": { "href": "http://localhost:8080/api/events/5/venue" } } } `` 
					- As an example
	- #### Venue owner
		- Similar to events but they want to hit
			- GET /api/venues/3
				-  Get something like
					- ![](<../Photos/Pasted image 20260319213023.png>)
				- Then follow nextevents but really from the venue owner perspective they only care about the endpoint with nextevents in it
	- ![](<../Photos/Pasted image 20260319213406.png>)
- #### My issue
	- So I am making the Homecontroller API and here are some of my notes for it I use the events controller API as a reference point and using similar notation
		- Homecontroller API does not need to fetch anything from the database it does not need to create JSON from objects hence we do not need an assembler
		- All this API is doing is returning json with links to other sections of the website so it looks like this
			- ![](<../Photos/Pasted image 20260321183619.png>)
		- #### Representational Model
			- In the SPRING HATEOAS you get three types of model each building on the last
			- The representational model is the base and just holds links
			- Entity model extends the representational model and wraps a single data object plus links
			- Collection model extends Representational model wraps a list of objects plus links
			- Since we only need links we have the representational model

