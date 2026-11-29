This week we look at gradient descent which is used a lot in ML applications
##### Learning outcomes
- 1. Calculate the gradient of a function.

2. Explain the intuition behind the Gradient Descent Algorithm.

3. Apply the Gradient Descent Algorithm to find the minimum of a convex function.

4. Explain how Gradient Descent can be used to find a function based on data.

5. Describe the assumptions being made when applying Gradient Descent to perform linear regression using least squares in order to learn a function from data.

6. Construct an error function from a set of data that can be minimised using Gradient Descent and least squares.

7.  Given a set of data, apply the Gradient Descent algorithm using least squares to learn a function that fits the data

### Video 1 - Introduction to Gradient Descent
- ![](<../Photos/Pasted image 20260316111543.png>)
- **What is Gradient Descent?** It's an optimization technique that underpins many machine learning algorithms
	- **The Setup:**
		- You have a function that is **concave**  meaning it has one dip in it
		- The goal is to find the **minimum value** at the bottom of that dip
		- (The same concept works in reverse if you're looking for a maximum)
		- We assume you **can't just analytically figure out** the minimum  it's not straightforward
	- #### Core idea
		- - You **start at a random point** on the curve
		- You work out **which way is down** specifically, the fastest way down (the steepest direction)
		- You take a **small step** in that direction
		- You repeat  keep stepping downward
		- You might **overshoot** the bottom slightly, but you'll correct back
		- Eventually, by always moving downward, you **converge at the minimum**
	- #### Note on dimensions
		- The slide shows this in **2D**, but the same concept applies in **multiple dimensions**  you just find the fastest downward direction across all dimensions

- ![](<../Photos/Pasted image 20260316111950.png>)
	- - In some situations, the function **doesn't have just one dip**  it has **several ups and downs**
	- In these cases, gradient descent can get **stuck in a local minimum**  a dip that looks like the bottom but **isn't actually the overall minimum** of the function
	- There are **variations of the algorithm** designed to handle this problem, but they **won't be covered** in this series
	- The lecturer is just **flagging that these variants exist**
	- For this series, the focus will stay on the **simple version** where there is **only one dip**

- #### Some definitions
	- ![](<../Photos/Pasted image 20260316112115.png>)
	- #### Global minimum
		- A point $x_0$ in a set X is a global minimum of a function $f: X → ℝ$ if for every other point x
			- in X, **f(x₀) ≤ f(x)**
		- In plain terms: it's the point you can pick that gives you the **smallest possible output** from the function
		- The point we want to find
	- #### Local minimum
		- A point **x₀** is a local minimum if there is some value **ε (Epsilon) > 0** such that for all points **within Epsilon distance of x₀**, f(x₀) is still the smallest
		- **everything around it is greater**, but only within that Epsilon range -> go further out and you might drop into another dip
	- #### Gradient
		- - Written as **∇f(x)**  the ∇ symbol is called **nabla**
		- **x** here is a **vector** — representing a point in **n-dimensional space**
		- The gradient is the **partial derivative of f with respect to each axis/dimension:**
		    - ∂f/∂x₁, ∂f/∂x₂, ..., ∂f/∂xₙ
		- In plain terms: it tells you the **rate of change** of the function along each dimension

- #### Differentiation 
	- ![](<../Photos/Pasted image 20260316112615.png>)
	- Eventhough this exact definition is not examinable useful for context
		- #### Quick notes on it
			- - Pick a point **x** on the function
			- Move a tiny distance **h** along
			- Calculate **f(x+h) − f(x)** — the difference in output between the two points
			- Divide by **h** — to get the slope between them
			- As **h gets smaller and smaller**, this gives you the exact slope **at point x**
		- As we know the derivative of a function at a chosen point is the slope of the tangent to the graph at that point
- #### Examples
	- ![](<../Photos/Pasted image 20260316113032.png>)
	- Basic
	- Theres a list of rules and a formula sheet in order to calculate gradients - need to be familair with them for the exam
- #### Vector reminders
	- ![](<../Photos/Pasted image 20260316113207.png>)
	- A vector has two properties: a **magnitude (length)** and a **direction**
	- Typically shown as starting at the **origin** and pointing to an **end point**
	- Example: the vector **(3, 2)** goes from the origin to the point where **x = 3, y = 2**
	- #### Positionless
		- A vector does not have to start at the origin -> it can be made positionless
			- If you have a vector **v = (v₁, v₂)** starting at some point **(i, j)**, it ends up at the point **(v₁ + i, v₂ + j)**
			- So it just describes a movement from wherever you currently are
	- ![](<../Photos/Pasted image 20260316113513.png>)
	- Now really thinking about what this means
		- It takes as input a vector x which represents a point in n-dimensional space
		- It returns a new vector made up of the derivative in each dimension
			- Bascially partially deriving each feature 
	- This output will tell you the slope in every direction at your current point
	- This is what the algorithm uses to know which way to step in order to go to downhill
	- We use this to take a step down and move closer to the global minimum

- ## Video 2 - Gradient Descent Algorithm
	- ![](<../Photos/Pasted image 20260316113856.png>)
	- #### Inputs
		- - **f**  the function you want to find the global minimum of
		- **x⁰**  your **starting point** (picked at random, or near where you think the minimum is)
		- **γ (Gamma)**  the **step size multiplier** (also called the **learning rate** in machine learning/reinforcement learning)
		- **T**  the **number of iterations** (how many times you go through the loop)
	- #### Breaking it down
		- - Take your **current point xᵗ**
		- Calculate the **gradient at that point**  (∇f)(xᵗ)
		- Multiply the gradient by **γ** (controls how big your step is)
		- **Subtract** it from your current position to move **downhill**
		- This gives you your **next point x^(t+1)**
		- Repeat **T times**, then return the final point as your best estimate of the minimum
	- #### Returning final vs Average
		- In ML and in the textbook we return the average of all points visited, to support some correctness proof -> this is not required for the exam
- #### Example
	- ![](<../Photos/Pasted image 20260316114305.png>)
	- Basically walks through the example the notes do not need to be too extensive
		- After one iterations starting on point 10 and learning rate of 0.4
			- ![](<../Photos/Pasted image 20260316114612.png>)
			- Then we do it again
				- ![](<../Photos/Pasted image 20260316114653.png>)
			- Then she does a few more iterations in a spreadsheet to see what it converges to
				- ![](<../Photos/Pasted image 20260316114733.png>)
			- With a learning rate of 0.4 we do not actually get to 0
			- But with some other learning rates we do get straight to 0
			- With some others we overshoot and it bounces around

- #### More complicated example of Gradient Descent
	- We look at an example where the function f has two input variables so not just x 
	- #### Example
		- ![](<../Photos/Pasted image 20260316115302.png>)
		- We present the function in question and then we calculate the partial derivative 
			- #### Reminder on partial derivatives
				- WIth respect to x 
					- We do x squared as normal
					- xy -> y (y is just a constant so stays)
					- -2y -> goes to 0 because y is a constant
					- y^2 -> 0 because therers no x
					- -3 is just a constant anyways
				- With respect to y 
					- Similar logic
				- Notes on this in ML
		- #### First iteration
			- ![](<../Photos/Pasted image 20260316115937.png>)
			- Lets assume our starting co-ordinate is 3,3 we should picture this as a vector really and our learning rate is 0.4
			- Then she performs the calculation
				- Sub the numbers in. 
				- - $2(3) + 3 = 9$
				- $3 - 2 + 2(3) = 7$
					- **Result:** A new vector $\begin{bmatrix} 9 \\ 7 \end{bmatrix}$.
				- ![](<../Photos/Pasted image 20260316120730.png>)
		- #### Several iterations
			- She calculates them on a spreadsheet
				- ![](<../Photos/Pasted image 20260316120837.png>)
				- ![](<../Photos/Pasted image 20260316120904.png>)
- ### Learning a Function from Data
	- The application we learn here is when you have some data and you want to find a function that can predict other points related to that data
	- #### Example
		- ![](<../Photos/Pasted image 20260316121932.png>)
		- Heres an example similar to the lab we did and we want to answer question what is the function f, that will let me predict the running time for any input size?
		- However we can apply to more general machine learning problems
			- ![](<../Photos/Pasted image 20260316122228.png>)
			- In this example for each sample we now have more features
			- We want to predict the age at Death
			- So we want to create a function such that when we input a new person we can predict their age at death
		- #### How we do it
			- ![](<../Photos/Pasted image 20260316122437.png>)
			- Assume the function is linear - we assume a linear model (in ml terms)
			- Then we want to learn these weights 
		- #### Example
			- ![](<../Photos/Pasted image 20260316123014.png>)
			- #### Setup
				- - You have data points with measurements **x1, x2, ... xn** that you believe predict a variable **y**
				- You assume the function is **linear** (no squares, no x1×x2 terms), of the form:
				    - **f(x) = w₀ + w₁x₁ + w₂x₂ + ... + wₙxₙ**
				- **w₀** is a constant, and **w₁ to wₙ are the weights** — these are what you want to learn
				- This is called a **model**  the assumption you make about the shape of the function before fitting it
			- #### Goal
				- - You start with a **random guess at a line**
				- You want to adjust it to be **as close as possible to all the data points**
			- #### How to measure closeness
				- - For each data point, you measure the distance between what the **function predicts** f(xᵢ) and what the **data actually says** yᵢ
				- Total distance to minimise:
				    - d(f(x₁), y₁) + d(f(x₂), y₂) + d(f(x₃), y₃) + d(f(x₄), y₄) + d(f(x₅), y₅)
			- #### Least squares
				- - Instead of taking the absolute value, you **square each difference**: **(f(xᵢ) − yᵢ)²**
				- Squaring always gives a **positive number**
				- It also makes the **maths easier** than using absolute values
	- #### Least Squares Error
		- ![](<../Photos/Pasted image 20260316123314.png>)
		- This defines the objective function in ML the thing we want to optimise

- #### Example of learning a function from Data
	- We work with this example
		- ![](<../Photos/Pasted image 20260316123947.png>)
		- This is not noisy data and this is very exact
		- She picks an easy function so we see how the algorithm works
	- #### Setting it up
		- ![](<../Photos/Pasted image 20260316124127.png>)
		- First thing we do is guess some line with that assumption of a linear model
			- ![](<../Photos/Pasted image 20260316124157.png>)
			- Then we measure the distance of each data point to the line using least squared so she does it for one point
				- ![](<../Photos/Pasted image 20260316124256.png>)
			- Then repeats it across all points
				- ![](<../Photos/Pasted image 20260316124338.png>)
				- This is the function that we want to minimize and we want to find the values w0 and w1 that minimize it
			- Using gradient descent once we have the function we want to minimise 
				- We need to find its partial derivative with respect to $w_0$ and $w_1$ 
				- But looking at this its difficult to do that so she applies some maths to make this easier to work with
					- She expands the first bracket first and adds them all together 
						- ![](<../Photos/Pasted image 20260316125029.png>)
						- Now we need to find the partial derivative of the bottom equation with respect to $w_0$ and $w_1$ 
					- #### Calculating the derivatives
						- ![](<../Photos/Pasted image 20260316125404.png>)
						- Once we have the derivatives what do we do?
						- ![](<../Photos/Pasted image 20260316131801.png>)
						- We start with w0 as 0 and w1 as 1 
						- Essentially we apply the gradient descent formula over and over
							- ![](<../Photos/Pasted image 20260316132103.png>)
							- Notice in ML we also discover other ways to get these weights sometimes in a one shot way instead of iterative
						- w0 and w1 came out as 4.25, 5.25
					- Picking gamma is a black art and affect the result greatly
	- #### Reading
		- Gradient descent fails if its not convex and has multiple dips which means it can converge to a local minimum instead of global
		- If the **step size (γ) is too large** → it can **overshoot** the minimum and end up further away
		- Not much in the reading 