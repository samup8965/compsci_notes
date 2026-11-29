#### What is Couchbase?
- Couchbase stores data as JSON
- Couchbase uses the query language N1QL which is an implementation of a spec called SQL++
- N1QL is SQL 92 compatible
- Couchbase supports two types of acid transactions
	- N1QL and Key-value
	- The N1QL is very similar to transactional management in the SQL databases
		- ![](<../Photos/Pasted image 20251209180629.png>)
	- Key value has no single point of failure
- Couchbase is  multi-model so all these properties in one
	- Use it as a NoSQL database
	- Search engine
	- Key-value store
	- Cache
- It has a modular design that lets you scale specific services independently (data, query index)

Couchbase is memory first which means its written to RAM first and not to the disk so this happens very fast since ram is faster than disk. The data is then replicated and persisted to disk asynchronously

Couchbase internals
- Fast
- Always online
- Automatic Sharding
	- SHarding is splitting your data into smaller pieces and distributing them across multiple servers/nodes
- No single point of failure
- Synchronize multiple clusters with cross data centre replication


#### Video 3  - Key Value and Data Service
- We talk about how Couchbase implemented the key value store and how it plays a role in performance
- The challenge he discusses is how do you split data across multiple servers
- #### Challenge 1 -> Uneven Data distribution
	- When you use a sharding key like country you can end up with imbalanced data 
		- China has millions of users so server overload
		- Luxembourg has hundreds of users so the server is idle
	- This creates hot spots where some servers are crushed and others waste resources
- #### Challenge 2 Finding your data
	- Once data is spread across many servers how do you know which server has the data you are looking for you need to map which data lives where
- #### Common solution
	- Many databases use a master node that keeps track of which data is on which server
	- Acts like a map
	- All requests go through the master to find the right server
	- Problem with this is that resharding is painful
		- Stop accepting requests so downtime
		- Move data around which is slow and expensive
	- The master node is a single point of failure so if the master is down so is everything
	- Master limits scalability
- #### What Couchbase does
	- Masterless approach
	- it has a fixed 1024 shards called vbuckets regardless of cluster size so each cluster can have 1024
	- developers just see one db
	- #### Automatic distribution via hashing
		- When you save a document with a key like "user::12345":
		- Couchbase runs it through the CRC32 hashing algorithm and the hash outputs determines which vbucket gets the document
		- So we distribute documents across all vbuckets
		- No manual sharding
	- #### Cluster map
		- When your application connects your SDK downloads a cluster map and this map says
			- vbucket 0-100 are on node A vbucket 101-200 are on node b 
			- SDK keeps this locally
	- #### Obtaining stuff
		- Hash the key to find the shard which is the vbucket and then find the vbucket in the cluster map and we get the node
		- ![](<../Photos/Pasted image 20251209183451.png>)
		- Architecture is called master/master or master less
		- Better performance that relational databases
- ![](<../Photos/Pasted image 20251209183616.png>)


#### Data modelling with JSON
- Four key charactersists of data
	- - **Rich structure** - Nested attributes (e.g., name has firstName/lastName)
	- **Relationships** - How entities connect (customers to purchases)
	- **Value evolution** - Changing/adding data over time (more purchases, updated info)
	- **Structure evolution** - Changing the data model itself (adding new fields/tables)
- Whats his point with relational tables 
	- He makes a point where suppose we want a change saying we want to support multiple payment methods
		- Need to make a billing table
		- Add foreign key constrains
		- Migrate data
		- Remove old columns
	- A relatively minor business requirement requires extensive database changes with multiple steps and maybe downtime
	- Leads to why JSON document databases handle structure evolution better
	- **Bottom line:** Relational databases require careful upfront planning because changing the structure later is painful. Every schema change = production migrations, constraint updates, and data movement
- #### Contrast to document databases
	- ![](<../Photos/Pasted image 20251209184630.png>)
	- He then advances
	- ![](<../Photos/Pasted image 20251209184713.png>)
	- This is one way of doing it with JSON in one document and fi you wanted to evolve this
		- ![](<../Photos/Pasted image 20251209184829.png>)
- Says it would be nice to keep doing this and it embed everything into one document for some systems
- ![](<../Photos/Pasted image 20251209184925.png>)
- Suppose we are modelling the android family with accounts
- SO we have the customer id and the connection id and the type of relation
- This is a many to many relationship
- Then in the document we have an array of ids which point me to other documents


- **The Setup - Naive Design:**

_Relational side:_

- Customer table has credit card fields directly in it (card number, expiration, type)
- Bad design, but intentionally simple to show the refactoring process
- One customer = 7 rows spread across 4 tables
- Like putting a customer through a "paper shredder" - now you have to reassemble the pieces

_Document side:_

- Same naive mistake - card info at root level of JSON document
- But it's just **one document** representing one customer (not 7 rows)

**The Refactoring:**

_Relational:_

- Create new billing table
- Add foreign keys
- Migrate data
- Remove old columns
- Complex, multi-step production change

_Document database:_

- Move card info into a "billing" array within the document
- Now supports multiple payment methods

**The Key Difference (The "Wild" Part):**

Look at the document IDs:

- **CBL-2015** - old structure (card at root)
- **CBL-2016** - new structure (cards in billing array)

**Both documents can live in the same collection simultaneously!**

Why? Because documents are **isolated** - they don't depend on each other having the same structure. Unlike relational tables where every row must follow the exact same schema.

**The Scary Part for Traditional Developers:** This flexibility means you _could_ have inconsistent structures, which makes some people uncomfortable. One document could have a "name" field, another might not


#### Three approaches for managing flexibility
- **1. Leave As-Is (Application Handles It)**

- Keep both old and new formats in the database
- Use if/else logic in your code: "if old format, do X; if new format, do Y"
- Add a version number field to documents to make detection easier
- No database changes needed

**2. Big Bang Migration**

- Update all old documents to new format in one go
- Can be done without downtime (unlike relational databases)
- Run the migration whenever convenient
- After: all documents have consistent structure

**3. Lazy Migration (Hybrid)**

- Leave old documents as-is initially
- When application reads an old document, recognize it's old format
- When saving it back, convert to new format
- Documents gradually migrate as they're accessed
- Similar to password hash upgrades (MD5 → SHA1)

**Key Advantage:** All three approaches work without database downtime or complex ALTER TABLE statements. You choose based on your needs


#### Rules of thumb
- ![](<../Photos/Pasted image 20251209191151.png>)
- ![](<../Photos/Pasted image 20251209191210.png>)

#### Accessing your data
- ![](<../Photos/Pasted image 20251209191401.png>)
- ![](<../Photos/Pasted image 20251209191527.png>)
- #### Reads
	- parent fields
		- **Mostly reading parent fields only** (e.g., just name and date of birth) → **Store children as separate documents**
		- Keeps document size small
		- Don't send unnecessary data across the network
		- Faster retrieval
	- Parent and child
		- **Mostly reading parent fields only** (e.g., just name and date of birth) → **Store children as separate documents**
		- Keeps document size small
		- Don't send unnecessary data across the network
		- Faster retrieval
- #### Writes
	- **Mostly writing to parent OR child (not both)** → **Store as separate documents**
		- Example: updating customer info vs updating their connections
		- Isolate changes to avoid conflicts
	- **. Mostly writing to parent AND child together** → **Store as nested objects**
		- One write operation updates everything
		- Fewer round trips to database
		- More efficient
- #### Pattern
	- Together in access = Together in storage
	- Separate in access = Separate in storage
- #### TLDR
	- ![](<../Photos/Pasted image 20251209191934.png>)

- #### Different ways of accessing data in Couchbase
	- ![](<../Photos/Pasted image 20251209192102.png>)
	- Extra step in N1QL and full text which is indexes so not as fast as key-value

- #### Recommendations for keys
	- Many people use GUIDS or UUIDs as keys but
		- Not human readable
		- Cant navigate between documents easily
		- Forces you to use queries/joins to find related data
	- Smart key design
		- - **Human-readable** - You can look at the key and understand what it is
		- **Natural** - Use real identifiers (username, email, phone) when possible
		- **Deterministic** - You can calculate related document keys without lookups
		- **Semantic** - Keys have meaning
	- Example of this
		- ![](<../Photos/Pasted image 20251209192856.png>)
- Subdocument
	- ![](<../Photos/Pasted image 20251209193201.png>)
	- - Don't send large documents over the network unnecessarily
	- Update one field without touching the rest
	- Especially useful for large documents (imagine updating one boolean in a 20KB document)
	- **When to Use:** When you have documents that are usually accessed together (so you store them nested), but occasionally need to update just one part.

### N1QL
- You can still write SQL for a NOsql database in couchbase
- When you do queries you step out of the world of key value look up and go into the world of indexes
- Indexes are very important in document based

- Why are indexes important
	- _Why more important than relational:_

	- Relational: small auxiliary table with 100 rows → full scan is fine
	- Document: scanning could mean 1 million documents → timeout/failure
	
	_Trade-off:_
	
	- Gain: flexibility in data access via queries
	- Cost: index overhead and performance hit
- **Bottom Line:** Queries give you flexibility but require careful index management. Specify only the fields you need and create appropriate indexes to avoid expensive full scans and unnecessary fetches


- ![](<../Photos/Pasted image 20251209193940.png>)


#### SDK Overview
- **Key Points for Getting Started with Couchbase:**

**Connection & Ports:**

- SDK needs access to all cluster nodes
- Use "Couchbase Diagnostics Doctor" if connection issues occur

**SDK Connection Management:**

- SDK handles connections automatically - no manual pooling needed
- Use same connection reference throughout application
- Aggressive timeouts for key-value operations (expects low network latency)
- Reason: better to fail fast at scale than block application threads

**Lazy Operations:**

- Some SDK operations don't execute until result is needed
- Example: Getting scope → collection → insert only throws error at insert if scope/collection doesn't exist
- Saves unnecessary database round trips for performance

**Key-Value Engine:**

- Operations using document keys (insert, update, delete) use key-value engine
- **Sub-millisecond performance**
- Sub-document API lets you update/retrieve parts of documents without transferring entire document

**Consistency Models:**

_Key-value operations:_ **Strong consistency** - read immediately after write returns exact data

_Queries:_ **Eventually consistent** - might see old data for few milliseconds after write

- Use "Request Plus" consistency level if you need to query data you just wrote
- Default is better for performance since indexes update asynchronously

**Durability Options:** Default: Write to memory on target node → acknowledge → async replication/persistence

Custom durability levels:

- **Majority** - replicated to majority of replicas in memory
- **Majority and persist to active** - plus persisted to disk on active node
- **Persist to majority** - persisted to disk on majority of replicas

Trade-off: Higher durability = slower writes but safer against data loss

**Transactions:**

- **Key-value transactions** - no central coordination, no single point of failure (best for scale)
- **ACID transactions** - similar to relational databases (start, execute, commit)
- Prefer key-value transactions when possible

**Query Optimization:**

- **Never use SELECT *** in production queries
- Document sizes grow over time → unnecessary data transfer
- Covering indexes only work when specific fields are requested
- Specify exact attributes needed

**Performance Philosophy:**

- Fastest mode is the default
- Developer decides when to trade performance for other guarantees
- **Performance is determined at development time** in distributed databases
- Must understand database architecture - some operations are cheaper than others
- Don't treat it as a black box

**Bottom Line:** Couchbase prioritizes performance by default. Understanding its architecture (key-value engine, consistency models, durability options) is essential for building efficient applications at scale


#### Transactions
- **Third Normal Form & Why Transactions Matter:**

_Bad design (not even 1st normal form):_

- Shopping cart with item1, item2, item3 columns
- What if you need 4 items? Wasted space if you have 1 item.

_Correct relational design:_

- Two tables: shopping_cart and shopping_cart_items
- Foreign key relationship (cart_id)

**Transaction Example:**

_Success case:_

1. Insert row into shopping_cart (cart_id: 100)
2. Insert item 1 into shopping_cart_items (phone case, cart_id: 100)
3. Insert item 2 into shopping_cart_items (charger cable, cart_id: 100)
4. COMMIT - transaction complete

_Failure case:_

1. Insert row into shopping_cart (cart_id: 100)
2. Insert item 1 into shopping_cart_items
3. **CRASH** - exception/blue screen mid-transaction
4. Database left in inconsistent state

**Why Transactions Save You:**

- Data held in "limbo" until commit
- No commit = data not permanently saved
- Can ROLLBACK to previous state
- Database returns to consistent state

**Important Observation:** If we used the bad single-table design (not normalized), we'd only need **one insert** - either succeeds or fails completely. **No transaction needed.**

**The Setup:** This is leading into how NoSQL document databases (which often store denormalized data in single documents) handle transactions differently, and specifically Couchbase's unique approach.

**Bottom Line:** The normalized relational model creates the need for transactions. NoSQL's document model often reduces that need, but modern NoSQL databases support transactions anyway for when you do need them.


- ![](<../Photos/Pasted image 20251209201418.png>)
- If you choose to use Nosql and stick in your ways with a 3NF design but then hear that ACID properties are not implemented then of course you would vote against it but you do not need to model data this way as shown below
- ![](<../Photos/Pasted image 20251209201459.png>)
- - Model data into single documents (aggregate roots) when possible
- Eliminates need for multi-document transactions
- ![](<../Photos/Pasted image 20251209201918.png>)
- Quite an ambiguous term there are many defintions
	- - Examples: Can't insert 6 columns into 5-column table; can't insert non-JSON into JSON database
	- **Eventual consistency**: Data you read might not be latest version
- #### With couchbase
	- - Key-value operations: **strongly consistent** (always latest data)
	- SQL queries with indexes: **eventually consistent** (may get stale data due to async index updates)
	- Can configure consistency level vs performance tradeoff
- #### Quick discussion on durability
	- **D = Durability**

	- Will data survive system crashes?
	- Not just "written to disk" - what if disk fails?
	
	Durability levels (with increasing performance cost):
	
	- Written to memory on one server
	- Written to disk on one server
	- Replicated to multiple servers' memory
	- Replicated to multiple servers' disks
	- Replicated to multiple data centers
	
	**NoSQL Advantage:** Specify durability level **per operation**:
	
	- Low-importance data: Fire-and-forget
	- Money transaction: Check written to 2 disks + 2 machines' memory


- #### Challenges of ACID transactions in a distributed database
	- ![](<../Photos/Pasted image 20251209202942.png>)
	- ![](<../Photos/Pasted image 20251209203055.png>)
	- ![](<../Photos/Pasted image 20251209203212.png>)
	- ![](<../Photos/Pasted image 20251209203630.png>)


- **Major Problems & Solutions:**

**1. Split Brain (Network Partitioning)**

- Problem: Network cable unplugged, cluster nodes can't reach each other
- Solution: **Consensus requirements** - developer specifies acceptable number of nodes for the transaction (one node? two? majority?)

**2. Uncommitted Transactions (Leftover Junk)**

- Problem: If client crashes mid-transaction, it leaves staged data behind
- Won't cause dirty reads, but needs cleanup
- Solutions:
    - **Cooperative model**: Other processes clean up abandoned transactions
    - **Paxos/Zookeeper**: Server-side authority handles synchronization and cleanup

**3. Edge Cases**

- Problem: What if network unplugs during transaction? Node comes back online? Disk corruption? Chaos monkey randomly crashes things?
- Solution: **Mitigation only** - keep identifying and fixing cases, but at some point accept rare (1 in billion) edge cases aren't worth the effort
- Note: This is true for relational databases too!

**4. Latency/Performance**

- Problem: NoSQL is built for speed and scale - don't want to recreate slow relational databases
- Solution: **Education** - only use transactions when necessary
    - Don't wrap everything in transactions (like repository pattern that always uses transactions)
    - Use aggregate-oriented modeling first, transactions as backup
    - Understand the overhead cost

**5. Correctness Testing**

- Problem: How do you verify your ACID implementation actually works?
- Solution: **Jepsen testing** - rigorous verification process
    - But expensive and time-consuming
    - Shows it's still an unsolved problem in many ways

---

**Client-Side vs Server-Side Transactions:**

**What "Client" Means Here:**

- **Client** = your application code (written in Java, Python, C#, PHP, etc.)
- The SDK runs in your application (client-side)
- **Server** = the database servers (Couchbase cluster nodes)

**Server-Side Approach:**

_Pros:_

- SDK changes are minimal - just relay commands (begin, commit, rollback) to server
- Server does all the heavy lifting

_Cons:_

- Need **global coordinator** to manage transactions across cluster
- Must synchronize clocks across servers
- Fragile, requires configuration
- Strict server requirements

**Client-Side Approach (Couchbase's Choice):**

_Pros:_

- **No global coordinator needed** - no single point of failure
- Looks like regular traffic to the server
- No server changes/configuration required
- Quick to iterate - don't wait for server team to update
- Server just needs durability features and staging capabilities

_Cons:_

- **Each SDK needs major additions** - not just begin/commit/rollback functions, but full transaction logic:
    - How to stage transactions
    - How to lock documents
    - Timeout handling
    - Background cleanup of abandoned transactions
- **All SDKs must use same algorithm** to be compatible
- Harder for community contributions (e.g., building a Fortran client now requires implementing entire transaction algorithm)
- Heavier lift for SDK development

**Why Java Example:** Most popular/mature Couchbase client, so transactions implementation is most complete there.

**Bottom Line:**

- Client-side = Your application's SDK does the transaction work
- Server-side = Database servers coordinate transactions
- Couchbase chose client-side for resilience (no coordinator bottleneck) despite the added SDK complexity