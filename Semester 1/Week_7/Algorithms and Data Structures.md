#### Video 1 Data Structures and Data Types
- ![](<../Photos/Pasted image 20251113113642.png>)
- An abstract data type defines the possible values that a type can take
- Along with the operations that can be performed with the behaviour of those operations
- #### Stack as an example
	- ![](<../Photos/Pasted image 20251113113819.png>)
	- Its LIFO so last in first out
	- This is an abstract datatype because we know what it does but not how it does it and we do not need to know those details

#### Data Structures
- These provide implementations for abstract data types
- They are a way to store and organise data to facilitate access and manipulation
- As an example a Stack could be implemented using a linked List data structure or a Dynamic Array
- We can analyse data structures to look at their performance so how long it takes to do operations and memory considerations
- With abstract data types since we do not know how things are implemented we can not perform the assessment in the same way

#### Why is it useful
- ![](<../Photos/Pasted image 20251113114309.png>)
- The use of abstract data types insulates from the application the decision of what implementation is used


#### Linked Lists
- Maintains a list of objects
- Each node has the data and then a pointer to the next item in the list
- Pointer is null or empty for last item in the list
- ![](<../Photos/Pasted image 20251113114534.png>)
- These have no order or index so retrieve an item you must traverse the entire linked list
- To add items you create a node and then connect the pointers to include it 

#### Dynamic arrays
- ![](<../Photos/Pasted image 20251113114702.png>)
- Add items in the next possible slot until its full
- Then copy its contents into a new bigger array
- Amortized analysis gives us an average case of insertion time


#### Implementing a Stack using a dynamic array or linked list
- Nothing important to note in this section just showing how they would work but no actual implementation shown in the video

#### Looking at queues
- When looking at an implementation with a linked list we need to keep track of two pointers one for the front and one for the back
- SInce its FIFO we need to know where to remove from and where to add to
- ![](<../Photos/Pasted image 20251113115545.png>)
- As we add values we move the back pointer and as we remove we move the front pointers
- Again no more is mentioned on actual implementation

#### Stack time complexity
- ![](<../Photos/Pasted image 20251113115742.png>)
- Its constant time average due to amortized analysis mentioned last week since we may need to make a new entire copy of the array
- Both require linear time space but linked lists require space for pointers so potentially larger constant factor there

- ![](<../Photos/Pasted image 20251113115954.png>)


#### Introducing Hash Maps
- Understand the ideas of Hash maps, hash functions and collisions
- ![](<../Photos/Pasted image 20251113120447.png>)
- Looks at how we organise these animals into the correct place
- Takes the first letter of the animal its position in the alphabet and then mods the amount of positions
- Eventually we get a collision when two objects map to the same index
	- One way to fix it is with separate chaining which is just where you have multiple things in the same place
	- Open addressing is where you put the object in the next available slot so just add one this is known as linear probing

- #### Lookup tables
	- ![](<../Photos/Pasted image 20251113120929.png>)
	- We define it with an array and here the key in the key-value pair is just the index
	- What happens when we keys that do not work like 15 well we do not have an index 15 now we could just extend it as its a dynamic array
	- But then for 65536 it does not make sense to extend this far
	- What if the key is negative or a string?
	- This is where hashing comes in
		- It uses a function to take something anything and then maps it to an index which can be used in a has table
	- In this example we use mod as our hash function but this will give us collisions hence the separate chaining in more detail
	- ![](<../Photos/Pasted image 20251113121436.png>)
	- Each element in the array is a pointer to a linked list
	- what is get doing?
		- We get the head of the linked list
		- We then traverse the list
		- Then since its a pair we first get the value then.first to get the key and we ask if that key is equal to k
	- what is put doing
		- We make a node
		- We make it point to the current head of the list
		- Make new node the head of the list
		- Quick note
			- When we add values we put that value at the top so say we added (1,A) then 21,D -> 21,D appears first 
		- When we add a value we first make it point to the old head so 21,D points to 1,A and then make 21,D the head

#### Hash Functions
- Understand the purpose of a Hash Function
- Appreciate what a good hash function might look like
- Know the different types of hash functions

- ![](<../Photos/Pasted image 20251113122951.png>)
- #### What makes up the hash function?
	- The hash code which converts the key into an integer
	- Compression Function -> Reduces the hash code to fit within the array size

#### Pigeon hole principle and birthday paradox
- When you have N buckets and M items and N < M so you have more items than buckets; One bucket has to have more than one item
- In a room of just 23 people, there's a greater than 50% chance that two people share the same birthday.
- #### Why it matters to hash tables
	- We have this issue where we have the universe of things and we want to map them to indices and we want to keep as few items in those indices as possible and the likelihood of collisions is higher than you may think especially since there are no infinite boxes


#### Formally defined problems
- Hashing problem
	- Given a Universe U of keys, create a function hash that maps each key to an integer in the range [0,N]
- Uniform Hashing problem
	- Given a Universe U of keys, create a function hash that uniformaly maps each ley to an integer in the range (0,N)
		- When we say uniformally I mean each key is equally likely to map to each slot
		- We dont want wasted space

#### Closer look on Hash functions
- ![](<../Photos/Pasted image 20251113124114.png>)
- We have the universe which is whatever a key could be 
- The hash code will map this to an integer
- Then compression will take us to the particular range we want which here is the size of our hash table
	- Commonly compression is just used with Modulo
	- ![](<../Photos/Pasted image 20251113124404.png>)
	- We need to be clever though to avoid clusters and so picking our N is important N being here the size of our hash table
- #### Getting Uniformity in Compression
	- ![](<../Photos/Pasted image 20251113125702.png>)
	- If your hash code follows a pattern like a +bK and then use use modulo compression you will get a non uniform distribution
	- When N is prime it has no common factors with most patterns in your data. This breaks up regularities and distributes values more evenly
	- #### Alternative compression method
	- ![](<../Photos/Pasted image 20251113130223.png>)
		- Instead of doing prime numbers you could do powers of 2 so
		- `hash_code % 2^k` (where N is a power of 2, like 16, 32, 64, 128)
		- Why?
			- **`x % 2^k`** is equivalent to **`x & (2^k - 1)`** (bitwise AND)
			- bitwise operations are much faster than division modulo on processors
			- #### Better explanation on this
				- Powers of 2 in binary have exactly 1 bit
					- ![](<../Photos/Pasted image 20251113130455.png>)
					- 2^k - 1 has all 1s in the last k positions
					- ![](<../Photos/Pasted image 20251113130528.png>)
				- #### Example
					- suppose we have 53 mod 16 which is 5 
					- What we can do is covert 53 to binary giving 00110101
					- 32 + 16 + 4 + 1
					- 32 and 16 go into the quotient  but 4 and 1 are less than 16 so go into remainder
					- so last 4 bits 0101
					- Using bit wise AND we can do
					- ![](<../Photos/Pasted image 20251113130810.png>)
			- #### Issue
				- We are indexing on the least siginificant bits and we throw away the high order bits
			- #### What XOR does
				- This will mix the high bits into the low bits before doing the AND operation
				- ![](<../Photos/Pasted image 20251115122536.png>)
				- We do XOR with a shifted key
- #### Hash Codes
	- The thing we want to hash can be seen as a sequence of integers
	- Then we want to turn that sequence of integers into a single integer hash code
	- You could do things like summation so sum all of the integers or XOR all of those integers
	- #### Symmetry
		- Both approaches are order independent 
		- ![](<../Photos/Pasted image 20251115123119.png>)
	- #### Avoiding Symmetry
		- Polyomial based hash codes can help us avoid symmetry
		- ![](<../Photos/Pasted image 20251115123248.png>)
		- This creates space for each value in the sequence
		- What is c? -> java uses 31


#### Handling Collisions
- Makes a point that you cant be mixing the ways you handle collisions in your implementation you must remain consistent with it
- #### Separate chaining
	- ![](<../Photos/Pasted image 20251115124135.png>)
	- This can approach linear complexity as you could just get everything in a linked list at which point you may as well just use it
- #### Open addressing
	- This is where we move it in the next available slot well that is one version of it called linear probing
	- ![](<../Photos/Pasted image 20251115124334.png>)
	- #### Linear probing
		- If a collision occurs we simply check the next available space he runs through an example of it 
		- ![](<../Photos/Pasted image 20251115124458.png>)
		- 15 will go in 7
		- ![](<../Photos/Pasted image 20251115124534.png>)
		- If we remove something we cant just leave it blank we have to copy it across
		- You could insert a ? which means when searching go ahead use it and if you are searching carry on
		- The problem with it
			- It leads to cluster -> since we had loads of things mapping to 5 it left us with this large cluster
	- #### Quadratic Probing
		- Tries to resolve this but does create secondary clusters
		- When there is collision at h(k) try 1^2 then 2^2 so on until i^2
	- #### Double hashing
		- ![](<../Photos/Pasted image 20251115125354.png>)
		- The way this works if you try the first hash function if it leads to a collision you try the second hash function
		- Simple as that really

#### Complexity and Rehashing
- We discuss when we should resize a hash map and how we do it

- #### Load Factor
	- This is basically an equation
	- ![](<../Photos/Pasted image 20251115125954.png>)
	- n = number of items currently stored in the table 
	- m = capacity (total number of slots in the array)
	- So say you had an array of size 10 and items stored was 3 the load factor would be 30 percent
	- Tells us how well utilized our map is
	- If it is greater than one then a bucket has more than one entry (not possible with open addressing)
	- If its 0.5 its half full
	- If its approaching 0 a lot of space is wasted
	- We want to keep it away from 0 and this is why we do not allocate a massive piece of space to a hash table and its why we engage in rehashing
- #### Complexity of hash maps
	- In worst case all keys collide and collision mechanisms degenerate to linear search 
	- Average case makes some assumptions on this as in why is it constant time for insert find and remove?
	- ![](<../Photos/Pasted image 20251115130700.png>)
	- #### Assumptions made
		- Hash function is uniform -> well spread out no clusters
		- Load factor is < 1 -> this means we avoid linear search in separate chaining 
		- All operations are constant time
			- Each basic operation takes O(1) so hashing the key
			- Computing the array index or accessing the array slow
	- #### Separate Chaining Average case
		- Since we make this assumption of the load factor being less than one we can say that the average time for search is O(1 + L) = O(1)
		- The 1 is there for the time to get to the bucket using the hashing function and then L for searching for what you want since this is less than one we get constant
	- #### Open addressing Average Case
		- This will not examined to be replicated but high level understanding helps
		- ![](<../Photos/Pasted image 20251115131459.png>)
		- Every cell has a L probability of being occupied
		- L here is the load factor so if L is 0.5 each cell has 50% chance of being occupied
		- This gives us L^i probability of performing i probes
		- Why do we multiplty?
			- to need i probes all of the first i-1 slots must be occupied
		- If we sum over i as in add them all
			- ![](<../Photos/Pasted image 20251115131844.png>)
			- We get a geometric series and we can equate this to the equation in the picture
			- Since L is constant 
	- ### Rehashing?
		- We rehash by creating a new table that is a fixed percentage larger, reinserting all existing elements similar to the mechanism in dynamic arrays
		- This happens when the load factor reaches a particular level
			- Depends on the implementation but with open addressing it must be less than 1 a good range is [0.5-0.75]
			- For separate chaining this can be pushed higher
			- Cost of rehashing is amortised across all insertions
		- Purpose of it is to preserve the load factor


#### Some stuff from the reading
- #### General concept
	- Here is an interesting example that introduces hash maps
	- We have a design software for a sunflower router
	- It processes 64 high definition video streams at the same time
	- It recieves packets from 64 input cables
	- It must forward each packet to 1 of the remaining 63 output cables
	- It must do this in under 25 micro seconds
	- Each packet is modelled as
		- (k = destination key, x = video data)
		- Packet 1: (destination: "Server_A", data: [video chunk 1])
	- Our software must store a collection of these (k,c) pairs
	- We need two operations
		- get() -> when a packet arrives you need to look up where to send it so if a packet somes with destination Server A you call get(server A) that will return cable 5 and you send the packet out cable 5
		- put() -> the routing table is not static and changes over time and we need to add mappinga
	- Now using a linked list put would be very fast as we could just keep adding to the front but get would be linear
	- A hash table can perform both in constant time
		- We use the destination key as input to the hash function to tell us where to look 
- #### Lookup tables
	- A lookup table is a special simpler case that does not need hashing at all
	- Here the keys are already small integers and you can use them directly as an index without any hash function 
	- If you want to store a pair with key 7 you just put it in array position 7
	- In reality there are complex identifiers and you need a way to map them 
	- Its time complexity is also simple since all operations are just O(1)
	- One drawback if that is N is large and the number of items n is not close to N then its wasteful
	- The obvious disadvantage is it requires keys to be unique in the range 0 -> N -1
- #### Hash functions
	- To overcome this we use hash functions that maps our keys to an index in the range 0 -> N-1
	- We say that a hash function is good if it minimizes collisions as much as possible so it needs to look as random as possible
	- We want it to be fast and easy to compute
- #### Viewing Keys as Bit Strings, Tuples or Integers
	- Anything stored in a computer is just binary data regardless of what it is when designing hash functions it obviously more useful to think of keys as more structured rather than just raw bits
	- #### Two ways of seeing them
		- You see them as a tuple of integers to cat is (99,97,116) goo when keys naturally have multiple components
		- Second way is to view the key as a single large integer like a IPv4 this works well when your keys are already numeric so like IPs or product IDs
	- Then it goes on to talk about summations and ORS and issue with symmetry which is discussed in videos

- #### A bit more on polynomial hash codes
	- The issue of symmetry being our enemy can be solved with polynomial hashing
	- The idea is to treat your key as coefficients of a polynomial. For the string cat with 99, 97, 116 instead of adding them you multiple each charachter by increasing powers of some constant a 
	- Say a is 33 you do 99 x 33^2 + 97x33^1 + 116x33^0 hence each character gets a different weight 
	- java uses 31 as a but primes work well like 33, 37,39,41
- #### Separate Chaining
	- Covered in videos but some code snippets 
	- ![](<../Photos/Pasted image 20251115142840.png>)
- #### Pseudo for Linear Probing
	- ![](<../Photos/Pasted image 20251115143145.png>)
- #### What is secondary clustering for Quadratic probing?
	- In quadratic probing you have a specific pattern which you follow 1 4 so on. This pattern is predictab;e
	- If two keys collide they will follow the the same exact sequence and they will check the exact same spot so we get this chain of related positions which is the secondary clustering
	- When the table fills up the probe sequences overlap more and more and you can potentially have empty slots that never get checked
- #### Trade offs
	- Open addressing schemes save space compared to chaining since we do not need linked lists but it is not necessarily faster
	- The speed depends heavily on the load factor
	- When load factor is close to 1
		- Separate chaining is usually faster or at least competitive
		- Open addressing slows down because probing is long
		- Chaining stayes efficent because each slot only stores a small list
	- When load factor is less than a 1/2
		- Open addressing tends to be faster than chaining 
		- Since in chaining you need to follow a pointer to a linked list which is extra memory access
		- Open addressing keeps everything in the table

### Quiz
- ![](<../Photos/Pasted image 20260114164936.png>)