#### Outcomes
- 1. Define directed graphs in terms of node and edge sets
2. Discuss the representation of graphs using an adjacency list or adjacency matrix
3. Identify and justify the preferred graph representation based on the graph properties and task at hand.
4. Describe and demonstrate how graph traversal algorithms work
5. Explain the difference between depth-first and breadth-first search algorithms
6. Explain the topological sorting problem

#### Graphs Introductions
- Graphs are found everywhere in computer science
- Allow us to visualise the connections between things
- Web pages and linked between us is an example of a graph
	- ![](<../Photos/Pasted image 20260205205524.png>)
- Social media connects individuals and organisations and these can form a graph
- He goes through more examples of different types of graphs
	- The school system, transport networks, the first information system proposed at CERN etc
- Then goes on about how they are used like in GPS, or logistics or planning
- #### Formal representation
	- ![](<../Photos/Pasted image 20260205210122.png>)
	- Have our nodes and our edges which are a pair of two nodes
	- Its directed so we have 1 -> 2 but not the other way
	- Its a subset of all the possible pairs of nodes
	- #### Path 
		- ![](<../Photos/Pasted image 20260205210251.png>)
		- A path is a sequence of nodes linked by edges
		- The math notation checks that each node pair exists in the edge set
	- #### Cycle
		- ![](<../Photos/Pasted image 20260205210420.png>)
		- Nothing more to say there
	- #### Successor and Reachable
		- ![](<../Photos/Pasted image 20260205210518.png>)
		- Its a successor if we have u immediately followed by v in that case v is a successor of u
		- A node v is reachable if there is a path from node u to v
		- Every successor is reachable if there is a direct edge them there is obviously a pth
		- But not every reachable node is a successor
			- 4 is reachable from 1 but 4 is not a successor
		- Successor implies reachable
		- Reachable does not imply successor
	- #### Simple graphs
		- ![](<../Photos/Pasted image 20260205210920.png>)
		- Simple graphs are where we have no self loops 
		- No parallel edges
			- No multiple edges connecting the same nodes
		- He says that unless they explicitly say otherwise we are working with simple graphs
	- #### Sub graph
		- ![](<../Photos/Pasted image 20260205211219.png>)
		- Its a sub graph basically if all its edges and nodes are also part of another graphs nodes edges so its a subset here is an example
			- ![](<../Photos/Pasted image 20260205211354.png>)
		- #### Spanning sub graph
			- ![](<../Photos/Pasted image 20260205211441.png>)
			- A spanning sub graph is when all of the nodes are present in the original graph but the set of edges are a subset of the original graph
		- #### Connected graph
			- ![](<../Photos/Pasted image 20260205211624.png>)
			- A connected graph is where for every pair of nodes there is a path connecting them. The example here is an example of an undirected connected graph
			- ![](<../Photos/Pasted image 20260205212036.png>)
			- This example is of an unconnected sub graph
	- #### Graph operations
		- ![](<../Photos/Pasted image 20260205212407.png>)
		- The last one asks for the set of successors of a node u, which are all those nodes which have an edge from u 
	- #### Representing a graph
		- Adjacency List stores a set of successors for each node
			- Each node gets its own list
			- The list contains all of the nodes that this node directly connect to it
		- Adjacency matrix
			- Its a way to represent connections between nodes in a graph using a square grid of 0s and 1s
	- ##### Characteristics of each
		- Adjacency list
			- ![](<../Photos/Pasted image 20260205213155.png>)
			- Space needed 
				- Entry for each edge plus an entry for each node in case it has no edge
			- ![](<../Photos/Pasted image 20260205213303.png>)
			- To add an edge we are appending to a list or a set so constant
			- To remove we need to search through so potentially check all nodes
			- Checking an edge requires search in the successors so maximum is searching all nodes
			- Returning sucessors is a lookup and then you get a list of them all for that node so constant
		- #### Now adjacency matrix
			- ![](<../Photos/Pasted image 20260205213546.png>)
			- V x V array 
			- 0 no connection
			- 1 there is a connection
			- Space is V^2 - bad for sparse graphs
			- ![](<../Photos/Pasted image 20260205213651.png>)
			- Adding is simply setting that pair to 1
			- Removing is simply setting it to 0
			- Checking if its an edge is a lookup so constant
			- Returning the successors however we need to go through all of the pairs including that node that are 1 so potentially v times
		- ![](<../Photos/Pasted image 20260205213822.png>)
		- Sparse graphs will be adjacency lists
		- But if the graph is dense where we will be doing lots of edge manipulation and search then adjacency matrix is better
- ## Graph Traversal
	- A graph traversal is a systematic procedure for exploring a graph by examining nodes and edges
	- It will typically collect the nodes that are reachable from some start point
		- We focus on this traversal there are other types of traversals as we know from leetcode
	- ![](<../Photos/Pasted image 20260205215338.png>)
	- I run a trace in one note also for understanding now I go to his example
	- ![](<../Photos/Pasted image 20260205221044.png>)
	- Starts with 1 then removes it from D and adds it to F
	- ![](<../Photos/Pasted image 20260205221125.png>)
	- Then he looks at the sucessors of 1 and if they are not in F he adds them into D
	- ![](<../Photos/Pasted image 20260205221158.png>)
	- Then he picks something from D again so 3 checks sucessors if they are not already in F he adds them to D
	- ![](<../Photos/Pasted image 20260205221236.png>)
	- He chooses 7 which has no sucessors so nothing happens here
	- He keeps going with this idea
	- By the end F contains all of the nodes
	- The traversal in this order was in no particular order
- ![](<../Photos/Pasted image 20260206110454.png>)
- He then goes to give a little correctness proof
- Property 1 : F only contains reachable nodes - he wants to prove that D U F always contains reachable nodes
	- Base case is that D starts with s and F is empty. The source is reachable from iteself
	- Operation A
		- We either move a node u from D to D
			- Before u is in D
			- After u is in F
			- Effect on D U F is nothing
	- Operation B
		- We add nodes v where u,v is an edge and v is not already in F
		- If u is reachable then v is as well
	- Hence the invariant is maintained
	- Since we only add reachable nodes to D and we only move nodes from D to F, the set D u F always contains reachable nodes
- Gives us confidence that all reachable nodes will be visited
- #### How do we choose which node to deal with next though?
	- ![](<../Photos/Pasted image 20260206111353.png>)
	- When we say we pick some value from D next well which value the variance here determines the type of search if we use a stack it will be DFS and if we use a queue it will be BFS
- #### When we use a stack
	- ![](<../Photos/Pasted image 20260206111525.png>)
	- Lets explore a stack behaviour with DFS traversal
	- ![](<../Photos/Pasted image 20260206111600.png>)
	- We start with node 1 so we push it onto the stack
	- ![](<../Photos/Pasted image 20260206111630.png>)
	- After that we pop 1 and add it F
	- Then add the sucessors of 1 that are not already in F into D which are 2,3
	- Then we pop from the stack which is 3 and move into F
	- Then we add the sucessors so 6,7
		- ![](<../Photos/Pasted image 20260206111839.png>)
		- Then we pop 7 has nothing 
		- Then we pop 6 and add 5
		- He then continues so on you get the idea
		- The sequence we get is 1,3,7,6,5,2,4,9,8
	- #### Recursive DFS
		- ![](<../Photos/Pasted image 20260206112136.png>)
		- Works the same way but we use the call stack to manage the first in first out behaviour
- #### Queue Breath first search
	- ![](<../Photos/Pasted image 20260206112242.png>)
	- So this will work in the same way but we pop from the front now
	- ![](<../Photos/Pasted image 20260206112322.png>)
	- We have 1 we then move it into F
	- We then add its sucessors 2,3
	- ![](<../Photos/Pasted image 20260206112353.png>)
	- We now remove 2 and its sucessors 4,5
	- ![](<../Photos/Pasted image 20260206112441.png>)
	- Anyway this continues the same way but we remove from the front not the back 
	- I also have the neetcode algorithms in case you want to see the python equivalent


- #### Topological Sorting
	- A topological Sort is where any node appears in the order before any of its successors
	- #### Example
		- ![](<../Photos/Pasted image 20260206113508.png>)
		- Software builds tend to have a collection of dependencies which we see here
		- What would be the build order for these as comp1 relies on lib1 and lib2 and comp2 relies on lib2 but also has a implicit dependency on libraries 1 and 3 through comp3
		- ![](<../Photos/Pasted image 20260206113712.png>)
		- This would an example of a suitable order for some reason the first starts at the right and then goes to the left
		- Again the graph is ordered such that the nodes appear before its successors
		- ![](<../Photos/Pasted image 20260206113858.png>)
		- If there is a cycle however this is not possible and he gives an example
			- ![](<../Photos/Pasted image 20260206113935.png>)
			- We always end up with some edge pointing backwards so to cater for this we cater for cycles while trying to construct the ordering
			- If we find a cycle we fail
	- #### High level understanding
		- ![](<../Photos/Pasted image 20260206114113.png>)
		- Labelling function F tracks three states
			- NEW -> have not visited this node yet
			- OPEN -> currently exploring the node so we are in the middle of processing it and its descendents
			- DONE -> Completely finished with this node
		- We initialise all the nodes as new
		- When we encounter a node we mark it as open
		- When we have explored all children we mark it as DONE
			- If we are currently exploring a node u which is open and u has an edge to v
			- And v is already open then its a cycle
		- When a node is marked as DONE we add it to the front of our list
		- Which means nodes with no dependencies end up at the front
		- Nodes that depend on others end up at the back 
	- #### Pseudocode
		- ![](<../Photos/Pasted image 20260206114745.png>)
		- Best to go through it on One note
		- He does his example aswell not gonna bother making notes on this but give it a rewatch if you dont understand my example
		- I notice that topological sort is DFS with cycle checking and its a pre order search
		- He does another example with a cycle but with this we reach the branch where we reach a node thats already O and we return the error
- #### Directed Reading
	- The directed reading for this week was incorrect look at discussion board
	- The only extra bit here for 13.1.3 section
	- The key performance properties for adjacency lists
		- Property 1 - getting incident edges for vertex v which means all edges connected to vertex v it takes proportional to the degree of v
			- Basically walking through the linked list - O(number of edges from v)
		- Property 2 - Checking if u and v are adjacent
			- This means if you want to check whether there is and edge from u to v, it takes time proportional to the smaller degree of the two vertices
			- Why
				- You have two options:
					- **Option A:** Check u's adjacency list to see if v is there
					- **Option B:** Check v's adjacency list to see if u is there
				- The smart algorithm will pick the shorter one so Time: O(min{deg(u), deg(v)})
		- #### Adjacency matrix
			- All stuff in the video covered
			- Finding all neighbours requires scanning entire row so O(n)
		- #### Good comparison on when to each
			- Graph is **dense** (close to n² edges)
			- Graph is **sparse** (far fewer than n² edges)
			- Example
				- - n = 1000 vertices
				- m = 2000 edges (very sparse!)
				- n^2 is a lot bigger than 2000 so this is very sparse
				- The adjanecy list is
					- Space: O(1000 + 2000) = O(3000) units
				- Adjacency matrix
					- Space: O(1000²) = O(1,000,000) units — **333× more space!**
					- But it can check if they are adjecent instantly
		- ### DFS bit
			- Referred to as a backtracking technique
			- DFS creates a spanning tree of a graph is a subset of edges that connect all the vertices together and it forms a tree so no cycles and it uses the minimum number of edges to do so
			- For a connected graph with n vertices a spanning tree has 
				- n-1 edges and no cycles
		- #### BFS bit
			- Kruskals algorithm for finding a minimum spanning tree (MST) of a weighted graph G
			- We want to find a spanning tree where the sum of edge weights is as small as possible not clear on whether this bit is relevant its about minimum spanning trees


		- #### The Bellman Ford algorithm
			- This algorithm solves the single source shortest paths problem in a weighted directed graph even when edge weights can be negative
				- ![](<../Photos/Pasted image 20260206125007.png>)
			- This function will output the shortest path distances from s to every vertex or detects a negative weight cycle
				- This is a cycle where the sum of edge weights is negative
			- I walk through it in One note
			- Ive gine through but I am not sure whether we need to know the ins and out
			- Main loop run number of vertices -1 and "relaxes all the nodes" basically determing their distance from a particular node 
			- After the main loop if we go through the loop again and we find that we can get a smaller distance then we have a negative weight cycle


#### Synoptic Question
- ![](<../Photos/Pasted image 20260530135554.png>)
- ![](<../Photos/Pasted image 20260530135801.png>)
- ![](<../Photos/Pasted image 20260530140155.png>)

- Way to think about this question 
	- Read the question
		- #### Step 1 — Read the whole question before touching the code

			The question mentions:
			
			- **Priority queue** → recall: collection of (key, value) pairs; supports `insert` and `popmin/popmax`
			- **Tree with left/right children**
			- A `height(tree)` function that is O(1)
			- An insertion algorithm given to you
- ook at the `insert` function and ask yourself: **what behaviour do I recognise?**

```
if tree.priority > priority → go left
else → go right
```

→ Smaller priorities go left, larger go right. This is a **binary search tree (BST)** ordered by priority.

Then notice `rebalance(tree)` is called after every insert. Look at `rebalance`:

- It checks `balanced(tree) == -2` or `== 2`
- It performs `leftRotate` / `rightRotate`
- `balanced()` returns `height(right) - height(left)`

**The giveaway signs of an AVL tree:**


- COnclusion is that its an AVL tree used as priority queue


- **Justify it** (this is where the marks are):

1. The tree is **always balanced** because of the rebalancing step
2. A balanced binary tree of N nodes has height **O(log N)**
3. Insertion only traverses **one path from root to leaf** → O(log N) comparisons
4. Rebalancing on the way back up requires **at most one single or double rotation** → O(1)
5. Therefore total insertion = O(log N) + O(1) = **O(log N)**


- #### Step 4 — How to implement `popmin`

Think from first principles: _where is the minimum in a BST?_

Since smaller values go left, the minimum is always the **leftmost node**.

**Algorithm:**

1. Traverse left until you reach a node with no left child → that's your minimum → O(log N) because tree is balanced
2. Remove it — three sub-cases:
    - It has no children → just delete it
    - It has a right child → replace it with the right child
3. Rebalance back up the tree — at most O(log N) rotations, each O(1)

**Total complexity: O(log N)**


- ![](<../Photos/Pasted image 20260530140528.png>)
