- This week we go over the typical approaches of constructing losses for regression
	- Non-probabilistic losses
	- Probabilistic Losses
- ![](<../Photos/Pasted image 20260307113521.png>)
	- He outlines the basics again
		- - **Data & Model:** You start with data and a model.
    
		- **Parameters:** The model is defined by specific parameters.
		    
		- **Objective (Loss Function):** Before optimizing, you must define the objective you want to minimize.
		    
		- **Optimization:** Once the objective is set, you optimize the parameters to solve the problem.
- This week we look at how to minimise the discrepancy between the models prediction and true observation
	- Not much maths this week more on understanding the basic concepts, terminology and visual understanding
- After the easter break we focus to training and optimization
	- The upcoming material will be mathematically intensive, as it covers actual methods used to solve the machine learning problems we have built
- #### Revisiting the Machine learning Pipeline
	- ![](<../Photos/Pasted image 20260307113955.png>)
	- He says that during the first five weeks we have been in the model construction phase so for example 
		- Creating the prediction function and considering model types like classificaition and regression in both a probabilistic and non probabilistic and linear vs non linear
		- This week we just look at the loss function
			- denoted as $O(\theta_1, \theta_2, \dots, \theta_m)$.
			- This is an easier bit
	- The harder bit which is after easier is how do we optimise the loss function
		- - solve the mathematical problem: $\min O(\theta_1, \theta_2, \dots, \theta_m)$.
	- Involves deriving the graident descent by hand to find the parameters that minimize that objective
	- This slides just shows us the picture in our brain that we must first build the model and its loss before we can use math to solve it (model training).
- #### Quick checkpoint of what we have learnt so far
	- ![](<../Photos/Pasted image 20260307114910.png>)
	- Week 1 - Looking at how to build a prediction model using data 
	- Week 2 - The simplest models using data/features identified as k-Nearest Neighbours on the slide
	- Week 3 - How to design a machine learning experiment
	- Week 4 - Building models for regression and classification
	- Week 5 - Loss functions - final step model Construction

- He then proceeds to revise the first few weeks of this content theres nothing really new in this bit - It could be a good idea to revise the function with a kernel stuff from last week apart from that my notes cover it all pretty well.


#### Loss functions
- So now we look at how to create loss functions for classification using
	- Non-probabilistic approach
	- Probablistic arpaoch
- Then we look at creating loss functions using regression
	- Following a non-probabilistic approach
	- Following a probabilistic approach
- ![](<../Photos/Pasted image 20260307124533.png>)
	- Once the learning (also called training) phase is finished, the result is a trained model, expressed as
		- $$f(\theta(D_{tr}), x)$$
		- This represents a function where the parameters ($\theta$) have been specifically tuned or determined based on the training data ($D_{tr}$)
	- #### What is inference?
		- Inference is the process of applying the trained model to unseen data (unseen data can also be referred to as query data or test data) its mathematical representation is 
			- $$answer = f(\theta(D_{tr}), x_{query})$$
			- The fixed parameters from the training phase are applied to a new input ($x_{query}$) to produce an answer or prediction
- ![](<../Photos/Pasted image 20260307125043.png>)
- Loss function is described as an essential component computed using the training data.
- It is a measurement for
	- **Parameter Quality:** It decides how good the model parameters are
	- **Model Fit:** It measures how well the model fits your specific training data.
- Many terms for this so 
	- Error function
	- Cost function
	- Objective function - most general
- Goal of training
	- To train a machine learning model, you must first pick a loss function, denoted as $O(\theta)$.
	- The strategy for optimization depends on what the function evaluates
		- **Minimize it:** If $O$ evaluates how **bad** the model is.
		- **Maximize it:** If $O$ evaluates how **good** the model is.
- Context of supervised learning
	- In the context of supervised learning the objective function is mathematically expressed as
		- $$O(\theta, D_{tr})$$
	- O is the objective based on the parameters ($\theta$) and the provided training data ($D_{tr}$)
- ![](<../Photos/Pasted image 20260307125707.png>)
- The core components to build a regression loss function you need some data structures
	- **Training Data ($D_{tr}$):** Represented as a set of pairs $\{ \mathbf{x}_i, y_i \}_{i=1}^N$. This means you have $N$ total samples in your dataset.
	- The $\mathbf{x}_i$ in the training data is a feature vector where $\mathbf{x}_i \in \mathbb{R}^d$. The d represents the number of dimensions or features for each input
	- The target output $y_i$ this is the true label or ground truth the model is trying to predict
		- The slide notes that $y_i \in \mathbb{R}^c$, where $y_i = [y_{i1}, y_{i2}, \dots, y_{ic}]$
- Why we need these components?
	- These are the inputs required to determine the form of the loss function
	- The loss function will use the feature vector to make a prediction
	- It will then compare that prediction against the target output to calculate the error or discrepancy 
- #### Regression Error based Loss (Non probabilistic)
	- ![](<../Photos/Pasted image 20260307130451.png>)
	- How do we mathematically define the discrepancy between predictions and labels
		- Root mean squared error - he notes that most regression losses are simplified versions of it computed using training samples there are two forms of it
			- Sum of squares Error loss: This sums the squared differences across all N samples and c output dimensions
				- $$O(\theta) = \frac{1}{2} \sum_{i=1}^{N} \sum_{j=1}^{c} (\hat{y}_{ij} - y_{ij})^2$$
			- Mean-Squared Error Loss - Used for single-output example (c=1), this averages the squared discrepancies over N samples
				- $$MSE = \frac{1}{N} \sum_{i=1}^{N} (\hat{y}_i - y_i)^2$$
		- The relationship between prediction and parameters
			- **The Prediction ($\hat{y}_i$):** This is the output of your function $\hat{y}_i = f(\theta, \mathbf{x}_i)$.
			- The loss is the difference between the **prediction** ($\hat{y}_i$) and the **true label** ($y_i$).
			- **The Unknown ($\theta$):** The parameters ($\theta$) are currently unknown. You build these performance measures (loss functions) specifically to find the best $\theta$.
		- The goal of this lecture is to simply learn the forms of these functions so like $\theta \cdot x_1$ or a nonlinear form like $\sin(\theta x)$
			- Next week we learn how to actually optimise it
- #### A regression example
	- ![](<../Photos/Pasted image 20260307133154.png>)
	- We manually fit a linear model by drawing a line
	- ![](<../Photos/Pasted image 20260307133307.png>)
	- Consider the sum of squares formula
	- If we plug in the numbers
		- ![](<../Photos/Pasted image 20260307133418.png>)
		- Now we want to minimise this loss function and so optimise $w_1, w_0$
		- If we were to think about it geometrically 
			- ![](<../Photos/Pasted image 20260307133519.png>)
			- Minimising the regression error allows you to find the best red line such that you have the shortest blue distances on average 
- #### Linear least squares
	- ![](<../Photos/Pasted image 20260307133756.png>)
	- #### Example not in lecture
		- Imagine we have a very small dataset of just **one student** ($N=1$):

		- **Input ($\tilde{\mathbf{x}}_1$):** 5 hours of study.
		    
		- **True Label ($y_1$):** A score of 80.
		    
		- **Current Model Weight ($\mathbf{w}$):** Let's assume our current guess for the weight is **10**.
		- Now according to the formula $\hat{y}_i = \mathbf{w}^T \tilde{\mathbf{x}}_i$, we multiply the weight by the input
			- $$\hat{y}_1 = 10 \times 5 = 50$$
			- Our model predicts a score of 50 but it was actually 80
			- $$O(\mathbf{w}) = \frac{1}{2} (y_1 - \hat{y}_1)^2$$
			- 80-50 = 30 then squared is 900 multiply by 0.5 is 450
			- During optimisation we would find the w from 10 to 16 so the calculation results in 0
		- The additions will vary depending on how many things we are trying to predict and how many data points 
- ![](<../Photos/Pasted image 20260307134554.png>)
- What is Regularisation?
	- Regularisation is an extra term added to the error function. In the single output case the new objective function $O_\lambda(\mathbf{w})$ becomes
		- $$\min O_\lambda(\mathbf{w}) = \text{sum of squares error} + \frac{\lambda}{2}\|\mathbf{w}\|_2^2$$
		- **$\lambda$ (Lambda):** A positive real-valued number set by the user.
		- **The Trade-off:** The professor warns that if $\lambda$ is **too large**, it will lead to **under-fitting**.
		- The core purpose is that regularisation prevents models from over fitting to the training data 
- Generalised Requalarisation
	- $$\frac{\lambda}{2} \sum_{j=1}^{d+1} |w_j|^q$$
	- This allows for different types of penalty shapes by changing q
- Two main types
	- L2 - regularisation so in the equation that I wrote in my notes that weird w with 2s is equivalent to
		- to $\mathbf{w}^T\mathbf{w}$ or $\sum_{j=1}^{d+1} w_j^2$.
		- Simply the sum of all squared weights
		- This assumes a Gaussian distribution (prior knowledge) for the weights
	- L1 - when q = 1 is known as lasso and this uses the absolute values of the weights. This leads to sparse solutions where many weights become zero
- Why do we use it
	- Reason 1: Prior knowledge -> it allows you to incorporate prior knowledge about the parametrs. By choosing a regulariser you are essentially assuming a specific distribution like Gaussian for your weights before you even see the data
	- Reason 2
		- Regularisation encourages a sparse solution meaning many weights ($w$) become **zero**.
		- He uses a "polynomial vs. sinusoid" analogy: if a simple sinusoid can explain the data, the regulariser will try to force all the complex polynomial parameters to zero.
		- Follows the principle that a simple model is better
- ![](<../Photos/Pasted image 20260307140150.png>)
- Repeats what he said above it prevents over fitting and the describes what they are
	- Over fitting is when it fits too closely to a set of data usually training data and may fail to fit new data
	- Under fitting: Cannot capture the underlying trend of the training data


- ### Probabilistic Regression Losses
	- #### Likelihood
		- ![](<../Photos/Pasted image 20260307140420.png>)
		- Completely skips it but I guess he defines what likelihood is
		- ![](<../Photos/Pasted image 20260307140520.png>)
			- Find the parameters $\theta$ that make the observed training data most probable
			- The professor notes that we assume **independence between samples** when calculating this.
			- #### Maximum Likelihood Estimator
				- $$\max_{\theta} = \prod_{i=1}^{N} p(\mathbf{x}_i, y_i | \theta)$$
				- **The "Product" ($\prod$):** Because we assume samples are independent, the total likelihood is the probability of sample 1 times sample 2, and so on.
			- #### Log-likelihood
				- We typically use the log-likelihood instead of raw for two reasons
					- Mathematical convenience 
					- Monotonicity - log function is monotinic meaning that the $\theta$ that maximizes the log-likelihood is the exact same $\theta$ that maximizes the raw likelihood
	- ![](<../Photos/Pasted image 20260307141252.png>)
		- In a probabalistic approach we assume a specific distribution for our data
			- **Gaussian Assumption**: We assume the likelihood of the $N$ training samples follows a **Gaussian distribution**
			- **Log-Likelihood Transformation**: When you take the log ($ln$) of this Gaussian distribution, the exponential cancels out
			- **The Resulting Formula**: The log-likelihood ($O = ln(L)$) results in a constant term minus a term containing the **sum-of-squares error function**:
				- $$O = \ln(L) = \frac{N}{2} \ln \beta - \frac{N}{2} \ln(2\pi) - \beta \frac{1}{2} \sum_{i=1}^{N} (y_i - \mathbf{w}^T \tilde{\mathbf{x}}_i)^2$$
			- #### Connection MLE vs least squares
				- Maximising the likelihood is the same as minimising the error
				- Because there is a minus sign before the sum of squares term maximising the likelihood is mathemtically the same as minimsing the sum of squares error
			- Conclusion
				- In regression the deterministic approach of Mean squared error and the probablistic approach MLE with guassian assumption are equivalent

- # Loss functions for Classification - non probabilistic
	- ![](<../Photos/Pasted image 20260307142405.png>)
	- The only difference here is the $y_i \in \{1, 2, \dots, c\}$
		- Meaning where $y_i$ could be any decimal number, here $y_i$ must be a **discrete integer**.
		- **$\{1, 2, \dots, c\}$**: This is the set of possible categories.
	- ![](<../Photos/Pasted image 20260307142616.png>)
	- For a non probablistic approach we introduce the following
		- You can still train this function by minimizing the sum of squares loss
		- Least squares approach
			- While we are dealing with discrete categories like 1,2,3 rather than continuous values we can still apply the least squares logic we learned in regression.
- #### Least squares for Binary Classification
	- ![](<../Photos/Pasted image 20260307143033.png>)
	- We use a label coding system
		- - **Class A:** $y = 1$.
		- **Class B:** $y = -1$.
	- Instead of predicting a continuous value, the model uses a discriminant function denoted as $\hat{y}$. This is the separator or a line that determines the class membership on a threshold
	- The professor emphasizes that you can still use the **Sum-of-Squares loss** to train this classifier. The goal is to minimize the discrepancy between the function's output and the true label across $N$ training samples:
	- ![](<../Photos/Pasted image 20260307143522.png>)
	- Notice how $f(\mathbf{x})$ is the raw output and $\hat{y}$ is the final decision 
- ![](<../Photos/Pasted image 20260307143749.png>)
- Same thing but when you are predicting multiple classes
- #### Example
	- ![](<../Photos/Pasted image 20260307143856.png>)
	- We are trying to predict the flower type of a query iris sample
		- **Samples**: The slide shows 60 training samples, with 30 samples from each class
		- **Features ($\mathbf{X}_{tr}$)**: The model uses two measurements (sepal length and petal width). In the table, you can see these as two columns of numbers ($d=2$).
		- **Labels ($Y_{tr}$)**: The professor uses the **+1/-1 label coding**:
			- **Virginica**: Class ID = **1**.
			- **Versicolour**: Class ID = **-1**.
	- The prediction model here is linear
		- $$f = w_0 + w_1x_1 + w_2x_2$$
		- We want to learn the w's
	- #### Mini walkthrough of the maths
		- Say we look at row 1
			- **Features**: $x_1 = 5.7$, $x_2 = 1.0$ (approx. from table).
			- True label is -1
			- Lets imagine the current weights result in $f(\mathbf{x}_i) = -0.5$.
		- If we calculate the loss
			- **Prediction vs Label**: Since $-0.5 < 0$, the model correctly guesses Versicolour ($\hat{y} = -1$)
			- **The "Gap"**: Even though it's "correct," there is still a numerical gap between the raw output ($-0.5$) and the target ($-1$).
			- **Discrepancy**: $(-0.5 - (-1))^2 = (0.5)^2 = 0.25$.
	- The training process will try to adjust $w_0, w_1,$ and $w_2$ so that for all 60 samples, the outputs $f(\mathbf{x}_i)$ are as close as possible to their target $1$s and $-1$s

- #### More general setting
	- ![](<../Photos/Pasted image 20260307144458.png>)
	- We can extend beyond the $+1/-1$ example to more general scenarios.
	- General thresholding
		- Instead of 0 the discriminant function can use a general threshold $T$ instead of just zero
		- - If $f \geq T$, the input is predicted as **class 1**.
		- If $f < T$, the input is predicted as **class 2**
	- Usual setup
		- A common way to define this threshold is $T = \frac{a+b}{2}$, where $a$ and $b$ are your chosen label values.
	- Label coding
		- We identify a system to reason about any two numbers to represent classes
		- **Binary Classification (Single-output):** Labels are defined as $y \in \{a, b\}$.
			- A number **$a$** indicates the input is from **class 1**.
			- A number **$b$** indicates the input is from **class 2**.
		- Multiclass Classification - which uses a vector $\mathbf{y} = [y_1, y_2, \dots, y_c]$ where each element $y_i$ is either $a$ or $b$.
			- - A number **$a$** indicates the input is **not** from class $i$.
			- A number **$b$** indicates the input **is** from class $i$.
	- #### Bit more on multiclass
		- Its a bit like a binary system where a is 0 and b is 1
			- ![](<../Photos/Pasted image 20260307145130.png>)
			- While a does not have to be 0 it is the number that indicates not in a class regardless of what you choose the model will push for those numbers
	- ![](<../Photos/Pasted image 20260307145340.png>)
	- We could choose any value for a and b as long as they are not the same however in reality the performance of the model on some data can be sensitive to the specific values for a and b
	- So 1 here would mean not in class and 0 would mean in class math works fine
	- While the T is fixed it can sometimes be treated as a hyper parameter to tune
		- Not always kept strictly at the half way point
- #### Hinge Loss for Classification
	- ![](<../Photos/Pasted image 20260307152246.png>)
	- Hinge loss is specifically designed to assess classification error when using +1 / -1 label coding
	- It is defined as the sum over N training samples of the maximum of either 0 or 1 $1 - y_i f(\theta, \mathbf{x}_i)$
	- $$O(\theta) = \sum_{i=1}^N \max(0, 1 - y_i f(\theta, \mathbf{x}_i))$$
	- $y_i f(\theta, \mathbf{x}_i)$ written as a represents the confidence or correctness of the prediction
		- - **$y_i$**: The true label (+1 or -1).
    
		- **$f(\theta, \mathbf{x}_i)$**: The raw output from your model.
	- #### Three states
		- **Zero Error (Very Happy!):** If $a > 1$, the loss is **0**. This means the model predicted the correct class with high confidence.
		- f $a$ is between 0 and 1, the loss is **positive but small**. The model is technically correct (it has the right sign), but it isn't "confident" enough to clear the safety margin of 1.
		- **Large Error (Very Unhappy!):** If $a$ is negative, the loss becomes **large**. This means the model predicted the **wrong class** entirely
	- Its called hinge because of the shape of the graph as it stays flat zero until it hits the point a = 1 where it suddenly bends upward into a straight line. 
		- Unlike the sum-of-squares loss, which penalizes you more and more the further away you get (because of the square) the hinge loss has a linear penalty for being wrong
	- ![](<../Photos/Pasted image 20260307152946.png>)
	- Now we go into how hinge loss serves as the foundation for one of the most famous machine learning algorithms: the Support Vector Machine (SVM)
	- #### SVM
		- SVM is created by combining two specific mathematical components
			- **A Linear Model:** The prediction model $f(\theta, \mathbf{x}_i)$ is assumed to be linear, often written as $\mathbf{w}^T \mathbf{x}_i + w_0$.
			- **Hinge Loss:** This serves as the primary evaluation of error.
			- **Regularisation Term:** An extra term, $\frac{1}{2} \mathbf{w}^T \mathbf{w}$ (the $L_2$ norm of the weights), is added to the loss function to prevent overfitting
		- He presents the complete formula for training an SVM as
			- $$\min_{(\mathbf{w}, w_0) \in \mathbb{R}^{d+1}} C \sum_{i=1}^{N} \max(0, 1 - y_i(\mathbf{w}^T \mathbf{x}_i + w_0)) + \frac{1}{2} \mathbf{w}^T \mathbf{w}$$
			- C is the regularisation parameter. Its a hyperparameter set by the user and it controls the tradeoff between keeping the weights small and minismsing classification errors
			- Hinge loss part
				- The middle section calculates how happy or unhappy the model is with its current classifications
			- The final term ($\frac{1}{2} \mathbf{w}^T \mathbf{w}$) simplifies the model. The professor notes the $\frac{1}{2}$ is often used to help cancel out constants (like $2\sigma^2$) during the math of the optimization process.
	- #### Why this matters
		- Hinge is like the measuring stick used to evaluate the error unlike the sum of sqares approach SVMs use specific hinge shape to ignore points that are correctly classified and only focus on the hinge so the wrong side of it
	- #### Example
		- ![](<../Photos/Pasted image 20260307174321.png>)
- ### Loss functions Probabilistic
	- ![](<../Photos/Pasted image 20260307174658.png>)
	- #### What is cross entropy?
		- It is defined as a method to measure the distance between probability distributions
			- This is not about physical distance in space but about how different two sets of probabilities are from one another
	- Its discrete version can be used to examine the distance of
		- Predicted class probabilites (Posterior) so what the model thinks is the probability of a class given the input
		- True probabilities - The actual ground truth distribution
	- #### The two class case
		- his equation is used for binary classification (e.g., Cat vs. Not Cat).

$$H(p,q) = -[p(1)\log(q(1)) + p(0)\log(q(0))]$$
			- **$p(1)$ and $p(0)$**: These are the **true probabilities**. In a standard training set, if the label is "Class 1," then $p(1) = 1$ and $p(0) = 0$.
			- - **$q(1)$ and $q(0)$**: These are the **predicted probabilities** (the _posterior_) from your model.
- #### Multiple class case
	- $$H(p,q) = -[p(1)\log(q(1)) + p(2)\log(q(2)) + \dots + p(c)\log(q(c))]$$
	- **One-Hot Reality**: In practice, because a sample only belongs to one class, all the $p(i)$ values will be **0** except for the one true class, which will be **1**.

- #### Cross Entropy Loss
	- ![](<../Photos/Pasted image 20260307175705.png>)
	- #### The goal?
		- The core idea is that for every sample $(\mathbf{x}, y)$, we have two different probability distributions
			- **True Probability ($p$):** What we _know_ to be true from our data.
			- **Predicted Probability ($q$):** What our model _predicts_ ($p(c_k|\mathbf{x})$).
			- If the model is perfect q will look exactly like p
	- #### Translating labels to probabilities
		- **If $y=1$ (Class 1):** The true probability $p(1)$ is **$100\%$ ($1$)**, and $p(0)$ is **$0\%$ ($0$)**.
		- **If $y=0$ (Class 0):** The true probability $p(1)$ is **$0\%$ ($0$)**, and $p(0)$ is **$100\%$ ($1$)**.
		- **The Gap-Filler:** To make this work in one single math expression, we use the trick: **$p(1) = y$** and **$p(0) = 1 - y$**.
	- #### Building the full loss formula
		- Now we take that binary cross entropy equation: $H(p,q) = -[p(1)\log(q(1)) + p(0)\log(q(0))]$
		
		- Substitute our "trick" values ($p(1)=y$ and $p(0)=1-y$) and our model's predictions ($q(1) = p(c_1|\mathbf{x})$ and $q(0) = p(c_2|\mathbf{x})$):

		- We get our full formula
			- $$O = -\sum_{i=1}^{N} \left[ y_i \log_b(p(c_1|\mathbf{x}_i)) + (1-y_i) \log_b(p(c_2|\mathbf{x}_i)) \right]$$
		- #### Why only two terms
			- **If the true class is $c_1$ ($y=1$):** The second half of the plus sign multiplied by $(1-1)$ becomes **zero**. You only care about the log of the probability for Class 1.
			- **If the true class is $c_2$ ($y=0$):** The first half multiplied by $0$ becomes **zero**. You only care about the log of the probability for Class 2.
		- #### Details
			- **Log Base ($b$):** You can use the natural log ($\ln$, where $b=e$) or log base 2 ($b=2$).
			- **The Negative Sign:** Remember, the log of a probability (a decimal) is always negative. We put the minus sign at the very front to turn the whole thing into a **positive error score** that we can minimize.
- ![](<../Photos/Pasted image 20260307180909.png>)
- When you move beyond just two categories they math needs a way to keep track of multiple classes for every sample
- #### The 1-of-K Label coding scheme
	- **The Matrix $Y$**: Instead of a single column of labels, you have a matrix where each row represents a training sample and each column represents a class.
	- For the $i$-th sample, the value $y_{ik} = 1$ if that sample belongs to class $k$, and $y_{ik} = 0$ otherwise.
	- Every row in this matrix will have exactly one 1 and the rest will be 0s because each same can only belong to one category at a time
	- #### Double summation
		- - The first sum ($\sum_{i=1}^N$) totals the error across all your **training samples**.
		- The second sum ($\sum_{k=1}^c$) looks at every **possible class** for that specific sample.
		- If needed would ask chat for an example of this in action
- #### Classification losses based on likelihood
	- ![](<../Photos/Pasted image 20260307181457.png>)
	- Just as with regression one way to train a classifcation model is by maximising the likelihood or the log likelihood function of your data
		- This is a probablistic alternative to hinge loss or sum of squares
		- **Maximum Likelihood Estimator (MLE):** You search for the parameters $\theta$ that maximize the probability of the observed data: $\max_\theta p(\text{data}|\theta)$
		- Convenient to do it for the log likelihood
	- #### Link
		- In regression maximising the gaussian likelihood was equivalent to minimising the mean squared error
		- In classification maximsing the likelihood of a bernouli or multinomial distribution the yes or no which category logic is equiavlent to minimsing the cross entropy loss
- ![](<../Photos/Pasted image 20260307181931.png>)
- #### Binary Classifcation: Bernoulli Distribution
	- For a yes/no or class1/clas 0 problem he explains that we assume the labels follow a bernoulli distribution
		- **The Math:** The probability of a label $y$ given model parameters $\theta$ is written as $p(y|\theta) = \theta^y(1-\theta)^{1-y}$.
		- #### What that means
			- **How it works:** * If $y=1$, the equation simplifies to $\theta$.
			- If $y=0$, the equation simplifies to $1-\theta$.
		- We use it because its a good mathematical approximation for discriinating between two classes
- #### Multi-class Classification
	- When there are more than two classes, the bernoulli assumption is expanded into the categorical distribution (called a multinomial or generalized bernoulli distribution)
	- #### 1-of-K Coding
		- To handle multiple classes, we use a vector $\mathbf{y} = [y_1, y_2, \dots, y_k]^T$ where $y_k = 1$ if the sample is from class $k$, and $0$ otherwise.
		- **The Math:** The likelihood is the product of the probabilities for each class: $p(\mathbf{y}|\theta_1, \theta_2, \dots, \theta_c) = \prod_{k=1}^c \theta_k^{y_k}$.

- ![](<../Photos/Pasted image 20260307183423.png>)
- When you apply natural log to these likelihood function you are performing a trick to simplify optimization. Based on the likelihood of an individual sample we have
	- The likelihood for an individual sample is $p(\mathbf{x}_i, y_i | \theta) = \theta(\mathbf{x}_i)^{y_i}(1 - \theta(\mathbf{x}_i))^{1-y_i}$.
	- When you take the log however
		- $$\log p = y_i \log(\theta(\mathbf{x}_i)) + (1 - y_i) \log(1 - \theta(\mathbf{x}_i))$$
		- The exponents move to the front as multipliers and this exactly the binary cross entropy formula 
		- Hence maximising the log likelihood is the same as minimising the cross entropy loss
- Same for multi class classification
	- For multiple classes, the likelihood is a product across all $c$ classes: $p(\mathbf{x}_i, \mathbf{y}_i | \theta) = \prod_{k=1}^c \theta_k(\mathbf{x}_i)^{y_{ik}}$.
	- Taking the log we get
		- $$\log p = \sum_{k=1}^c y_{ik} \log(\theta_k(\mathbf{x}_i))$$
	- The log turns into a sum and it alligns with the generalised multi class cross entropy loss
	- Again not rn but would be helpful to see this in action with an example

- ![](<../Photos/Pasted image 20260307184203.png>)
- These are just the equations for n Samples assuming each training sample is independent from the others
- Notice how we here we would get very small numbers so we would need to log

- ![](<../Photos/Pasted image 20260307184508.png>)
- Now we can model $\theta$ using some real linear modelwe could start with a standard linear model 
	- ($\mathbf{w}^T\tilde{\mathbf{x}}$), but because they can output any number we squash it by wrapping the sigmoid function
		- $\theta(\mathbf{x}) = \frac{1}{1 + \exp(-\mathbf{w}^T\tilde{\mathbf{x}})}$.
	- For multi class we would use the softmax function
- #### Full chain of events
	- **Assume** your data follows a Bernoulli (binary) or Categorical (multi-class) distribution.
	- **Model** the probability $\theta$ using a linear model wrapped in a Sigmoid or Softmax.
	- **Train** the model by maximizing the Likelihood (which we now know is the same as minimizing **Cross Entropy Loss**).

- ![](<../Photos/Pasted image 20260307185427.png>)
- In classifcation we use negative log likelihood as our cost function (objective function)
	- Minimising the negative log likelihood is the same as maximsing the likelihood itself
- Why use negative log
	- Most optimization algorithms are designed to find the minimum of a function. Since we want to maximise the likelihood we simply flip the sign and minimise the negative version
	- #### Important
		- maximizing likelihood in a Gaussian model is equivalent to minimizing **Mean Squared Error (MSE)**. In classification, maximizing likelihood is equivalent to minimizing **Cross-Entropy**.
- #### Example 1
	- ![](<../Photos/Pasted image 20260307190016.png>)
		- The table provides ground truth and some predictions for example
			- - **Sample $x_1$**: True label $y=1$. The model is $80\%$ sure it's Class 1 ($p(c_1|x)=0.8$).
    
			- **Sample $x_2$**: True label $y=1$. The model is $90\%$ sure it's Class 1 ($p(c_1|x)=0.9$).
			    
			- **Sample $x_3$**: True label $y=0$. The model is $80\%$ sure it's Class 2 ($p(c_2|x)=0.8$).
		- We use the formula and note we use ln here
			- **For $x_1$ ($y=1$):**
				The $y=1$ term is kept, and the $(1-y)$ term becomes $0$.
					$$\text{Loss}_1 = -(1 \times \ln 0.8 + 0 \times \ln 0.2) = -\ln 0.8$$
		- **For $x_2$ ($y=1$):**

Similarly, only the probability for Class 1 matters.

$$\text{Loss}_2 = -(1 \times \ln 0.9 + 0 \times \ln 0.1) = -\ln 0.9$$

- **For $x_3$ ($y=0$):**

Because $y=0$, the first term becomes $0$, and we only care about the probability for Class 2 ($1-y=1$).

$$\text{Loss}_3 = -(0 \times \ln 0.2 + 1 \times \ln 0.8) = -\ln 0.8$$


- ### Final Result

Adding these together gives the total loss for the model $O_A$:

$$O_A = -(\ln 0.8 + \ln 0.9 + \ln 0.8)$$

$$O_A \approx -(-0.223 - 0.105 - 0.223) = \mathbf{0.55}$$
- Ground truth y acts as a switch pretty much ignores the incorrect classes probability and only penalizes the model based on how much "certainity" it lacked for the correct class


- #### Example 2
	- ![](<../Photos/Pasted image 20260307190709.png>)
	- We have a 3-class classifcation model that has been trained by MLE assuming a categorical distribution we have
		- - T**rue label ($y$)**: The actual category for each sample (1, 2, or 3).
    
		- **Estimated theta functions ($\Theta_k(x)$)**: The model's predicted probabilities for each of the three classes.
	- ![](<../Photos/Pasted image 20260307191005.png>)
	- Then we we do negative log on that
		- - **Formula:** $\text{Loss} = -\ln(L)$
    
- **Calculation:** $-\ln(0.0672) \approx \mathbf{2.7}$


- ### 4. Why the inner product $\prod_{k=1}^c \theta_k^{y_{ik}}$ works

In the provided solution, you see terms like $(0.7^1 \times 0.2^0 \times 0.1^0)$. This is the mathematical way of using **1-of-K coding**:

- Because the sample belongs to class 1, only $\theta_1$ is raised to the power of **1**.
    
- The other classes are raised to the power of **0**, which makes them equal to **1**.
    
- This "selects" only the probability of the correct class to be part of the final multiplication.


