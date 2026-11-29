
## Lecture
- Today we learn about the simplest machine learning algorithm which is k-nearest neighbour
- #### Bit of history
	- ![](<../Photos/Pasted image 20260215182607.png>)
	- Long history of KNN dates back a long time ago not important
- #### Example of KNN classification
	- ![](<../Photos/Pasted image 20260215182709.png>)
	- Here is the concept
		- $x_i$ (The Features): This is physical stuff about students in the example he gave things like wearing a yellow jacker, brightness of clothes, height
		- $y_i$ (The Class Label): This is the category assigned them to Group A vs Group B
		- "The machine" looks at the features of x and decides which label y they belong to
		- #### Main steps
			- Feature extraction - What is going to be the feature?
				- We represent them as feature vectors $x_i \in \mathbb{R}^d$
					- if d = 2 then two features and the machine can plot on the map
			- The neighbourhood rule
				- Depending on what k is but the core rule is that similar things are close to each other so
				- A new student walks in
				- The machine looks around at the k students closest to the new person
				- **Vote:** If 2 are wearing yellow jackets and 1 is not, the machine classifies the new student as a "Yellow Jacket wearer
		- We use this example to examine the full machine learning pipeline with a really easy example like the hello world of machine learning 
- ### Iris Classification
	- ![](<../Photos/Pasted image 20260215184045.png>)
	- Here is another big example
	- The experience E: Stored data
		- The samples so 150 samples
		- The classes are _Setosa_, _Versicolour_, and _Virginica_.
		- The features are **sepal length** and **petal width**.
	- The Task T: Prediction
		- Predict the flower type of a brand new sample
		- Look at the black dot and ask which class is this new sample
	- Feature space
		- 2 dimensional feature vector
			- Just means we use two measurements (Sepal Length on the X-axis and Petal Width on the Y-axis) to create a map.
			- In another example having glasses was one dimensional you either have them or not
- ### KNN Classification rule
	- ![](<../Photos/Pasted image 20260215184620.png>)
	- The setup (training)
		- The data: You start with a set of samples that already have names or class labels
		- Feature space: Each sample is placed on a map (feature space) based on its charactersitics - depending on the example
	- The decision process (testing)
		- When a new test point ($x_{te}$) the machine follows these steps
			- **Measure Distance:** It calculates the distance between the new point and _every_ single point in the training set ($x_{tr}$).
			- **Sort:** It ranks all those training points from "closest" to "furthest".
			- **Select $k$:** It picks the top $k$ closest people (neighbours).
			- **Majority Vote:** It looks at the labels of those $k$ neighbours. Whichever label is the **most common** becomes the prediction for the new point
	- Slide
		- In the slide where k = 3
		- We see that + is the most common and so the machine assigns the new point to + because of this
	- #### Example with flower
		- ![](<../Photos/Pasted image 20260215185146.png>)
		- Here is an example of our training samples that have been classified already before we get to the test stage
		- ![](<../Photos/Pasted image 20260215185212.png>)
		- We introduce three new points that we need to classify and each triangle on the map is based on the features **sepal length** and **petal width**. Are they class1 or class2?
		- ![](<../Photos/Pasted image 20260215185224.png>)
		- For one triangle we calculate the distance to every single one of the 9 training samples 
		- ![](<../Photos/Pasted image 20260215185236.png>)
		- Then we sort all the distances and here k=1 so we find the shortest distance 
		- ![](<../Photos/Pasted image 20260215185250.png>)
		- Assign the class the shortest one is blue there is no voting since there is only 1 so it turns blue
		- #### Question asked
			- What if a triangle is exactly in the middle of two groups?
				- Sometimes the computer picks one randomly
				- Or you could add more features to differentiate them
		- Lecturer claims everything can be vectorized which means once you turn a person or flowers into a set of numbers you can calculate the distance between them and use this simple neighbour rule to categorize the world
		- ![](<../Photos/Pasted image 20260215185305.png>)
		- You then repeat the process for the other triangles
- ### KNN Regression
	- ![](<../Photos/Pasted image 20260215190407.png>)
	- ![](<../Photos/Pasted image 20260215190801.png>)
	- The main difference here is what the neighbours tell you. In classification they give you a label like a name or group.
	- In regression they give you a number like a price or measurement
	- Still the same stats or coordinates of your data but what changes is the target output $y_i$ is now a continuous numerical value ($y_i \in R^k$).
	- How KNN adapts
		- **Measure Distance:** Find the $k$ nearest neighbours just like before.
		- **Average the Results:** Instead of "Majority Voting" (where the most common label wins), the machine takes the **average** (mean) of the numerical values of those neighbours.
- #### Example of this
	- ![](<../Photos/Pasted image 20260215190902.png>)
	- **The Data:** You have 200 blue circles representing input-output pairs.
	- **The "Secret" Rule:** While we know these are generated by $y = \sin(x)$, the machine **does not know this**. It only sees the "Experience" of where the dots are
	- **Features & Targets:** The input (feature) is the position on the $x$ axis, and the target (output) is the value on the $y$ axis
	- The task
		- - If you give the model a new $x$ (say, $x = 2.5$), it doesn't use a calculator to find the sine.
		- Instead, it looks at the blue circles on the stage that are "standing" at $x$ values closest to $2.5$.
	- How it solves it simply
		- The lecturer notes that while your brain might see a complex physical law, for the model, it is **"super, super simple"**:
		1. **Measure Distance:** Find the training samples ($x_{tr}$) closest to your test input ($x_{te}$).
		    
		2. **Average (Regression Rule):** Since we want a number, the model takes the $y$ values of those $k$ neighbours and calculates their average.
		    
		3. **The Result:** By repeating this for every possible $x$, the model "recovers" the shape of the sine wave just by looking at its neighbours
- #### Example
	- ![](<../Photos/Pasted image 20260215191333.png>)
	- ![](<../Photos/Pasted image 20260215191345.png>)
	- Choose hyperparameter of 3 and the model looks along the x axis for the three training dots closest to 6.0
	- We see that these are $x = 5.7$, $x = 5.9$, and $x = 6.1$.
	- We then take the output values and average them
		- The numbers are on the picture which we get simply by reading y 
	- ![](<../Photos/Pasted image 20260215191358.png>)
	- The result we get given in red
	- The lecturer mentions that
		- Even if you have more than one feature, the process is the same: find the neighbours in that multi-dimensional space and average their values.
	- Feature dependency
		- The model can only make decisions based on the features you provide. If you only give it two features, but a third one is actually important for the prediction, the model's "view" is limited to what it was "given".

	- ![](<../Photos/Pasted image 20260215191956.png>)
	- Is the model reliable for data outside the training range so like x = 25 and the answer is no
	- In machine learning they call it out of distribution: Data outside the known range is considered out of distribution because the model has never seen "Experience" E in that area
	- Extrapolation issues
		- k-NN works by looking at neighbours. If you go far outside the range $[-20, 20]$, the "nearest neighbours" will all be at the very edge of the training set (near $20$ or $-20$), causing the model to just repeat the last known values rather than following the true curve.
	- Generalization?
		- The ability of a model to perform well on this unseen, out-of-distribution data is called **Generalization**.
- ### Regression Example 2
	- ![](<../Photos/Pasted image 20260215192412.png>)
	- Here we see how a complex real world data like a human face is transformed into the feature Vectors ($x_i$) required for machine learning
	- #### Data representation
		- To a machine learning model like K-NN a face is not a "picture" it is a massive list of numbers
		- The features
			- 32x32 pixels so 1024 pixels and each pixel is a single feature
			- Every pixel value is 0-255 representing its grey scale so brightness
			- These 1024 pixels are unrolled into a single long feature vector
				- $x_i \in \mathbb{R}^{1024}$
			- In the picture above that is just one image 
	- #### Face dataset
		- The ORL database of faces is the experience for the model
		- The sample is 400 images so 40 people and 10 images each
		- Since there are 1024 pixels for each image this data exists in a 1024 dimensional feature space
		- While we cant visualise 1024 dimensions like we did with 2D Iris flowers the maths of measuring the distance is the exact same
	- #### How regression applies
		- Classification could be
			- Predicting which of the 40 people is in the image.
		- Regression
			- Predicting a numerical value related to the face, such as the **angle of the head** (pose estimation) or the **age** of the person
	- #### Core logic is the same !!
		- If you have a new face image, the k-NN model finds the "nearest" face images in its 1,024-dimensional memory by calculating which pixel patterns are most similar. It then averages their values (for regression) or takes a majority vote (for classification).
- ### More detail
	- ![](<../Photos/Pasted image 20260215193449.png>)
	- We go into to some detail about how complex information like images and text can be converted into a format that a machine learning model can understand -> The feature vector
	- We use a face completion task
	- #### Image completion (Regression)
		- You are given the left half of a face ($x$) consisting of 512 pixels
		- Guess the right half of the face ($y$), which is the other 512 pixels
		- **The Regression Rule:** The "machine" looks at its database of 400 full faces. It finds the faces whose **left halves** are most similar to your input. It then takes the **right halves** of those neighbours and averages them together to "draw" the missing side of the face
	- ### What is Vectorization
		- Computers cannot see a face or video they can only process vectors
		- **Pixels to Vectors:** He explains that if you have a grid of pixels (P11, P12, etc.), you "stack" or "unroll" them into one long line of numbers.
		- Face vector
			- A 32x32 image becomes one single vector with 1024 dimensions so like (x1, x2 .... x1024)
		- Same thing applies to video and language
		- The point is the data is always compacted into a huge matrix of numbers 
	- ![](<../Photos/Pasted image 20260215194601.png>)
	- ![](<../Photos/Pasted image 20260215194826.png>)
	- ![](<../Photos/Pasted image 20260215195049.png>)
	- The setup here (The Experience E)
		- This set includes five full images (both left and right sides) for each of the 40 different people in the database
		- Vectorization: Each $32 \times 32$ image is treated as a collection of **1,024 pixels**. The first 512 pixels (the left side) act as the input features ($x$), and the remaining 512 pixels (the right side) act as the target output ($y$)
	- The task
		- You provide the model with a "Query Input" a new face where only the **left 512 pixels** are visible.
		- The model compares the euclidean distance between pixels of this new left face and all the left faces in the 200 image training set
	- Prediction rule - 3NN
		- The model identifies the **3 most similar left faces** from the training set.
		- To create the missing right side, the model takes the **average** of the right-side pixels from those three nearest neighbours.
		- These averaged pixels are used to "complete" the image, providing an estimate for the missing $y$ variables.
- ### Regression Example 2
	- ![](<../Photos/Pasted image 20260215195245.png>)
	- When we move to more test images, the predictions become less accurate as they look slightly off
	- The limitation
		- **High Dimensional Space**: Calculating distance between 1,024 pixels (high dimensional space) may not be enough to capture the true "essence" of a face
		- Using raw pixels as features is a very simple approach because pixels are just brightness numbers but dont "know" about things like eye shape or nose positioning  etc
	- #### Instance based learning
		- ![](<../Photos/Pasted image 20260215195821.png>)
		- KNN is a representative of instance based learning where predictions are made based on the similarity of a query to its neighbours in the training set and the process is broken down into three essential questions
			- How do we compute the distance
				- You must decide how to measure similarity between vectors as an example comparing the left-side pixels of the query face to the training faces)
			- How to choose the numbers of neighbours k
				- This is a **hyperparameter**. While it can be assigned (like choosing 3 or 4), a designer can also "sweep" through many values to find which one works best.
			- How to infer the output
				- Once neighbors are found, you must decide how to combine their information. In the regression (face) example, this is done by **averaging** the outputs of the identified neighbors
		- #### Importance of hyperparameters
			- Feature selection and the number of neighbours (k) are hyperparameters that depend on the expertise of the system designer
				- He notes that choosing $k$ is relatively straightforward because you can simply test different values (1, 2, ... 1,000) and compare performance
				- he emphasizes that the **features** are the real "hypothesis" or constraint the model can only make decisions based on what you choose to measure (like raw pixels)
		- While K-NN steps are natural and easy to follow the quality of the features determines the performance of the task
			- He introduces **Representation Learning** as the next stage of the course: a research area dedicated to automatically picking or constructing the best features to represent data
- ## Part 2 of Lecture
	- #### Few questions people had
		- Feature enginerring
			- In this lecture we assigned the features like sepal length and petal width because he acted as the expert biologist who knows they are important
			- A deeper field is called feature engineering 
				- Humans want to design their own ways to look at data
				- You can decide to transform your data instead of using length you use length squared or cubed or the sum of multiple things
		- The equal distance problem
			- what happens if a new data point is exactly the same distance from two different groups (e.g., a point perfectly between a red and blue cluster).
				- In a controlled classroom setting, he "will not allow this to happen" to keep things clear.
				- If a tie happens, it is a sign that your **features are not rich enough**.
		- Limits of visualisations
			- lecturer admits that he is sticking to **two features** solely for "visualization purpose" so students can see the data on a 2D graph.
			- Although we cannot see it the math of KNN handles it perfectly
- ![](<../Photos/Pasted image 20260215202208.png>)
- #### Distance Measure
	- ![](<../Photos/Pasted image 20260215202313.png>)
	- How do we decide how close or similar something is? -> Using distance measure
	- Euclidean distance standard
		- **For a 2D Space:** It calculates the distance between two coordinates $(x_1, y_1)$ and $(x_2, y_2)$ as the "triangle" hypotenuse
		- For higher dimensions we sort of just repeat the formula 
			- $$d(\mathbf{p}, \mathbf{q}) = \sqrt{\sum_{i=1}^{d} (p_i - q_i)^2}$$
			- For the nearest face we did it for the 512 pixels on the left side
		- Minkowski Distance: The General Rule
			- Basically like euclidean distance but if you look at the formula its like euclidean but more general so if we set t = 2 then they are the same but if we set it to 1 we city bloc distance
		- City block distance?
			- - To get from one intersection to another, you cannot walk through buildings in a straight diagonal line (the **Euclidean distance**).
    
			- Instead, you must walk along the streets, traveling horizontally (east-west) and then vertically (north-south).
			    
			- The total distance you walk is the **City block distance**.
- #### Similarity Measure
	- ![](<../Photos/Pasted image 20260215203303.png>)
	- Instead of thinking how far apart two points are we think how much do two vectors point in the same direction which can sometimes be more useful
	- #### Inner product
		- If you have two vectors p and q you multiply their corresponding elements and sum them up and we can represent that calculation using some linear algebra terminology
	- #### Cosine similarity
		- The problem with the inner product alone is that its affected by the length (magnitude) of the vectors to fix this we use cosine similarity
		- You take the inner product and divide it by the length of each vector
			- The denominator squashes the result to a range between maybe 0 and 1
		- Geometric view
			- This measures the angle between vectors
				- If the angle is 0 the cosine is 1 so max similarity
				- if the angle is 90 the cosine is 0 so no similarity
		- Converting cosine back to distance
			- $$d(\mathbf{p}, \mathbf{q}) = 1 - s_{\text{cos}}(\mathbf{p}, \mathbf{q})$$
			- High similarity should be a low distance
			- If the two things were identical their distance is s0
- ### Training Samples in k-NN
	- ![](<../Photos/Pasted image 20260215204528.png>)
	- We go back to the training phase of k-NN which is simply gathering and storing data and he explains that data points are samples from a distribution
	- #### Distribution problem
		- Every data point is a numerical representation of a real-world thing (like a human face). In a perfect world, you would have an infinite number of samples to represent the entire "universe" of possible faces.
	- #### Insufficient information
		- Small datasets lead to poor results because they don't provide enough information to accurately describe the underlying distribution. For example, 40 to 80 face samples aren't enough to represent every possible human face.
	- #### Trade offs
		- While more data improves the "description" of the distribution, it also significantly increases the **time and memory costs** required for the model to function.
	- #### Impact of noise
		- Large amounts of noise make it impossible to differentiate between classes. If a face image is corrupted by noise, the model can no longer "see" the face to perform regression or classification.
		- f a dataset is full of random sentences or corrupted images, the resulting machine learning model will be inaccurate.
	- #### Training and hyperparameters
		- The training phase involves investigating two main variables
			- **The neighbouring number $k$**: This is a **hyperparameter** that determines how many neighbouring points are used to make a prediction
			- **Effective Training Samples**: Determining how many samples are needed to balance accurate information with computational costs
- #### Example
	- ![](<../Photos/Pasted image 20260215205906.png>)
	- We show how a k-NN model sees the partitions in the world if we apply the 1-NN rule to every coordinate in the map and we create a decision boundary
	- After asking which of the nine training samples is closest to me for every point we colour in the map which shows which area is owned by which colour
	- As a result we a get a space which is divided into distinct red and blue regions 
	- Non linear separation boundaries
		- Unlike some models that can only draw a straight line to separate groups, 1-NN creates a complex, jagged, **nonlinear boundary** (highlighted by the black line in the second image).
	- #### Testing it using 60 new samples
		- ![](<../Photos/Pasted image 20260215210447.png>)
		- When we test 9 out of the 60 are predicted wrong which means the 9 training samples are not good enough to summarise the data distribution 
	- #### What if we use more than 9 training samples
		- ![](<../Photos/Pasted image 20260215210638.png>)
		- We have different boundaries here and if we test
			- ![](<../Photos/Pasted image 20260215210719.png>)
			- We get slightly better results
- ### 3-class 1-NN example
	- ![](<../Photos/Pasted image 20260215210810.png>)
	- Not much to note apart from the fact how having insufficient data can lead to the incorrect data distribution and then if we test
		- ![](<../Photos/Pasted image 20260215210921.png>)
		- We see the obvious difference 
		- He goes on about how having more training samples does not always needs to better testing results if our sampling strategy does not cover all the distributions
- #### Key example
	- ![](<../Photos/Pasted image 20260215211828.png>)
	- #### When is more data helpful?
		- the lecturer notes that under specific assumptions, increased volume does help:
			- **In-Distribution" Data**: In the regression example ($-20$ to $20$), having 250 training samples provides more information than 50 samples because the data stays within the correct range.
			- **Clean Data**: If the data is "clean" (lacking noise), more samples will generally lead to better predictions
	- #### When can noise become an issue
		- Overfitting occurs when a model works "specifically very well on the training sets" but fails when tested against new, unseen data.
		- If a model is trained on noise, it might expand its classification regions incorrectly based on random errors.
		- Because the model "memorizes" the noise rather than the underlying truth, it ultimately makes wrong decisions based on wrong observations.
	- An example of this is given in the picture
- #### Neighbour numbers K
	- ![](<../Photos/Pasted image 20260215212431.png>)
	- #### Hyperparameters vs Model parameters
		- model ->These are variables the model learns on its own from the data (like the weights in a linear system)
		- Hyperparameters -> These are settings that **you** (the designer) must choose _before_ training begins. In k-NN, the most famous hyperparameter is **$k$** (the number of neighbours)
		- Model selection -> This is the process of trying different hyperparameters (e.g., $k=1, 2, 3, 4, 5$) and comparing their accuracy to "select" the best version of the model.
	- #### Art of choosing K
		- **Avoid Even Numbers:** In binary classification (Yes/No), don't use an even $k$. If $k=2$ and one neighbour says "Red" while the other says "Blue," the model can't make a decision
		- **Small $k$ (e.g., $k=1$):** This makes the model very sensitive to **noise**. You might end up "modelling the noise" instead of the actual pattern
		- **Large $k$:** This makes the model too "blurry." If $k$ is too high, you start including neighbors from different classes that don't belong, which ruins the prediction
	- #### Some advanced stuff
		- ![](<../Photos/Pasted image 20260215213234.png>)
	- Ways to find the best hyperparameters are covered in further lectures


	- #### Examples
		- ![](<../Photos/Pasted image 20260215213342.png>)
		- Examples so when k is small
			- If $k$ is too low (like $k=1$), the model is overly sensitive to **noise** in the training data. This can lead to **overfitting**, where the model works perfectly on training samples but fails on new data because it "memorized" random errors.
		- When k is large
			- **$k$:** If $k$ is too high, the "neighborhood" becomes so large that it starts to include too many samples from **other classes**. This makes the decision boundary too "blurry" and less accurate
		- Hyperparameter selection
			- Finding the best value for $k$ is called **model selection**. For binary classification, it is often best to choose an **odd number** for $k$ to avoid "tie-breaks" where both classes have an equal number of neighbors.
	- #### More examples
		- ![](<../Photos/Pasted image 20260215213726.png>)
		- ![](<../Photos/Pasted image 20260215213920.png>)
- #### Too large K examples
	- ![](<../Photos/Pasted image 20260215214137.png>)
	- The lecturer uses a social circle analogy to explain that expanding your "neighbourhood" too far can backfire:

	- **Introducing Noise:** If you include too many neighbours, you start bringing in data points that don't truly belong to your group.
	    
	- **Misunderstanding the Group:** In his analogy, if you expand your network too much, outsiders might misunderstand the "research taste" or integrity of your group because you've included too many irrelevant people (noise).
	    
	- **Regression and Faces:** In the face completion example, a $k$ that is too large includes "wrong faces" in the calculation. This results in an estimated face that looks like "white noise" rather than a clear human image.
- #### Another difference between hyper and model parameters
	- - **Model Parameters ($\theta$):** These have a **principled way** to be solved, which is through **optimization** of the cost function.
    
	- **Hyperparameters (like k):** There is **no principled way** or theory to choose these. They are chosen **empirically**, meaning you find them through **trial and error** (Model Selection).

- #### Neighbour Search Algorithm
	- ![](<../Photos/Pasted image 20260215214712.png>)
	- Here we cover computational efficency of k-NN and how the machine finds those nearest neighbours in a large dataset
	- #### Challenge of Search
		- Because k-NN requires measuring the distance to every single point in the training set to make a prediction, it can become very slow as the dataset grows. This makes **Neighbour Search Algorithms** a very active area of research
		- #### Some approaches
			- **Naive Approach (Brute-Force):** This is a "trial and error" method where the computer simply calculates the distance between the query and **all pairs of samples** and then sorts them. While simple, it is computationally expensive
			- Tree based not assessed
	- The lecturer notes that while these algorithms are complex, they are readily available for use in the real world:

	- **Scikit-learn:** This is a standard Python library that provides pre-built k-NN tools, including efficient search algorithms


- #### Summary
	- ![](<../Photos/Pasted image 20260215215117.png>)
	- Can handle both classification and regression
	- Non parametric -> There is no training in the sense that we have no learned parameters theta that we learn from the data
	- Instance-based: The model is purely the data itself; you calculate the distances and then sort
	- The distance measure is the only algorithm "engine" measures covered in lecture
	- #### Data and performance
		- - **Information Growth**: More data provides more information about the "true distribution" of the data.
		- **No Deterioration**: As long as the data is "nice" (from the true distribution), adding more will not make the model worse, though it might not always make it better if the information is redundant.
		- The downside to more data is the **high memory cost**, as k-NN must store every single training sample to function.


















#### array slicing 
- To grab a specific part of an array you can do 
- B[0:2, 1:3]
	- This will grab row 0-1 and column 1-2

- Quick note on flipr because I didnt know how it works
	- ![](<../Photos/Pasted image 20260211170735.png>)
	- Just flips the rows and then diag gets the main diagonal again
- ![](<../Photos/Pasted image 20260211171132.png>)
- Does it in place so it does not return a list so you call it then print the list but you cant do it all in one

- ![](<../Photos/Pasted image 20260211172656.png>)
- We have component by component multiplication which is where it takes each item and the corresponding item in the other matrix and multiples it and thats the result
- With the @ symbol it does typical matrix multiplication

- ![](<../Photos/Pasted image 20260212110845.png>)
- When you do this its the same as manually creating a loop and doing it numpy will go through each element and perform the operation