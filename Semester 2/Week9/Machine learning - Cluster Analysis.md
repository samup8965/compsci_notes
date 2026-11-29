
- ![](<../Photos/Pasted image 20260424102109.png>)
- Cluster analysis or clustering is the task of grouping a set of objects based on their inherent characteristics
	- SO we want to group objects so that individuals within the same group (cluster) are more similar to each other than they are to other objects in other groups
	- It is categorized as unsupervised learning
		- No predefined classes
		- No training data or ground truth to guid the mapping process
		- The model must independently determine how many clusters exist and how to distribute objects among them
	- #### Comparison
		- ![](<../Photos/Pasted image 20260424102607.png>)
	- Since there are no labels clustering relies entirely on what makes two objects similar
		- Feature vectors are what represent the objects
		- We use distance measures -> How different two objects are
			- Use similarity measures so how alike two objects are (cosine similarity)
		- We use these
			- - **Euclidean distance**
			- **Cosine similarity**
			- **Manhattan distance** (also referred to in the transcript as $L_1$ distance)
			- **Minkowski distance** (associated with higher-order norm distances)
- ![](<../Photos/Pasted image 20260424102821.png>)
- ![](<../Photos/Pasted image 20260424103006.png>)
- We see here how unsupervised learning partitions data and since there are no predefined classes the correct grouping depends entirely on which features the model prioritizes
	- We see the input data in the first cluster the similarity is defined by the respiratory system of the anaimals
	- The second is the similairty shifts to biological reproduction methods
		- **Defining Feature:** How the animals **produce offspring** (e.g., live birth vs. laying eggs).
	- So we see its not fixed and there is no right way


- ![](<../Photos/Pasted image 20260424103453.png>)
- To process the data each animal must be represented by a feature vector. In this case its a one dimensional feature is manually extracted based on the phyiological trait -> Whether there is a lung
	- 1 means yes and 0 means no

- ![](<../Photos/Pasted image 20260424103538.png>)
- Once features are extracted the similairty between objects is quantified using a distance measure and we use euclidean distance
	- The distance between cat and sheep since they both have 1 as in they both have lungs the result is 0
	- The distance matrix shows the result of the distance calculations not the actual features themselves
	- It shows the combination of each animal with every other animal
- Initially the matrix seems scattered because the objects are not yet grouped by similarity, 0s and 1s are distributed without a clear visual pattern across the rows and columns



- ![](<../Photos/Pasted image 20260424103630.png>)
- After applying the clustering algorithm the matrix is reordered based on the resulting clusters and we see a pattern
	- We see clear blocks of zeros along the diagonal
	- The interpretation is
		- **Similar within the same cluster:** Objects in the same group have a distance of 0 (or a very small value), forming a solid block.
		- Differences between different clusterns so then 1s fill the outside area
		- If you can clearly see diaginal blocks the algorithm has successfully grouped similar objects together so its a heurstic to check work
	- Remember the number of clusters is equal to the number of diagonal blocks so here we have 2 
	- The values outside the blocks represent the gap or distance between the clusters themselves

- ![](<../Photos/Pasted image 20260424104950.png>)
- To successfully execute a successful clustering task we go through these critical steps that must be addressed
	- Define distance/Similarity Measures
		- **The Task:** Select or choose an appropriate measure to quantify the relationship between data points.
		- Choice is linked tot he nature of your data
	- Identify the natural cluster number
		- **The Task:** Decide how many groups the objects should be partitioned into.
		- In some algorithms you must manually set the number of clusters in advance
		- Other algorithms are capable of inferring the number of clusters automatically on data structure
	- Selecting a Clustering Algorithm
		- **The Task:** Find a "sensible" way to group the objects.
		- There are different methodologies and math approaches for grouping which lead to a mix of clustering algorithms available 
	- Evaluation
		- **The Task:** Assess whether the clustering output is a "good" one.
		- **Validation:** Once results are generated, they must be checked for quality.
		- Again one way to do this a visual way is to check by observing whether a reordered distance matrix shows clear diagonal blocks
- ![](<../Photos/Pasted image 20260424105538.png>)
- In this example to determine a cluster the data points are clearly separated into three distinct clouds
	- The metric is euclidean distance
	- Both humans and algorithms can naturally identify three clusters
- ![](<../Photos/Pasted image 20260424105632.png>)
- In the one after we have these rings with a central cluster
	- The human intuition might to identify three layers the outer ring muddle ring and the center
	- The algorithm could produce a different result such as splitting the rings vertically into two halves, this may still be sensible depending on the logic
	- The key lesson is that for data with complex patterns different algorithms will produce different results and there is no unique answer 
	- The second picture just shows how humans would cluster them
	- The picture below this one shows how an algorithm might
- ![](<../Photos/Pasted image 20260424105648.png>)
- Clustering as exploratory analysis
	- Since there is no ground truth or unique answer clustering is defined an an explorative analysis
		- The goal is mainly to discover hidden structures in data where the concrete answer is not known
- Both the similarity measure and the number of clusters k are treated as hyperparameters
	- Choosing these parameters is a process of model selection
	- Some algorithms require you to set the cluster number manually
		- Others may attempt to decide it for you but then require you to set other types of parameters instead
	- Now we move onto two clustering algorithms but before we do we introduce a new concept

- ![](<../Photos/Pasted image 20260424110831.png>)
- Instead of measuring the distance between two individual data points what about measuring the distance between two clusters of data points
- #### The single-link measure
	- The single link measure is defined as the smallest (minimum) distance between a single data point in one cluster and a single data point on the other cluster
	- Math notation for this is
		- $$d(cluster_{i}, cluster_{j}) = \min_{p \in cluster_{i}, q \in cluster_{j}} d(\mathbf{x}_{p}, \mathbf{x}_{q})$$
		- - **$\mathbf{x}_{p}$**: A point in the first cluster.
		- **$\mathbf{x}_{q}$**: A point in the second cluster.
		- **$\min$**: The algorithm looks at all pairwise distances and selects the minimum value.
		- Theres error it says its equal to 0 
	- So just the link connecting two closest neighbours of separate groups


- ![](<../Photos/Pasted image 20260424111514.png>)
- The complete-Link measure 
	- This si the opposite of the single link measure so instead of looking for the closest possible neighbours it looks for the furthest
		- - **Definition:** The **largest (maximum) distance** between a data point in one cluster and a data point in the other cluster.
		- $$d(\text{cluster}_i, \text{cluster}_j) = \max_{p \in \text{cluster}_i, q \in \text{cluster}_j} d(\mathbf{x}_p, \mathbf{x}_q)$$
- The average-link measure
	- The averaged distance between all pairs of data points where one point is in the first cluster and the other is in the second cluster
	- $$d(\text{cluster}_i, \text{cluster}_j) = \frac{1}{n_i n_j} \sum_{p \in \text{cluster}_i, q \in \text{cluster}_j} d(\mathbf{x}_p, \mathbf{x}_q)$$
	- - $n_i$: Number of data points in cluster $i$.
    - $n_j$: Number of data points in cluster $j$.
    - So we have this web of connections
- Its important to realise that are are frameworks so you can choose any point to point distance measure like Euclidean or cosine similarity and then you  apply one of these three measures to scale that distance up to the cluster level 


- #### Example
	- ![](<../Photos/Pasted image 20260424111952.png>)
	- Here is an example of applying point-to-point Euclidean distances to determine the distance between two distinct sets of data 
	- Setup
		- - **Data Points:** Five points $\{a, b, c, d, e\}$ each with a single feature.
		- **Feature Values:** $a=1, b=2, c=4, d=5, e=6$.
		- **Predefined Clusters:**
		    - **Cluster 1 ($C_1$):** $\{a, b\}$    
		    - **Cluster 2 ($C_2$):** $\{c, d, e\}$
	- Before you calculate the cluster distance you need to determine the pairwise ditance between all points for single feature points its just absolute distance
		- ![](<../Photos/Pasted image 20260424112426.png>)
		- Then to find the distance between C1 and C2 we look at all possible pairs between two sets
			- $(a,c), (a,d), (a,e), (b,c), (b,d), (b,e)$.
			- The distances for these pairs are $\{3, 4, 5, 2, 3, 4\}$.
		- $$d_{single}(C_1, C_2) = \min\{3, 4, 5, 2, 3, 4\} = \mathbf{2}$$
		- $$d_{complete}(C_1, C_2) = \max\{3, 4, 5, 2, 3, 4\} = \mathbf{5}$$
		- $$d_{average}(C_1, C_2) = \frac{3+4+5+2+3+4}{6} = \frac{21}{6} = \mathbf{3.5}$$
		- Multi-link = complete link
		- So always start by calculating the distance matrix or at least the relevant bit before applying the min, max or average functions
	- Now we introduce the clustering algorithms themselves first one is K means clustering - its the simplest and most frequently used clustering algo

- ![](<../Photos/Pasted image 20260424112951.png>)
- The primary objective is to group a given set of data points into a fixed number of clusters
- In the example we have a 2D dataset to demonstrate the process
	- **Data Points:** 4 points with specific coordinates:
		- **A:** $(1, 1)$	    
		- **B:** $(2, 1)$	    
		- **C:** $(4, 3)$	    
		- **D:** $(5, 4)$
	- Before the algorithm can begin, you must define three specific parameters
		- Cluster number
		- Distance measure
		- Initial cluster centers: you must select starting positions for the centers of your k clusters
			- These can be complete random guesses and can be very wrong initially but the algorithm will refine them 
			- ![](<../Photos/Pasted image 20260424114431.png>)
			- In this example: Two red points are placed randomly as the starting centers
			- Now we explain how it works
	- ![](<../Photos/Pasted image 20260424114533.png>)
	- Cluster assignment
		- In this step the algorithm determines which cluster each data point belongs to based on proximity
		- In this example we go through C
			- _Example for Point C:_ * $d(C, C1) = \sqrt{(4-1)^2 + (3-0.7)^2} = 3.78$
			- $d(C, C2) = \sqrt{(4-2)^2 + (3-0.7)^2} = 3.05$
			- Then we assign the data point to the nearest cluster centre
				- Since $d(C, C2) < d(C, C1)$, Point **C** is assigned to **Cluster 2**.
			- Initial Membership Results
				- At the end of all this we have cluster 1 with point A
				- Cluster 2 contains B,C,D
	- ![](<../Photos/Pasted image 20260424114629.png>)
	- The picture just shows the result so what clusters the points belong to
	- ![](<../Photos/Pasted image 20260424114738.png>)
	- After all points have a membership, the original (random) cluster centers are no longer used. They must be moved to reflect the actual data in each group 
	- Recalculation: The new centre for each cluster is found by averaging the coordinates of all points currently assigned to that cluster
		- **New C1 Centre:** Since only Point A is in C1, the centre moves directly to the coordinates of A
		- **New C2 Centre:** Calculated as the average of points B, C, and D.
	- So now we can see Center 2 moves toward the middle of its three assigned points B,C,D
	- So now we do this again
		- ![](<../Photos/Pasted image 20260424115734.png>)
		- We calculate the distances of each point and what cluster they belong to
		- Notice now that B is closer to c1 now 
		- ![](<../Photos/Pasted image 20260424115909.png>)
		- Then we average again all the points that belong to each cluster to figure out the centre
		- Then we stop when there is no change in membership for any cluster
			- ![](<../Photos/Pasted image 20260424120059.png>)
	- #### Summary
		- ![](<../Photos/Pasted image 20260424120200.png>)
		- So we go through the full thing again
		- ##### Phase 1
			- Define k - Pre-determine the number of clusters
			- Select metric: Choose a distance (or similarity) measure, such as Euclidean distance
			- Initialization: Select k initial cluster centre points randomly
		- ##### Phase 2
			- Then we perform this iterative cycle
				- Calculate distances -> Determine the distance between every data point and each of the current k cluster centres
				- Assign Membership -> Assign each data point to its nearest cluster centres
				- Update Centres (Averaging) -> Calculate new coordinates for each cluster by taking the average of all data points currently assign to that cluster
				- Go back to step 1. This process only stops when there is no change in the membership of any cluster
			- May need to do this in the exam by hand for say 5 points 
- #### More examples on this
	- So she goes through some examples with the iris samples with different k and different iterations decided not to include them in these notes but you can take a look so insights from this were
		- Over clustering
			- When the cluster number is increased to k=6 with 1000 iterations the algorithm manages to maintain separation but begins to break down the natural classes into smaller potentially less meaningful clusters
		- A major takeaway of two different k=6 results both with 1000 iterations is that they produced different outcomes
			- The only difference between the two runs was the initial cluster centre initialization
			- The conclusion was that the K-means algorithm is highly sensitive to its starting point
			- Since the very first membership assignments are based entirely on the distance to the initial random centres a vastly different start can lead the algorithm toward a different clustering result 
- #### Comments of K means
	- ![](<../Photos/Pasted image 20260424125932.png>)
	- K means may feel like an iterative process but it is mathematically designed to minimize a specific objective function
		- Its goal is to minimize within-cluster sum of squares and the formula is 
			- **The Formula:**

$$\min_{\text{cluster membership}} \sum_{i=1}^{K} \sum_{p \in \text{cluster } i} d^2(\mathbf{x}_p, \mathbf{c}_i)$$

- - $\mathbf{x}_p$: Data point vectors.
- $\mathbf{c}_i$: The center vector (centroid) of cluster $i$.
- The algorithm seeks the optimal cluster membership that makes the total squared distance between all points and their assigned centres as small as possible
- In Big O its formalised as 
	- O(TKN)
	- - **$N$**: Total number of data points.
	- **$K$**: Number of clusters.
	- **$T$**: Number of iterations required to reach convergence.
	- In the real world the number of clusters K and iterations T are much smaller than the total number of data points N making it relatively efficient for large datasets
- Convergence
	- The iterative process always converges. It will not loop infinitely, it will eventually reach a state where assignments stop changing
	- While it always stops it may not stop at the best possible mathematical solution which is the global min since it is sensitive to initialization it may converge to a local minimum 

- ![](<../Photos/Pasted image 20260424130753.png>)
- A few challenges the algorithm faces
- Dependence on Human Decisions
	- Initialization Sensitivity: As previously observed, the final result is highly dependent on the random starting positions of the cluster centres
	- We must pre specify the K
- Sensitivity to Noise and Outliers
	- - **Mechanism:** K-means works by averaging the coordinates of points to update the center.
	- **The Problem:** Because it relies on **average distance**, a single outlier (a data point far from the main group) can pull the cluster center significantly away from the dense part of the cluster, distorting the results.
- Handling Complex Data patterns
	- Standard K means is best at identifying blobs or clusters but it struggles with 
		- Non-Spherical shapes -> When data forms the shapes in the slide k-means often fails to capture the natural grouping
		- In these cases the choice of distance measure becomes vital
			- You may need a special distance measure 
			- Find the correct subspace where euclidean distance makes sense
- ![](<../Photos/Pasted image 20260424131357.png>)
- Unlike K Means which produces a single flat set of clusters hierarchical clustering procudes a tree of clusters often called dendrogram
	- Nested partitions -> The results are organized layer by layer, with smaller clusters nested inside larger ones 
	- No predefined K -> One of its primary advantages mentioned is that you do not need to know the number of clusters in advance. The algorithm partitions the data sequentially and you can decide where to cut the tree later
- Two strategies -> To directional approaches to building this hierarchy
	- Agglomerative - Bottom up strategy
		- Starting point -> Every individual data point is treated as its own separate cluster (Called an atomic cluster)
		- The process -> The algorithm will then iteratively merge these atomic clusters into larger and larger groups
		- Ending point -> Eventually all data points are merged into one single massive cluster
	- Divisive (Top-Down Strategy)
		- Starting point: All data points in the set are treated as one single cluster
		- The process: The algorithm will then iteratively divide this big cluster into smaller and smaller subgroups
		- Ending point -> The process continues until every individual data point becomes its own single cluster.
- ![](<../Photos/Pasted image 20260424132153.png>)
- Here we see the Dendrogram (Cluster tree) -> Provides a complete history of every merge or division that occurred during the clustering process
	- - **Leaves:** Each individual data point (e.g., $a, b, c, d, e$) starts as a leaf. In Step 0 of a bottom-up approach, each leaf is its own "atomic" cluster.
    
	- **Nodes/Branches:** As the process moves forward, branches merge at "nodes," representing the creation of a new, larger cluster containing the combined points.
	    
	- **Root:** The final point where all data points are merged into one single cluster ($abcde$).
	- Here we see depending if we start on the left or on the right if we apply the bottom up or top down approach 

- #### Example of Agglomerative Algorithm

- ![](<../Photos/Pasted image 20260424132549.png>)
- We use an example of six data points A through F in a 2D space to demonstrate how the bottom up strategy begins
- Each point is defined by their x1,x2 coordinates 

- ![](<../Photos/Pasted image 20260424132646.png>)
- Before the grouping begins the algorithm must quantify the relationship between every pair of points using a distance measure here its euclidean
	- - **Structure:** A $6 \times 6$ matrix where both rows and columns represent the individual data points.
    
	- **Diagonal of Zeros:** The diagonal values are always $0.00$ because the distance from any point to itself is zero.
	    
	- **Symmetry:** The matrix is symmetric because the distance from $A$ to $C$ is the same as the distance from $C$ to $A$ (the measure is commutative).

- ![](<../Photos/Pasted image 20260424132836.png>)
- The core of this is the starting state so notice how every single data point is treated as its own separate cluster
- Cluster count -> With 6 data points, the algorithm begins with 6 clusters 
- The between cluster matrix (M): Because each cluster currently only contains one point the matrix representing the distances between clusters M is identical to the point to point distance matrix D
	- So at the start M = D and then as we merge M is updated
- #### We show the sequence of merges
- ![](<../Photos/Pasted image 20260424133641.png>)
- The algorithm scans the current between-cluster distance matrix (M) to find the smallest value excluding the diagonal zeros
	- Here the smallest distance between clusters is 0.5 which represents the distance between cluster 4 and cluster 6
	- So we merge into a new cluster D,F

- ![](<../Photos/Pasted image 20260424133739.png>)
- Once a merge occurs, the matric must be updated because the two individual clusters have been replaced by one combined group. This requires calculating the distance between the new cluster and all remaining clusters
	- The lecture specific using the single link measure between any two points in different clusters
- ![](<../Photos/Pasted image 20260424133856.png>)
- Here we go through an example to find the distance between the new cluster $\{D, F\}$ and Cluster $\{A\}$
- $$d(\{A\}, \{D, F\}) = \min\{d(A, D), d(A, F)\}$$
- We look at the original distance matrix and compare distances $d(A, D) = 3.61$ and $d(A, F) = 3.20$.
- The new distancer is 3.20

- ![](<../Photos/Pasted image 20260424133919.png>)
- We then repeat this process with all the other clusters so
	- - **Compared with B:** $d(\{B\}, \{D, F\}) = \min(d(B, D), d(B, F)) = \min(2.92, 2.50) = \mathbf{2.50}$
	- **Compared with C:** $d(\{C\}, \{D, F\}) = \min(d(C, D), d(C, F)) = \min(2.24, 2.50) = \mathbf{2.24}$
	- **Compared with E:** $d(\{E\}, \{D, F\}) = \min(d(E, D), d(E, F)) = \min(1.00, 1.12) = \mathbf{1.00}$


- ![](<../Photos/Pasted image 20260424133936.png>)
	- Then we look at all the clusters again and find the closest ones and in this case its between A and B.
	- And then we replace all the values again so you calculate the distance between
		- - **Distance to {C}:**
		    $$\min(d(A,C), d(B,C)) = \min(5.66, 4.95) = \mathbf{4.95}$$
		- **Distance to {D,F}:**
				    $$\min(d(A,\{D,F\}), d(B,\{D,F\})) = \min(3.20, 2.50) = \mathbf{2.50}$$
		- **Distance to {E}:**
	    $$\min(d(A,E), d(B,E)) = \min(4.24, 3.54) = \mathbf{3.54}$$
- ![](<../Photos/Pasted image 20260424133957.png>)



- As an exercise It says to complete the process ourselves


- ![](<../Photos/Pasted image 20260424163221.png>)
- The final output of the Agglomerative algorithm is a Dedrogram -> cluster tree. Its far more informative than a standard flat cluster because it records the entire hisotry of the merging process
	- - **Lowest Level (Initial Merges):** D and F are merged first because they have the smallest distance (**0.50**).
	- **Second Merge:** A and B are merged at distance **0.71**.
	- **Sequential Merging:** The tree continues upward:
	    - $\{D, F\}$ is merged with $E$ at distance **1.00**.
	    - $\{D, F, E\}$ is merged with $C$.
	    - Finally, the two large remaining groups are merged into a single root containing everyone.
- #### Lifetime of a cluster
	- The lecture introduces "lifetime" as a measure of how stable or distinct a cluster is before it is absorbed into a larger group
		- Definition -> The distance difference between when a cluster is created and when it is merged (and thus died)
			- - **Calculation Example:** * Cluster $\{D, F\}$ was **created** at distance **0.50**.
			    - Cluster $\{D, F\}$ was **merged** into a larger group (with $E$) at distance **1.00**.  
			    - **Lifetime of $\{D, F\}$** $= 1.00 - 0.50 = \mathbf{0.50}$.
- #### Extracting Clusters
	- While the algorithm produces a tree, you often need flat clusters like the result of k means for a final analysis
		- The freedom to cut -> You can produce a flat clustering result by choosing a specific horizontal "cut" line across the dendrogram
		- The height at which you choose to cut the tree is your hyperparameter
		- Cutting the tree lower will result in more clusters
			- Cutting the tree higher will result in fewer clusters
		- **Equivalent to $K$:** Choosing where to cut the tree is the hierarchical equivalent of deciding the cluster number ($k$) in K-means.
		- ![](<../Photos/Pasted image 20260424165229.png>)
- ![](<../Photos/Pasted image 20260424165445.png>)
- #### Full implementation
	- The Agglomerative (Bottom-Up) algorithm is summarized in three core steps:

	- **Step 1: Distance Calculation ($D$):** Calculate the distance matrix between all individual data points.
	    
	- **Step 2: Initialization ($M$):** Set each individual data point as its own cluster. At this initial stage, the between-cluster distance matrix ($M$) is equal to the point-to-point distance matrix ($D$).
	    
	- **Step 3: Iterative Merging:** Repeat the following until only one single cluster remains:
	    
	    - **Merge** the two closest clusters.
	        
	    - **Update** the between-cluster distance matrix ($M$) using the chosen cluster distance measure (e.g., single-link, complete-link).
- #### Some drawbacks
	- While the dendrogram provides more information than K means, the algorithm has specific limitations
		- - **Distance Measures:** The results are highly dependent on the chosen point-to-point distance and the cluster-to-cluster distance measure.
    
		- **Noise and Outliers:** Like K-means, it is sensitive to noise. Depending on the measure (like single-link or complete-link), outliers can significantly distort the shape of the tree and the resulting clusters.
	- Computational Efficiency
		- **Complexity:** The algorithm is mathematically described as having a complexity of **$O(N^2 \log N)$**, where $N$ is the number of data points.
		- Its slower than K means 

- ![](<../Photos/Pasted image 20260424170036.png>)
- We go into some different clustering algorithms categorized by their design philosophy
	- Centroid-based Clustering
		- - **Philosophy:** Represents a cluster by a central vector (a "center").
    
		- **Mechanism:** It manipulates the distance between individual data points and these cluster centers.
		    
		- **Key Example:** **K-means**.
	- **2. Hierarchical Clustering**
		- **Philosophy:** Groups objects into a tree structure rather than a flat partition.
		    
		- **Mechanism:** Uses sequential merging (agglomerative) or dividing (divisive) to create nested layers.
		    
		- **Key Example:** **Agglomerative clustering**.
	-  **3. Distribution-based Clustering**
		- **Philosophy:** Rooted in a **probabilistic sense**. It assumes that objects belonging to the same cluster follow the same statistical data distribution.
		    
		- **Mechanism:** Calculates the probability of a point belonging to a specific distribution.
		    
		- **Key Example:** **Gaussian Mixture Model (GMM)** clustering.
	- **4. Density-based Clustering**
		- **Philosophy:** Defines clusters as areas where data points are highly concentrated.
		    
		- **Mechanism:** Identifies "dense" areas where many points are located close together and treats sparser areas as noise or boundaries.
		    
		- **Key Example:** **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise).
- ![](<../Photos/Pasted image 20260424170603.png>)
- #### Challenge of Validation
	- Because clustering is an **exploratory analysis**, there is often no "concrete answer" or benchmark to determine if a result is correct. Unlike classification, where success is easily measured against labels, clustering requires specific metrics to determine if the resulting groups possess "good" properties.
- #### Internal Evaluation 
	- Internal criteria validate clusters using only the data itself without any external information or labels.
		- This approach relies on "common sense" patterns of what a healthy cluster should look like
	- Common sense properties
		- **Separability:** Clusters should be well-separated from each other. If clusters are all mixed together, the result is likely "rubbish."
		- **Compactness:** Points within a single cluster should be close together. A "compact" cluster is generally viewed as better than a "loose" cluster.
	- Cluster size is not a common sense property
- #### External Evaluation
	- External criteria validate clusters by comparing them against an **external benchmark** or **"ground truth."**
	- You compare your resulting clusters with a predefined set of classes to see how well they match
	- - **Application Scenario:** Even if you have classification data with known labels, you might choose to perform clustering on the feature vectors to see if the data naturally forms "cohorts" in the feature space.
	- **The Comparison:** After the clustering is done, you use the known labels (external ground truth) to examine and validate the quality of the clustering output.
		- Check this when revising
- ![](<../Photos/Pasted image 20260424171415.png>)
- These sort of formalize the common sense goals of compactness and separation
- For a good cluster we want two things
	- - **High Compactness:** Points within the same cluster should be as close to the cluster centre as possible.
	- **High Separation:** Different clusters should be spread out far from each other in the data space.
- Mathematical measures
	- Within-Cluster Variance (SSW)
	- Calculation -> The sum of the squared distances between each point ($\mathbf{x}_p$) and its assigned cluster center ($\mathbf{c}_i$).
	- Math form is -> $$SSW = \sum_{i=1}^{K} \sum_{p \in cluster_i} d^2(\mathbf{x}_p, \mathbf{c}_i)$$
	- You want this to be small
	- Between-cluster Variance (SSB)
		- The sum squared distances between each individual cluster center and the global center of the entrie dataset weighted by the number of points in that cluster
			- $$SSB = \sum_{i=1}^{K} n_i d^2(\mathbf{c}_i, \mathbf{c})$$
			- **Goal:** You want this value to be **large** (indicating clusters are spread out across the space).
	- F-ratio Index
		- This index combines both measures into a single ratio to evaluate the overall quality of the clustering result
			- $$F = K \frac{SSW}{SSB}$$
			- To achieve high quality you generally want to minimize this ratio
				- small $SSW$ divided by a large $SSB$).
		- #### Some notation
			- - **$n_i$**: Number of data points in cluster $i$
			- **$\mathbf{c}_i$**: Cluster center (mean of points in cluster $i$).
			- **$\mathbf{c}$**: Whole data center (mean of all data points in the entire set).
	- #### Selecting Cluster number
		- In practice, these metrics are essential for deciding the "natural" number of clusters ($k$) when it isn't known in advance.
			- **The Strategy:** Run the clustering algorithm multiple times using **different values of $k$**.
			- **The Selection:** Measure the $F$-ratio (or $SSW/SSB$) for each result. The value of $k$ that yields the tightest and most separated clusters (the best ratio) is chosen as the most **sensible cluster number**.
- From this point review properly as notes havent been checked well
- ![](<../Photos/Pasted image 20260424172224.png>)
- External validation occurs when you have access to **ground truth class labels** (pre-existing categories) for your data points. You then compare your **Cluster IDs** (assigned by the algorithm) against these **Class IDs** (the actual labels).
- A good cluster should be pure or "clean"
	- Clean Cluster: A cluster that contains examples mostly from the same class
	- Bad Cluster: A cluster that contains a mix of many different classes so in the table above cluster 1 is impure because it contains a car, a plane and a bird.
- Challenegs
	- Review this
	- - **Arbitrary ID Assignment:** Cluster IDs are assigned randomly by the computer. A "permutation" (changing the names of Cluster 1 to Cluster A and Cluster 2 to Cluster B) results in the same mathematical partition, making direct matching difficult.
	    
	- **Different Partition Sizes:** The number of clusters found by the algorithm might not match the number of classes in the ground truth (e.g., finding 5 clusters for 3 actual classes).
	    
	- **Finding Correspondences:** Identifying exactly which cluster is _supposed_ to represent which class is not straightforward.


- ![](<../Photos/Pasted image 20260424173113.png>)
- ![](<../Photos/Pasted image 20260424173257.png>)


	- ## **1. Core Concept: Pairwise Agreement**

The Rand Index (proposed in 1971) doesn't just look at individual points; it looks at **pairs** of data points to see if the algorithm and the ground truth "agree" on how they should be grouped.

### **The Agreement/Disagreement Table**

For every possible pair of points in your dataset, there are four possible outcomes:

- **$a$ (Agreement):** Both the ground truth and your algorithm put the pair in the **same** group.
    
- **$d$ (Agreement):** Both the ground truth and your algorithm put the pair in **different** groups.
    
- **$b$ (Disagreement):** The ground truth says they are in the same class, but your algorithm split them into different clusters.
    
- **$c$ (Disagreement):** The ground truth says they are in different classes, but your algorithm put them in the same cluster.
    

> **Rule of Thumb:** A perfect match means $a$ and $d$ are large, while $b$ and $c$ are zero.

---

## **2. The Rand Index Formula**

The index is the ratio of "agreements" to the total number of pairs:

$$Rand = \frac{a + d}{a + b + c + d}$$

- **Result:** A value between **0 and 1**.
    
- **Interpretation:** **1** indicates a perfect match with the ground truth; **0** indicates total disagreement.
    

---

## **3. The Advanced Calculation (Contingency Table)**

The second slide shows how to calculate these values ($a, b, c, d$) more efficiently using a **contingency table** (matrix).

- **The Table:** $n_{ij}$ represents the number of data points that are simultaneously in **Cluster $i$** and **Class $j$**.
    
- **The Equations:** The complex summation formulas provided are "shortcuts." They allow a computer to calculate $a, b, c,$ and $d$ directly from the counts in the table rather than manually checking every single pair of points one by one.