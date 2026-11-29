- 1. Explain how the Dijkstra algorithm works.
2. Describe why the Dijkstra algorithm results are correct.
3. Discuss the implementation of Dijkstra's algorithm.
4. Explain how the A* Search algorithm works.
5. Discuss the similarities and differences between Dijkstra and A*.


- ### Dikjstra's Algorithm
	- The example we are running with is a german rail network as a weighted, directed graph:
		- **Nodes:** Railway stations (e.g., Berlin to Munich).
		- **Edges:** The train lines connecting the stations.
		- **Weights:** The travel time between stations.
		- **The Goal:** Find the fastest route to Munich to catch a sale before items sell out.
- Why this algorithm?
	- This algorithm is more efficient than the current one we have which is the bellman ford.
- ![](<../Photos/Pasted image 20260217203709.png>)
	- We still has set F for finished
	- Set D for discovered
		- But this Set is a priority Queue ranked by the current distance estimate
		- We always explore the node with minimum distance next
	- Go through an example to understand better
		- One note
- Implementation 
	- ![](<../Photos/Pasted image 20260217212319.png>)
	- He explains that we need a way such that if a node B is in the queue with a distance of 50 and suddenly we find a path that makes it 12 we need to update that value 
	- We have a decrease key and in a standard heap we use sift up to perform this so that the smallest value is always at the top
	- ##### Type of discovery
		- We could add every single node into the prirotiy queue at the very start and set with inifinity but the better way which is the way we show only adds nodes as they are discovered
			- Dont waste space storing nodes that are unreachable from you r starting point
			- Its more efficient as you only deal with nodes you can reach
	- Use predecessors to backtrack
	- #### Complexity
		- ![](<../Photos/Pasted image 20260217212852.png>)
		- Every node is added and removed from PQ once. Once its visited we dont look at it again
		- Every edge is relaxed at most once
		- Cost of keeping the shortest path at the top is logv
		- So we have O((E+V)log(V))


#### Difference with Bellman ford
- Once a node is visited in the sense that we relax all of its edges that node is no longer visited for the duration of the algorithm -> We visit each node only once
- Dijsktsrtas cannot handle negative weights -> does not do the check that bellman ford can -> leads to an incorrect solution if presented with a negative
- Bellman ford does consistent sweeps of all the edges in the graph
	- It keeps track on whether it relaxed any nodes and it keeps iterating through all the edges multiple times
	- But the difference here is that just because we explored a nodes edges does not mean we wont visit again like with dijkstras


### A* Search Algorithm
- With dijkstra we still had to consider all nodes unlike bellman we didnt need to consider all nodes multiple times but we still needed to
- A* cuts down on this using a heuristic by asking the question how far you likely have left to go
	- A* prioritizes paths that take us closer to Munich 
- #### Pseudocode
	- ![](<../Photos/Pasted image 20260217213715.png>)
	- We have an extra check such that if we pop the goal node we just stop and returns its distance
	- In the distance we dont just add its distance but also its heuristic too
		- He does the euclidean distance to munich divided by 100
- #### Heuristic Admissibility and Monotonicity
	- ![](<../Photos/Pasted image 20260217214006.png>)
	- An admissible heuristic never overestimates the actual cost to reach the goal
		- $h(u) \leq \delta(u, t)$, where $h(u)$ is your guess and $\delta(u, t)$ is the true shortest distance to the target.
	- If your heuristic guesses that a path is longer than it actually is A* might ignore that path
	- Monotonicity is a stricter requirement than admissibility and A* still works without it but when you have it A* is more efficent
		- **The Math:** $h(a) \leq w(a, b) + h(b)$.
		- This is saying the guess at your current spot h(a) must be less than or equal to the actual cost to step to the next node w(a,b) plus the guess from that next node
		- #### If monotone
			- A* will behave exactly like Dijkstra’s algorithm. Once the algorithm "pops" a node from the Priority Queue and adds it to the set of finished nodes ($F$ in your Dijkstra image), you are **guaranteed** that you have found the absolute shortest path to that node.
		- #### If not monotone
			- **If NOT Monotone (but still Admissible):** A* will still eventually find the shortest path to the goal, but it might find a _better_ path to an intermediate node **after** it already "finished" it. This forces the algorithm to re-open nodes and re-calculate paths, making it much slower and more complex.
		- #### Bit more explanation
			- ![](<../Photos/Pasted image 20260217214739.png>)
- #### Demonstration
	- Go to One note


- ### Correctness
	- All in one note


- #### Directed reading
	- The cloud metaphor -> Algorithm iteratively grows a cloud of vertices starting from the source
	- It has a greedy selection where in each iteration the algorithm pulls a vertex u from outside the cloud that has the smallest distance label $D[u]$
	- This ends when no more vertices are left outside the cloud
	- Metaphor for relaxation
		- a procedure that takes an old distance estimate and checks if it can be improved by going through a newly discovered vertex $u$.
		- Term relaxation comes from the idea of a stretched spring. As the algorithm finds better paths it relaxes the tension of that path estimate allowing it to snap back towards its true minimal value
	- #### Bootstrapping?
		- Where an approximation eventually evolves into the true distance
	- Time complexity
		- It heavily relies on the data structure used especially for the priority queue 

- 