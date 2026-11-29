#### Lecture
- This week we cover machine learning models, the basics before we can train a model on certain tasks using data
- To build a what? To make the predictions
	- ![](<../Photos/Pasted image 20260227084712.png>)
- We introduce some general approaches of constructing classification and regression models
- #### We have built one before
	- ![](<../Photos/Pasted image 20260227085129.png>)
	- The machine learning workflow here is that we do a manual version of building a model into four distinct steps
		- The task: We want to perform regression as we want to predict a continuous value here it is force
		- Data Collection: Measuring the weight (force) and the displacement (Distance/X) multiple times to create a dataset of (x,y) coords
		- Model selection (Hypothesis): We decided the linear model is best fit because the data points look like they form a straight line
		- Optiomization - Finding the best parameter in this case the slope k by minimising the distance between the line and the actual points.
	- We want to find a systematic way to choose a model class and optimize parameters to minimize error
- ![](<../Photos/Pasted image 20260227085921.png>)
- This formally breaks down what he already said so
	- Data(X): Referred to as a collection of experience E. In the spring example this was the set of measured force and distance values
	- Model(f): Called the prediction function or target function. It is a function $f(\theta, x)$ that provides answers or solutions to a specific Task T
	- **Parameters ($\theta$):** These are the variables that **control the model's behavior**. In the $F = kx$ example, the parameter $\theta$ is the slope $k$
	- **Objective Function ($O(\theta)$):** This is used to compute a **performance measure ($P$)** of the task. Examples mentioned include Mean Squared Error (MSE), Maximum A Posteriori (MAP), or absolute distance.
- The lecturer defines "Learning" or training as the act of optmiziation and our goal is 
	- - o **minimize the objective function** ($min \ O(\theta)$).
	- In the physics example we used simple observation or empirical calculation in CS we do this mathematically through programming
	- the notation $f(\theta, x)$ is often simplified to just $f(x)$ for brevity.
- #### Classification: Discriminant Function
	- ![](<../Photos/Pasted image 20260227090457.png>)
	- The discriminant function is a mapping function that an input and assigns it directly to a class
	- If the task is identifying pets, the function $f$ takes an image as input and outputs a discrete label, such as "dog" or "cat".
- ![](<../Photos/Pasted image 20260227090948.png>)
- For binary classification the discriminant function can be broken down into two steps
	- Step 1
		- **Construct a real-valued function $f(x)$.** This function takes your input and spits out a continuous number.
	- Step 2
		- **Step 2: Thresholding.** You convert that number into a class prediction using a threshold ($t$).
	- Threshold logic
		- The prediction ($\hat{y}$) is determined by where the output falls relative to the threshold $t$:

$$\hat{y} = \begin{cases} \text{class A,} & f(x) \geq t \\ \text{class B,} & f(x) < t \end{cases}$$
			Often, **$t = 0$** is used
			- The threshold $t$ is considered a **hyper-parameter**, meaning you can adjust it based on your specific task.

- ![](<../Photos/Pasted image 20260227095004.png>)
- Here we use a birds eye view to look at the geometry of these decisions
	- **Level Set:** The set of all input variables where $f(\mathbf{x}) = t$.
	- **Contour Lines:** In 2D space, this level set forms a curve or contour line.
	- **Analogy:** Think of this as **sea level**. The contour line is the shore; everything above sea level (positive) is Class B, and everything below (negative) is Class A.
		- the level set $f(x_1, x_2) = 0$
- #### Classification by Probabilistic Inference
	- ![](<../Photos/Pasted image 20260227095433.png>)
	- Now this another approach to classification which is probabilistc inference so when dealing with more than two classes or quanitfying something uncertain
		- Instead of a simple "yes/no" threshold, this approach calculates the **posterior class probability**denoted as $p(\text{class } k | x)$.
			- **Definition of "Post":** The lecturer explains "post" means "after". It is the probability of a class **after** you have observed the evidence (the input $x$, like an image).
			- **The Goal:** You want to find the most likely class by using the **$\text{argmax}$**.
				- **$\text{max}$** is the highest value.
				    
				- **$\text{argmax}$** is the specific class ($k$) that provides that highest value.
		- Dependency and Bayes theorem - covered in intro to AI if you want to recap
	- ![](<../Photos/Pasted image 20260227100318.png>)
	- Approach one
		- **Discriminant Function:** Maps input directly to a class using thresholding.
		- Linear classifiers with a fixed threshold.
	- Approach 2
		- **Direct Posterior:** Directly constructs the function that calculates the probability of a class given the input.
		- **Logistic Regression**.
	- Approach 3
		- **Generative/Bayesian:** Uses Bayes' theorem to compute the posterior from the likelihood and the prior.
		- **Naïve Bayes Classifier**.
	- Revision from data science
		- - **The Prior ($p(\text{class } k)$):** Your existing knowledge or belief about the probability of a certain class before seeing any new data.
    
		- **The Likelihood ($p(x | \text{class } k)$):** Given a specific class (e.g., a dog), what is the probability that the data ($x$) looks like this image?.
		    
		- **The Posterior ($p(\text{class } k | x)$):** The updated probability of the class _after_ observing the image.
		    
		- **Normalizing Factor ($p(x)$):** Ensuring the probabilities sum to 1; the lecturer notes this is essentially the image itself, which acts as a constant
- #### Non-probabilistic Regression
	- ![](<../Photos/Pasted image 20260227101122.png>)
	- **Definition:** You find a mapping function that directly maps an input ($x$) to an output value ($\hat{y}$).
	- So similar to approach 1 for classification we use a direct fixed calculation
	- We dont deal with likelihoods or any probabilities
- #### Regression by Probabilistic Inference
	- ![](<../Photos/Pasted image 20260227101411.png>)
	- Instead of a single predicted value you estimate the output using the **conditional mean**: $\hat{y} = E_f[f|x]$.
	- **Approach II**: Involves directly modeling the posterior probability $p(f|x)$.
	- **Approach III**: Uses **Bayes' Theorem** to compute the posterior by constructing the **likelihood** $p(x|f)$ and the **prior** $p(f)$.
		- **Prior**: Your initial belief or knowledge about the model.
		    
		- **Likelihood**: The probability of the data occurring given a specific model.
		    
		- **Posterior**: The updated belief about the model after seeing the data.
	- ![](<../Photos/Pasted image 20260524094245.png>)  
- #### Regression using these approaches
	- ![](<../Photos/Pasted image 20260227101953.png>)
	- This is using approach one we have a single point and we calculate using the function like the spring example
	- Its a point estimate so based on this input the answer is this number
	- #### Approach 2,3
		- ![](<../Photos/Pasted image 20260227102058.png>)
		- When we switch to a probabilistic approach the process becomes fancy because you arent just looking for one number you are looking for a distribution of the prediction
			- Distribution over mean
				- Instead of a single point you compute a range of possible values with an associated probability each
				- The conditional mean
					- The most important quantity is the mean estimation or conditional mean. The weighted average of that distribution representing the best bet prediction
				- Uncertainity
					- A wider distribution means the model is less certain about its prediction whereas a narrow distribution means its confident
		- ![](<../Photos/Pasted image 20260227102132.png>)
		- Agian the black x is the conditional mean which is the mean estimation and is the most important quantity
		- We repeat the process
		- ![](<../Photos/Pasted image 20260227102912.png>)
	- ![](<../Photos/Pasted image 20260227102948.png>)
- ## Part 2
	- ![](<../Photos/Pasted image 20260227104159.png>)
	- We start with linear models to illustrate the core differences between determinstic and probabilistic approaches
		- We see this through two primary tasks
			- **Linear Model for Classification**:
				- **Non-probabilistic**: This involves a "separating hyperplane," which is a deterministic boundary that divides data into distinct classes.
				    
				- **Probabilistic**: This uses **logistic regression** to estimate the likelihood of a class membership.
			- This is used to further clarify the distinction between non-probabilistic and probabilistic methodologies.
	- ![](<../Photos/Pasted image 20260227104626.png>)
	- Just going over the same bit
- #### Functions and Notations
	- ![](<../Photos/Pasted image 20260227104753.png>)
	- Single output function
		- This is common for tasks like standard regression (Predicting a single housing price)
		- **Structure**: There is exactly **one output variable** ($\hat{y}$), but there can be **multiple input variables** ($x_1, x_2, \dots, x_d$).
		- - **Feature Space**: The $d$ input features represent a single data point within a **$d$-dimensional space**.
		- **Image Example**: If you are processing an image of a face, you might take all the pixels from the matrix and stack them into one very long vector. This vector serves as your $d$ input features.
	- Multi-Output Function
		- This is often used for complex tasks like multi-class classification.
		- **Structure**: You have **multiple output variables** ($\hat{y}_1, \hat{y}_2, \dots, \hat{y}_c$) and **multiple input variables** ($d$ total).
- #### Functions and Notations
	- ![](<../Photos/Pasted image 20260227105244.png>)
	- We organise multiple varaibles into vectors
		- **Input Vector ($\mathbf{x}$)**: Instead of listing every individual feature $x_1, x_2, \dots, x_d$ (like every pixel in a face image), they are stored in a single vector $\mathbf{x}$. This represents a data point in a $D$-dimensional space.
		- - **Output Vector ($\mathbf{y}$)**: For multi-output functions, output variables $y_1, y_2, \dots, y_c$ are similarly grouped into a vector $\mathbf{y}$.
		- **Notation Style**: In these equations, bold lowercase fonts (e.g., **x** or **y**) represent vectors, whereas standard fonts typically represent individual scalar numbers.
- #### Example 
	- ![](<../Photos/Pasted image 20260227105621.png>)
	- Here we a construct a parametric model like
		- When building a model like the spring example ($F = kx$), the "slope" $k$ is represented by the **parameters ($\mathbf{w}$)**.
		- **Model Parameters ($\theta$ or $\mathbf{w}$):** These variables control the model's behaviour and are the values you want to "learn" during training
	- **Linear Equation:** For multiple inputs, the model is constructed as a linear combination of features:
$$f(\mathbf{x}) = w_0 + w_1x_2 + w_2x_2 + \dots + w_dx_d$$
		- **Simplified Notation:** By storing features in a vector $\mathbf{x}$, the function is written compactly as $f(\mathbf{x})$
- ### Linear model Single ouput
	- ![](<../Photos/Pasted image 20260227110012.png>)
	- In a single output linear model the predicted output is calculated as a weighted sum (linear combination) of the input variables
	- #### Components of linear model
		- **Weights ($w_1, w_2, \dots, w_d$)**: These represent the "slope" or coefficients for each input variable. Training the model involves finding the optimal settings for these weights, which are stored in a vector $\mathbf{w} = [w_0, w_1, \dots, w_d]$.
		- **Bias Parameter ($w_0$)**: This is the intercept point (like '$b$' in $y = kx + b$) and is independent of any input features.
		- **Expanded Vector**: $\tilde{\mathbf{x}} = [1, x_1, x_2, \dots, x_d]$. By adding a '1' at the beginning, the bias $w_0$ can be treated just like any other weight.
		- **Compact Model**: The entire model can then be written as a matrix multiplication: $\hat{y} = \mathbf{w}^T \tilde{\mathbf{x}}$.
			- #### Unfamiliar notation
				- The notation is called Vector dot product
				- We are doing it between the weight vector and the expanded feature vector
				- **$\mathbf{w}$ (The Weight Vector):** This is a column vector containing all the "learnable" parameters. In your spring example, this includes the **bias** ($w_0$) and the **slope/stiffness** ($w_1$).
				- **(The Transpose):** The $T$ exponent stands for **Transpose**. It flips the column vector $\mathbf{w}$ into a horizontal row vector so it can be mathematically multiplied against the input vector.
				- The operation does this
					- When you perform $\mathbf{w}^T \tilde{\mathbf{x}}$, the math performs a "multiply and sum" operation:

							$$\mathbf{w}^T \tilde{\mathbf{x}} = [w_0, w_1] \begin{bmatrix} 1 \\ x \end{bmatrix} = (w_0 \times 1) + (w_1 \times x)$$

#### Store the Data by Vectors/Matrices
- ![](<../Photos/Pasted image 20260227111544.png>)
- To handle many samples at once we stack individual vectors into matrices
	- **Feature Vector ($\mathbf{x}$):** A single list of features for one specific sample.
	- **Feature Matrix ($\mathbf{X}$):** You take $N$ samples and stack them **row by row**. This creates a "data matrix" where each row is a different person or object and each column is a different feature.
	- **Label Vector ($\mathbf{Y}$):** A column vector containing the actual "answers" (labels) for all $N$ samples.
	- One feature is a line two features is a plane and three is a more complex mathematical space and while we visualise using 2D or 3D planes real data lives in high dimensional space
	- #### Column of 1s for expanded feature vector
		- To handle the bias we expand the normal feature vector by appending a constant vector
			- - **The Column of 1s:** You add a column of $1\text{s}$ to the very front of your feature matrix.
			- **Why?** Since $w_0$ has nothing to do with the features, multiplying it by $1$ ensures the bias is added to every single prediction in the dataset.
	- #### Unified Matrix equation
		- **$\hat{\mathbf{Y}} = \tilde{\mathbf{X}}\mathbf{w}$**.
		- **$\hat{\mathbf{Y}}$:** This is now a **vector** of predictions for all $N$ samples at once.
		- **$\tilde{\mathbf{X}}$:** The expanded data matrix (all your samples and features).
		- **$\mathbf{w}$:** The coefficient vector (your learned weights and bias).
		- #### Example
			- **Example (Force = kx):** If you measured $4$ points ($N=4$), your matrix $\tilde{\mathbf{X}}$ would have $4$ rows. Each row would be $[1, \text{distance}]$. When you multiply this by your vector $\mathbf{w} = [w_0, w_1]$, the computer calculates all $4$ force predictions in one single step.
- ## Linear Model: Multi-output
	- ![](<../Photos/Pasted image 20260227112644.png>)
	- When dealing with multiple outputs the complexity increases because you are no longer predicting a single value but a set of them
	- #### From Vector to Matrix
		- The single output vector $\mathbf{y}$ used for $N$ samples expands into an **output matrix $\mathbf{Y}$**.
		- **Dimensions**: This matrix is sized **$N \times C$**, where $N$ is the number of samples and $C$ is the number of output classes or variables.
	- Multi-Output Matrix notation
		- $$\mathbf{\hat{y}} = \mathbf{W}^T \tilde{\mathbf{x}}$$
		- $\mathbf{\hat{y}}$ This is a c-dimensional column vector with all predicted outputs for one sample
		- - **$\mathbf{W}$ (Coefficient Matrix)**: Instead of a single weight vector, you now have a matrix of weights. Its size is **$(d+1) \times c$**, where $d$ (rows) is the number of features (plus the bias) and $c$ is the number of outputs.
    
		- **$\tilde{\mathbf{x}}$ ** A $(d+1)$-dimensional column vector representing the expanded features of your input.
	- Understanding W
		- Each column in the weight matrix $\mathbf{W}$ essentially represents a separate linear model for one of the output variables.
			- **Column 1**: Contains weights ($w_{01}, w_{11}, \dots, w_{d1}$) used to calculate the first output $\hat{y}_1$.
			    
			- **Column 2**: Contains weights ($w_{02}, w_{12}, \dots, w_{d2}$) for the second output $\hat{y}_2$, and so on.
	- ## Example (Not in lecture)
		- Imagine you are predicting both the **Price** ($\hat{y}_1$) and the **Estimated Sale Time** ($\hat{y}_2$) of a house based on its **Size** ($x_1$).
			- **Input Features**: Size ($x_1$).
			    
			- **Expanded Input Vector ($\tilde{\mathbf{x}}$)**: $[1, x_1]^T$ (The $1$ is for the bias).
			    
			- **Outputs**: Price ($\hat{y}_1$) and Sale Time ($\hat{y}_2$).
		- Instead of one set of weights, we have a **Coefficient Matrix** $\mathbf{W}$ where each column is a separate linear model.

			**The Weight Matrix ($\mathbf{W}$):**
			
			$$\mathbf{W} = \begin{bmatrix} w_{01} & w_{02} \\ w_{11} & w_{12} \end{bmatrix}$$
			
			- **Column 1** ($w_{01}, w_{11}$): Weights to predict **Price**.
			    
			- **Column 2** ($w_{02}, w_{12}$): Weights to predict **Sale Time**.
		- When we multiply the transposed weight matrix we do row 1 with column 1 so
			- $$\begin{bmatrix} \hat{y}_1 \\ \hat{y}_2 \end{bmatrix} = \begin{bmatrix} w_{01} & w_{11} \\ w_{02} & w_{12} \end{bmatrix} \begin{bmatrix} 1 \\ x_1 \end{bmatrix}$$

				**This results in two simultaneous equations:**
				
				1. **Price Prediction**: $\hat{y}_1 = (w_{01} \times 1) + (w_{11} \times x_1)$
				    
				2. **Time Prediction**: $\hat{y}_2 = (w_{02} \times 1) + (w_{12} \times x_1)$
		1. Some key key thins
			1. **$\tilde{\mathbf{X}}$** is an $N \times 2$ matrix (a column of 1s and a column of sizes).
				1. In our example we had n as 1 but if n was 2 we would have 2x2 matrix
			2. **$\hat{\mathbf{Y}} = \tilde{\mathbf{X}}\mathbf{W}$** creates an **$N \times 2$ output matrix**, giving you both predictions for every house in your dataset instantly.
- #### His example of multi output
	- ![](<../Photos/Pasted image 20260227114354.png>)
	- Building the Prediction Matrix ($\mathbf{\hat{Y}}$)
		- **Rows ($1 \dots N$):** Each row represents a different **sample** (e.g., a different house).
		- **Columns ($1 \dots c$):** Each column represents a different **output variable** or class (e.g., predicted price, predicted time on market).
			- f you have 100 houses ($N=100$) and you are predicting 2 things ($c=2$), this will be a $100 \times 2$ matrix.
			- - **Sample 1, Output 1:** The predicted price for House 1.
			- **Sample 1, Output 2:** The predicted sale time for House 1.
	- #### Example not in lecture (Multiple)
		- - **The Data ($\tilde{\mathbf{X}}$):** We have 2 houses. We are only using the "Size" feature.
		    - House 1: Size = 1.
		    - House 2: Size = 2
		- **The Models ($\mathbf{W}$):** We are predicting 2 things: **Price** and **Sale Time**.
		- First, we set up our expanded feature matrix (with the column of 1s for bias) and our weight matrix.

**Expanded Feature Matrix ($\tilde{\mathbf{X}}$):
**

$$\tilde{\mathbf{X}} = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}  $$

$$\mathbf{W} = \begin{bmatrix} 10 & 5 \\ 20 & 2 \end{bmatrix}  $$
For the expanded feature each row is a sample so for house 1 we have bias and size and row 2 is bias and size
Then each column of the weights matrix is a linear model so for house 1 the weights are 10,20 and for house 2 they are 5,2
#### Calculations
- #### **For House 1 (Top Row of $\hat{\mathbf{Y}}$):**

	- **Price Prediction:** (Row 1 of $\tilde{\mathbf{X}}$) $\cdot$ (Column 1 of $\mathbf{W}$)
	    $$(1 \times 10) + (1 \times 20) = \mathbf{30}$$
	    
	- **Time Prediction:** (Row 1 of $\tilde{\mathbf{X}}$) $\cdot$ (Column 2 of $\mathbf{W}$)
	    $$(1 \times 5) + (1 \times 2) = \mathbf{7}$$
	- Similar thing for house 2
		- - **Price Prediction:** (Row 2 of $\tilde{\mathbf{X}}$) $\cdot$ (Column 1 of $\mathbf{W}$)
    
		    $$(1 \times 10) + (2 \times 20) = \mathbf{50}$$
    
		- **Time Prediction:** (Row 2 of $\tilde{\mathbf{X}}$) $\cdot$ (Column 2 of $\mathbf{W}$)
    
    $$(1 \times 5) + (2 \times 2) = \mathbf{9}$$
	- $$\hat{\mathbf{Y}} = \begin{bmatrix} 30 & 7 \\ 50 & 9 \end{bmatrix}$$
	- Each row is the complete prediciton for house 1 its 30,7
	- For house 2 its 50,9


- ## Linear Model for classification
	- ![](<../Photos/Pasted image 20260227120041.png>)
	- In binary classification so we have only two possible classes we use a single output linear model to create a discriminant function
		- **The Model:** We calculate $f = w_0 + w_1x_1 + w_2x_2 + \dots$
		- **Thresholding ($t=0$):** We check if that result is positive or negative.
			- **$\hat{y} = +1$:** If $f \geq 0$, the input belongs to **Class 1**.
			- **$\hat{y} = -1$:** If $f < 0$, the input belongs to **Class 2**.
	- Multiclass Classification: One vs all
		- For multiclass problems (Class 1 to Class $C$), we use the **multi-output linear model** structure we just discussed.

		- **Structure:** We construct $C$ separate discriminant functions, one for each class.
		    
		- **The Logic:** For each class $i$:
		    
		    - **$+1$:** The input belongs to class $i$.
		        
		    - **$-1$:** The input does **not** belong to class $i$.
		        
		- **Finding the Winner:** If a specific class $i$ produces a positive result, we assign the sample to that class.
		- #### Example not in Lecture
			- Imagine a fruit arrives on the sensor.

			- **Weight ($x_1$):** 2 units.
			    
			- **Sweetness ($x_2$):** 4 units.
			    
			- **Expanded Input Vector ($\tilde{\mathbf{x}}$):** We add the "1" for the bias.
			    
			    $$\tilde{\mathbf{x}} = \begin{bmatrix} 1 \\ 2 \\ 4 \end{bmatrix}$$
			- **The Weight Matrix ($\mathbf{W}$):**

				$$\mathbf{W} = \begin{bmatrix} -10 & -5 & -2 \\ 2 & 1 & 0 \\ 1 & 2 & 3 \end{bmatrix}$$
			- Each column is a weight for apple orange banana
			- - **Apple Score ($f_1$):** $(-10 \times 1) + (2 \times 2) + (1 \times 4) = -10 + 4 + 4 = \mathbf{-2}$
    
			- **Orange Score ($f_2$):** $(-5 \times 1) + (1 \times 2) + (2 \times 4) = -5 + 2 + 8 = \mathbf{+5}$
			    
			- **Banana Score ($f_3$):** $(-2 \times 1) + (0 \times 2) + (3 \times 4) = -2 + 0 + 12 = \mathbf{+10}$
			- We look at our output vector $\mathbf{\hat{y}} = [-2, +5, +10]^T$ and apply the discriminant logic ($f \geq 0$):

				- **Apple:** $-2 < 0 \rightarrow$ **No** (-1)
				    
				- **Orange:** $+5 \geq 0 \rightarrow$ **Yes** (+1)
				    
				- **Banana:** $+10 \geq 0 \rightarrow$ **Yes** (+1)
- ### Separating Hyperplane
	- ![](<../Photos/Pasted image 20260227121404.png>)
	- A hyperplane is the decision boundary created by your linear model. Mathmatically it is what you get when you set your linear function to zero ($f(\mathbf{x}) = 0$)
	- **In 2D Space ($w_1x_1 + w_2x_2 + w_0 = 0$):** The hyperplane is just a **straight line**. This line "cuts" the 2D plane into two halves.
	- **In 3D Space ($w_1x_1 + w_2x_2 + w_3x_3 + w_0 = 0$):** The hyperplane is a **flat plane**. Think of it like a sheet of paper slicing through a cube.
	- Once you have this hyperplane (this boundary), determining the class is simple math:
		- **Class 1 (+1):** If you plug your data into the function and the result is $\geq 0$, the point is on the "positive" side of the line.
		    
		- **Class 2 (-1):** If the result is $< 0$, the point is on the "negative" side.
	- ![](<../Photos/Pasted image 20260227122911.png>)
	- The direction of hyperplane
		- The weight vector w is crucial because it defines the direction of the hyperplane
		- Mathematically, this vector is **normal** (perpendicular) to the hyperplane itself.
		- Essentially, $\mathbf{w}$ points toward the "positive" side of the boundary
	- ![](<../Photos/Pasted image 20260227123319.png>)
	- in 3d its a cut
	- The direction w points to is the positive side always
- #### Example 1
	- ![](<../Photos/Pasted image 20260227123412.png>)
	- **The Black Line:** This is exactly where $f = 3 + 5x_1 - x_2 = 0$. This line is your **decision boundary** or **classification boundary**.
	- The "direction" is the model's way of saying "This way is Class A, and that way is Class B." Without a direction, a line is just a line; with a direction, it becomes a **decision**.
	- ![](<../Photos/Pasted image 20260227123655.png>)
	- This shows how the hyperplane is defined entirely by the values of weights and bias
		- - **Example I:** $f = 3 + 5x_1 - x_2$.
    
	    - This creates a nearly vertical line.
	        
	    - The **"Direction"** (the arrow) points toward the bottom-right, marking that region as the positive ($f \geq 0$) class.
	        
	- **Example II:** $f = -2 - 1.2x_1 + 4x_2$.
	    
	    - This creates a flatter, diagonal line.
	        
	    - The **"Direction"** points toward the top-left, marking that region as the positive class
	- Both models use the exact same features ($x_1$, $x_2$, and the constant $1$ for bias), but they partition the space differently because their **coefficients** (weights) are different.

	- **Learning** is simply the process of finding the _right_ set of weights so that the hyperplane correctly separates your specific data points (e.g., separating apples from oranges).

- #### Classification  by Probabilistic Inference
	- ![](<../Photos/Pasted image 20260227124025.png>)
	- In probabilistic Inference Approach 2 we do not want just a hard yes or no we want to know the probability that an input belongs to a certain class called the class posterior
	- Instead of looking at the raw score from our linear model $f = \mathbf{w}^T\tilde{\mathbf{x}}$ we pass that score through a function that squashes it into a range between 0 and 1
		- - **Logistic Sigmoid:** Used for binary classification.
		- **Softmax Function:** Used for multiclass classification.
	- Example
		- **Input ($\mathbf{x}$):** You take a picture (like a face) and stack all its pixels into one giant feature vector.
		- **Linear Model:** For every single pixel, the model assigns a weight ($w_1, w_2, w_3 \dots$).
		- **The Process:** 1. The computer calculates the weighted sum of all pixels (the raw linear result). (using the vector dot product stuff we learnt)
		- It uses a mathematical expression (like the one in the slide) to **normalize** the result.
		- This yields a **probability** (e.g., "85% Red," "10% Green," "5% Purple").
- #### Logistic Regression with binary CLassification
	- ![](<../Photos/Pasted image 20260227124619.png>)
	- For binary classification we pass the output of our linear model through the logistic sigmoid function denoted as $\sigma(f)$
	- **Memorize this by heart:**
$$\sigma(f) = \frac{1}{1 + e^{-f}}$$

		- where $f = \mathbf{w}^T\tilde{\mathbf{x}}$.
	- #### **Properties of the Sigmoid:**

		- **The "S" Shape:** If you plot this function, it forms a sigmoid (S-shape).
		    
		- **Probability Range:** It squashes any real number from $-\infty$ to $+\infty$ into a range between **0 and 1**.
		    
		- **Decision Point:** When the linear model $f = 0$, the sigmoid result is exactly **0.5**.
	- Since we only have two classes, the total probability must equal 1 (100%).

		- **Class 1 ($c_1$):** $p(c_1|\mathbf{x}) = \sigma(\mathbf{w}^T\tilde{\mathbf{x}})$.
		    
		- **Class 2 ($c_2$):** $p(c_2|\mathbf{x}) = 1 - \sigma(\mathbf{w}^T\tilde{\mathbf{x}})$.
- #### Logistic Regression Multi-Class Classification
	- ![](<../Photos/Pasted image 20260227125236.png>)
	- In a multi class setup we have a separate linear model (a separate weight vector $\mathbf{w}_k$) for every single class
	- **Raw Scores:** For an input $\tilde{\mathbf{x}}$, we calculate a "score" for each class: $f_1 = \mathbf{w}_1^T\tilde{\mathbf{x}}$, $f_2 = \mathbf{w}_2^T\tilde{\mathbf{x}}$, up to $f_c = \mathbf{w}_c^T\tilde{\mathbf{x}}$.
	- We want to turn these raw scores into probabilities that all add up to 1
	- To compute the probability ($p$) of a specific class $k$, we use the Softmax formula:
		- $$p(c_k|\mathbf{x}) = \frac{\exp(\mathbf{w}_k^T\tilde{\mathbf{x}})}{\sum_{j=1}^{c} \exp(\mathbf{w}_j^T\tilde{\mathbf{x}})}$$
		- **The Exponential ($\exp$):** We take the exponential of each score to ensure all values are positive. This is "natural" in probability, similar to the exponential used in a Gaussian distribution.
		- - **Normalization (The Sum):** We divide the individual class score by the sum of **all** class scores. This "normalizes" the outputs so that the final percentages for all classes combined equal exactly 100%.
		- If you set c = 2 it will mathematically reduce back down to the logistic sigmoid function
		- **Homework Tip:** The lecturer specifically asked you to try deriving how Softmax becomes Sigmoid for $c=2$ at home
- #### More on Softmax function
	- ![](<../Photos/Pasted image 20260227130519.png>)
	- Goes over what we said above nothing extra
	- ![](<../Photos/Pasted image 20260227130758.png>)
	- An example calculation
	- ![](<../Photos/Pasted image 20260227130829.png>)
	- When we talk about regression we are predicting a single continuous number rather than a category. We can approach this in two ways by simply taking the models output as the answer
	- Or by treating it as a probabilistic approach where we account for real world uncertainity
	- #### Probabilistic approach
		- In the real world, data is rarely perfect. Sensors have noise, and measurements have errors. To model this, we assume our prediction follows a **Gaussian (Normal) Distribution**.
		- T**he Mean ($\mu$):** We use our linear model ($f = \mathbf{w}^T\tilde{\mathbf{x}}$) as the "average" or "true" value we expect to see.
		- **The Uncertainty ($\sigma^2$):** We assume there is some "spread" or variance around that mean caused by noise.
		- **The Notation:** Mathematically, we say the probability of the output $f$ given the input $\mathbf{x}$ is $p(f|\mathbf{x}) = N(\mathbf{w}^T\tilde{\mathbf{x}}, \sigma^2)$.
		- This probabilistic view is equivalent to saying our final prediction $\hat{y}$ is the "true" linear model plus some random noise:


$$\hat{y} = \mathbf{w}^T\tilde{\mathbf{x}} + \epsilon$$- The error variable represents Gaussian noise
It has a **zero mean**, meaning the noise doesn't consistently push the result higher or lower; it just creates "fuzziness" around the true value.


## More Methods for Constructing a model function
- ![](<../Photos/Pasted image 20260227132851.png>)
- So far, we have looked at simple linear models like $y = w_1x_1 + w_2x_2 + w_0$. The problem is that these can only represent **straight lines** or flat planes.
- A **basis function ($\phi$)** allows us to apply a non-linear transformation to our features while keeping the overall model "linear" with respect to the weights.
- ![](<../Photos/Pasted image 20260227134032.png>)
- Cant handle non linear data patterns we could draw a hyperplane like this
	- ![](<../Photos/Pasted image 20260227134119.png>)
	- But this is not a linear model anymore
- #### Handle Nonlinear data patterns
	- ![](<../Photos/Pasted image 20260227134211.png>)
	- In your original input space, you might have data points that require a curved boundary to separate.
		- **Linear Model Limitation:** A standard linear model can only draw a straight line (hyperplane).
    
		- **The Goal:** We want to transform the data so that what was once a curved boundary in the original space becomes a straight, **linearly separable** boundary in a new space.
	- ### **2. The Mapping Process ($\phi$)**

	- The mapping is a **non-linear transformation** that takes your original feature vector and creates a new, higher-dimensional representation.

	- **Original Feature Vector ($\mathbf{x}$):** This is your raw data in the original "small $d$" dimensional input space.
    
	- **Basis Functions ($\phi$):** These are the individual "massages" applied to the features. As the lecturer suggested, these can be functions like $\sin(x_1)$, $\cos(x_2)$, or even combinations of multiple features.
    
	- **New Feature Space ($\phi(\mathbf{x})$):** By applying $D$ different functions, you construct a new feature vector in a "capital $D$" dimensional space.
    
    $$\phi(\mathbf{x}) = [\phi_1(\mathbf{x}), \phi_2(\mathbf{x}), \dots, \phi_D(\mathbf{x})]^T$$
    - #### What are we doing?
	    - Instead of trying to invent a curved model which is hard to optimise we keep the model linear but we massage the data until it fits a straight line in a higher dimensional world
- #### Linear basis function model
	- ![](<../Photos/Pasted image 20260227134920.png>)
	- ### **Transforming the Feature Space**

		- Instead of using your original features ($x_1, x_2, \dots, x_d$), you transform them into a new set of **$D$ basis functions**.
		
		- **Original Space:** Small $d$ dimensions.
		    
		- **Transformed Space:** Large $D$ dimensions (plus a bias term).
		    
		- **The Model Equation:** The prediction is a linear combination of these basis functions:
		    
		    $$\hat{y} = w_0 + w_1\phi_1(\mathbf{x}) + w_2\phi_2(\mathbf{x}) + \dots + w_D\phi_D(\mathbf{x}) = \mathbf{w}^T\boldsymbol{\phi}(\mathbf{x})$$
		    - #### Taylor expansion analogy
			    - The lecturer uses the **Taylor Series Expansion** to explain why this works. Just as you can approximate a complex function like $e^x$ or $\sin(x)$ by summing up polynomial terms ($x, x^2, x^3, \dots$), you can approximate any unknown data pattern by choosing the right basis functions.

				- **Polynomial Basis:** Using terms like $x$ and $x^2$ allows the model to "curve" and fit non-linear data patterns.
			- #### Choosing basis functions
				- Different choices of basis functions can lead to different weight vectors ($\mathbf{w}$), even if they achieve the same result:

				- **Polynomial Choice:** You might need many terms (a long $\mathbf{w}$ vector) to approximate a sine wave using only $x^k$ terms.
				    
				- **Optimal Choice:** If you "luckily" choose the true basis function (like $\sin(x)$), your weight vector becomes **sparse**.
				- **Sparsity:** This means most of your weights are zero, and only a few are non-zero.
- ![](<../Photos/Pasted image 20260227135920.png>)
- You have total freedom to choose your masaage technique based on the problem
	- **Polynomial:** $\phi_j(x) = x^j$. Great for curves and Taylor-like approximations.
	- **Gaussian:** $\phi_j(x) = \exp\left\{-\frac{(x-\mu_j)^2}{2\sigma^2}\right\}$. These act like "local" feature extractors that focus on specific regions of the data.
	- **Sinusoidal:** Using sines and cosines (the lecturer's favorite). Perfect for periodic or wave-like data patterns.
- Even with all these complex transformations the final compact model calculation remains the same matric multiplication


- #### Example 1
	- ![](<../Photos/Pasted image 20260227140250.png>)
	- You take your original features ($x_1, x_2$) and apply a "massage" to create two new features:

		- **Feature 1 ($\phi_1$):** Just the original $x_1$.
		    
		- **Feature 2 ($\phi_2$):** A non-linear combination, $x_1 \times x_2$.
	- Even though you are still applying a **linear model** formula ($f = w_0 + w_1\phi_1 + w_2\phi_2$), the boundary it creates in your original $x_1, x_2$ coordinates is no longer a straight line.
		- **The Equation:** $f = 1 + 2x_1 - 3x_1x_2$.
		- **The Shape:** Setting $f=0$ results in a **nonlinear separating boundary**.
	- Summary
		- **Input Space**The boundary is a **curve** ($f = 1 + 2x_1 - 3x_1x_2 = 0$).**Feature Space**The boundary is a **straight line** ($f = 1 + 2\phi_1 - 3\phi_2 = 0$).
- ![](<../Photos/Pasted image 20260227140804.png>)
- ### **Mapping to a Higher Dimension**
	In this case, you take a **2D** input and "massage" it into a **3D** feature space
	- **Original Space (2D):** You have two features: $x_1$ and $x_2$.
	- **New Feature Space (3D):** You create three new features:
	    - $\phi_1 = x_1$
	    - $\phi_2 = x_2$
	    - $\phi_3 = x_1x_2$
	- By moving to 3D, your simple linear model ($f = w_0 + w_1\phi_1 + w_2\phi_2 + w_3\phi_3$) can create very complex boundaries in the original 2D view.
	- **The Model:** $f = 1 - 2x_1 - 2x_2 + 4x_1x_2 = 0$.
	- **The Visualization:** If you look at the 3D plot in your slide, the boundary looks like a curved "saddle" surface. When you project that down to your 2D grid, it partitions the space into four distinct "checkered" regions of positive and negative classes.
- ## Kernel Method
	- ![](<../Photos/Pasted image 20260227141205.png>)
	- The kernel method is a way to handle complex data by focusing on the relationships (correlations) between data points rather than just the features of the points themselves
	- #### Core concept
		- The foundation of the kernel method is the **inner product** between two data points, $\mathbf{x}_i$ and $\mathbf{x}_j$.
		- **The Math**: If you have two vectors of the same dimension $d$, you multiply each corresponding element and sum the results: $\mathbf{x}_i^T\mathbf{x}_j = \sum_{k=1}^d x_{ik}x_{jk}$.
	- **Physical Meaning (Correlation)**: As the lecturer noted, this result represents the **correlation** between two points.
		- **High correlation**: The points are "close" or similar (like stock prices at adjacent time points), making them more important for predictions.
		    
		- **Low correlation**: The points are far apart or unrelated, receiving less weight in the model.
	- #### Inner products in the new feature space
		- Recall that we can "massage" data into a high-dimensional feature space using basis functions ($\phi$). The kernel method applies the same correlation logic in that new space:

		- **The Mapping**: Each point is transformed: $\mathbf{x} \rightarrow \phi(\mathbf{x})$.
		    
		- **The High-Dimensional Product**: We calculate the inner product of these transformed vectors: $\phi(\mathbf{x}_i)^T\phi(\mathbf{x}_j) = \sum_{k=1}^D \phi_k(\mathbf{x}_i)\phi_k(\mathbf{x}_j)$.
	- #### The kernel trick
		- This is the "cool" part the lecturer wants you to remember. Sometimes, the new feature space is so huge (even infinite) that it is impossible to calculate $\phi(\mathbf{x})$ directly.

		- **The Trick**: Instead of defining the mapping function $\phi(\mathbf{x})$ and doing the massive multiplication, we define a **Kernel Function $K(\mathbf{x}_i, \mathbf{x}_j)$**.
    
		- **The Formula**: $K(\mathbf{x}_i, \mathbf{x}_j) = \phi(\mathbf{x}_i)^T\phi(\mathbf{x}_j)$.
    
		- **Why it works**: The kernel function gives you the exact same "correlation" result as if you had moved to the high-dimensional space, but you do all the math in your original, simple input space. It **avoids** the need to ever explicitly define or compute the complex transformation $\phi(\mathbf{x})$.
- ## Kernel Method
	- ![](<../Photos/Pasted image 20260227142014.png>)
	- The lecturer noted that the Gaussian (RBF) kernel is particularly vital because it provides a "solid prediction" with precise **uncertainty quantification**—a key feature in advanced methods like Gaussian Processes.
- ### Express A Function with Kernel
	- ![](<../Photos/Pasted image 20260227142420.png>)
	- When using the **Kernel Method**, you can express a function and its weight vector without ever explicitly knowing the high-dimensional mapping $\phi(\cdot)$. This leads to a powerful way of representing models through **Representative Points**.
	- ### Expressing functions with kernels
		- In a new feature space induced by a kernel, the linear function is defined by a weight vector $\mathbf{w}$ and the mapped features $\phi(\mathbf{x})$:
		- $$f(\mathbf{x}) = \sum_{k=1}^{\infty} w_k\phi_k(\mathbf{x}) + w_0 = \mathbf{w}^T\phi(\mathbf{x}) + w_0$$
		- **Infinite Features**: Many kernels, like the Gaussian (RBF) kernel, technically create a feature space with **infinitely many features**.
		- Since you don't actually know what the explicit mapping $\phi(\cdot)$ is, you cannot directly compute or store an infinite weight vector $\mathbf{w}$.
	- #### Representative Points and Weight vectors
		- The solution to the "infinite weight" problem is to express the weight vector as a **linear combination** of your training samples
		- **The Training Set**: Assume you are given a set of representative points, which are typically your training samples: $\{\phi(\mathbf{x}_1), \phi(\mathbf{x}_2), \dots, \phi(\mathbf{x}_n)\}$.
		- **Representing $\mathbf{w}$**: Instead of finding $\mathbf{w}$ directly, you express it as a sum of these points, each scaled by a coefficient $a_i$:


$$\mathbf{w} = \sum_{i=1}^{n} a_i\phi(\mathbf{x}_i)$$
	- By using this representation, you reduce the problem from finding an infinite number of weights to finding just **$n$ coefficients** ($a_1 \dots a_n$), where $n$ is your number of training samples.
	- ![](<../Photos/Pasted image 20260227143226.png>)
	- The coefficients $\mathbf{a} = [a_1, a_2, \dots, a_n]^T$ represent the "weights" assigned to each training sample $\mathbf{x}_i$
	- When you use a kernel, your final prediction function $f(\mathbf{x})$ is rewritten to depend entirely on these coefficients and the kernel function $k(\mathbf{x}_i, \mathbf{x})$:
	- $$f(\mathbf{x}) = \sum_{i=1}^{n} a_i k(\mathbf{x}_i, \mathbf{x}) + w_0$$
	- - **$k(\mathbf{x}_i, \mathbf{x})$**: This is the "similarity score" (inner product) between a new point $\mathbf{x}$ and a training point $\mathbf{x}_i$.
    
	- **$a_i$**: This is the coefficient for that specific training point.
- WHy use these representative points?
	- Expressing the weight vector $\mathbf{w}$ as a linear combination ($\mathbf{w} = \sum a_i \phi(\mathbf{x}_i)$) is a clever mathematical trick.

	- **Infinite to Finite**: Even if the kernel uses a feature space with **infinitely many features** (like the Gaussian RBF kernel), you only ever need to find **$n$ coefficients** (one for each training sample).
