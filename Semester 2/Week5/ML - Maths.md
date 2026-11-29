#### Linear algebra basics
- A matrix is just a grid in ML it is represented as 
	- $\mathbf{X} \in \mathbb{R}^{m \times n}$
	- **$m$**: The number of rows (usually represents the number of **samples** or data points).
	- **$n$**: The number of columns (usually represents the number of **features** or variables).
- Some notation to remember
	- **$\mathbf{X}_{i,j}$**: This refers to a single specific number at a "coordinate." Think of it like Excel: Row $i$, Column $j$.
	- **$\mathbf{X}_{i,:}$**: The colon means "everything." So, this refers to **all columns in row $i$** (a specific data sample).
	- **$\mathbf{X}_{:,j}$**: This refers to **all rows in column $j$** (all values for a specific feature).
- Vectors special cases
	- **Row Vector**: A matrix with only one row ($1 \times n$).
	- **Column Vector**: A matrix with only one column ($m \times 1$).
- Example
	- Looking at the matrix $\mathbf{A}$ in your image:

$$\mathbf{A} = \begin{bmatrix} 1.2 & 4 & -0.4 \\ 3 & 0 & 1 \end{bmatrix}$$

- If I asked for the element at $\mathbf{A}_{2,1}$, we look at the **2nd row** and **1st column**, which is **3**.
    
- The 3rd column, $\mathbf{A}_{:,3}$, is the vertical slice $\begin{bmatrix} -0.4 \\ 1 \end{bmatrix}$.


- #### Special matrices
	- Square matrix -> A matrix where the number of rows equals the number of columns
	- Identity matrix -> This is a square matrix with ones on the main diagonal and zeros everywhere else
		- In ML it acts like the number 1 so multiplying a matrix by $\mathbf{I}$ doesn't change it.
		- Diagonal matrices are the same but the number on the diagonal can be any real so its like a weights identity
	- Some notation
		- The document uses the notation $\mathbf{D} = \text{diag}([d_1, d_2, \dots, d_n])$. This is basically a shorthand way of saying: "Take this list of numbers and stick them on the diagonal of a grid of zeros".

			- **For example:**
			
			- If $\mathbf{x} = [3, 7, 2]$, then:
			
			$$\text{diag}(\mathbf{x}) = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 7 & 0 \\ 0 & 0 & 2 \end{bmatrix}$$
- #### Matrix operations
	- ### Transpose ($\mathbf{X}^T$)

		- The **transpose** is formed by "flipping" the rows and columns.
	- #### Sum operation
		- To add two matrices they must be the same size and you just add corresponding positions
			- ![](<../Photos/Pasted image 20260308152341.png>)
	- #### Multiplication
		- Scalar multiplication just multiplying everything by the same thing
			- ![](<../Photos/Pasted image 20260308152525.png>)
		- Matrix multiplication
			- **Rule of Dimensions**: To multiply $\mathbf{X}$ and $\mathbf{Y}$, the **number of columns** in $\mathbf{X}$ must match the **number of rows** in $\mathbf{Y}$.
			- If $\mathbf{X}$ is $m \times n$ and $\mathbf{Y}$ is $n \times p$, the resulting matrix will be $m \times p$.
			- #### Example
				- We will multiply a $2 \times 2$ matrix **A** by a $2 \times 2$ matrix **B**.

$$\mathbf{A} = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}, \quad \mathbf{B} = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$$
		- Now when doing this an important thing to bear in mind is
			- $(\mathbf{XY})_{ij} = \sum_{k=1}^{n} \mathbf{X}_{ik} \mathbf{Y}_{kj}$.
			- The number of rows width must match the coolumn length 
			- The result of this is
				- $$\mathbf{C} = \begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}$$
				- **Non-Commutative**: If you tried to calculate $\mathbf{BA}$ instead of $\mathbf{AB}$, you would get a completely different result: $\begin{bmatrix} 23 & 34 \\ 31 & 46 \end{bmatrix}$.
			- The number of columns in the first matric must match the number of rows in the second
				- Look at second number 
				- Look at first
				- So its like the inner pair must be the same
		- #### Weird transpose rule
			- $(\mathbf{AB})^T = \mathbf{B}^T\mathbf{A}^T$
			- If we had
				- - Suppose $\mathbf{A}$ is $3 \times 2$ and $\mathbf{B}$ is $2 \times 5$.
				- The **inner dimensions** (the 2s) match.
				- The result $\mathbf{AB}$ is a $3 \times 5$ matrix.
			- Now if we transpose we get
				- the $3 \times 5$ becomes a **$5 \times 3$** matrix.
			- If we tried to individually transpose
				- - $\mathbf{A}^T$ becomes $2 \times 3$.
				- $\mathbf{B}^T$ becomes $5 \times 2$.
				- If we tried to multiply it would not work so we need to swap them
	- #### Trace
		- This applies only to square matrices
			- **Trace ($\text{tr}(\mathbf{X})$):** This is simply the sum of all elements on the main diagonal.
			- **Property to note:** $\text{tr}(\mathbf{AB}) = \text{tr}(\mathbf{BA})$. This is a rare case where the order of multiplication doesn't change the final result.
	- #### Inverse
		- **Inverse ($\mathbf{X}^{-1}$):** The inverse is a unique matrix that, when multiplied by the original, gives you the Identity matrix: $\mathbf{XX}^{-1} = \mathbf{X}^{-1}\mathbf{X} = \mathbf{I}$.
		- Not all square matrices have an inverse. If one doesn't exist, we call the matrix **singular** or **non-invertible**.
	- #### Inner dot product
		- ![](<../Photos/Pasted image 20260308153941.png>)
		- We have explored this already
	- #### Norms: Measuring length
		- In ML, we often need to know how big a vector or matrix is. We use norms for this
			- **Euclidean Norm ($L_2$-norm):** This is the standard "straight-line" distance from the origin.
				- **Formula:** $\|\mathbf{x}\|_2 = \sqrt{\sum x_i^2}$.
			- **$L_1$-norm:** Also known as the "Manhattan distance," it is the sum of the absolute values: $\|\mathbf{x}\|_1 = \sum |x_i|$
			- **Frobenius Norm:** This is like the $L_2$-norm but for an entire **matrix**. You square every single number in the grid, add them all up, and take the square root.
	- #### Symmetric Matrices
		- symmetrical matrix is one where if you take its transpose its still the same
		- If you have a square matrix and you want to create a symmetric one
			- **Formula:** $\mathbf{A} = \mathbf{X} + \mathbf{X}^T$ is always symmetric.

- ### Partial derivatives and gradient
	- In a level maths we dealt with functions like $y = f(x)$ where y changes based on just one thing which is $x$.
	- In machine learning, however your error or loss usually depends on thousands of different weights
	- Partial derivatives is the tool we use to see how output changes when we tweak just one of those variables while keeping everything else frozen
		- #### Examples
			- Given $f(x, y, z) = x^2 + 3xy + z + 1$:
			- **To find $\frac{\partial f}{\partial x}$: 
				- Treat y and z as constants so
					- The derivative of $x^2$ is $2x$.
					- The derivative of $3xy$ is $3y$ (because $3y$ is just a constant multiplier)
					- Derivative of z and 1 are 0
					- Result: $2x + 3y$.
			- To find $\frac{\partial f}{\partial y}$: Treat x and z as constants so $x^2$ becomes $0$.
				- The derivative of $3xy$ (where $3x$ is the constant) is $3x$. $z$ and $1$ become $0$.
				- Result is 3x
- #### What is gradient
	- This is a way if collecting all those individual partial derivatives into a single list vector it is written as
		- $$\nabla_{\mathbf{x}} f = \left[ \frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \dots, \frac{\partial f}{\partial x_n} \right]$$
		- In our example from before the gradient is
			- $f(x, y, z) = x^2 + 3xy + z + 1$, the gradient is the vector $[2x + 3y, 3x, 1]$.
- #### Gradient with respect to a matrix
	- If you have a function $f(\mathbf{X})$ where the input $\mathbf{X}$ is an $m \times n$ matrix, the gradient $\nabla_{\mathbf{X}} f$ will **also be an $m \times n$ matrix**.
	- The top-left entry of the gradient is the partial derivative with respect to the top-left entry of the weights ($\frac{\partial f}{\partial x_{11}}$).
	- The bottom-right entry of the gradient is the partial derivative with respect to the bottom-right weights ($\frac{\partial f}{\partial x_{mn}}$).
	- #### How do we calculate it
		- ![](<../Photos/Pasted image 20260308160230.png>)
	- #### Example
		- ### 1. The Setup

			- We define our matrix $\mathbf{X}$ as:

$$\mathbf{X} = \begin{bmatrix} x_{11} & x_{12} \\ x_{21} & x_{22} \end{bmatrix}$$
			- And our function $f(\mathbf{X})$ is:

$$f(\mathbf{X}) = x_{11}^2 + x_{12}^2 + x_{21}^2 + x_{22}^2$$
			- ![](<../Photos/Pasted image 20260308160420.png>)
			- $$\nabla_{\mathbf{X}} f = \begin{bmatrix} 2x_{11} & 2x_{12} \\ 2x_{21} & 2x_{22} \end{bmatrix}$$
- #### Linear and Quadratic functions
	- #### Linear
		- We apply this now to a linear function so if our function is a dot product
			- $f(\mathbf{x}) = \mathbf{w}^T\mathbf{x}$, the partial derivative with respect to any $x_i$ is simply the corresponding weight $w_i$.
			- Therefore, the entire gradient vector is just the vector of weights:

$$\nabla_{\mathbf{x}} f(\mathbf{x}) = \mathbf{w} \text{}$$

			- ![](<../Photos/Pasted image 20260308160848.png>)
	- #### Quadratic
		- In matrix terms a quadratic function is written as
			- $$f(\mathbf{x}) = \mathbf{x}^T\mathbf{A}\mathbf{x} = \sum_{i=1}^n \sum_{j=1}^n a_{ij}x_ix_j \text{}$$
			-  **$\mathbf{x}$**: Your input data or weights.
			- **$\mathbf{A}$**: A square matrix that "weights" the interactions between different variables.
			- If $\mathbf{A}$ is the identity matrix $\mathbf{I}$, this formula just becomes $x_1^2 + x_2^2 + \dots + x_n^2$, which is the squared length of the vector.
		- #### Gradient of a quadratic function
			- #### Example
				- Say we have a model with only two weights $x_1$ and $x_2$. You want to find the gradient of the total squared error so you know how to update those weights to make the error smaller
					- Let's say your error function is $f(\mathbf{x}) = 5x_1^2 + 8x_2^2$.
				- #### Put into matrix form
					- To use the rule on the slide, we represent this as $f(\mathbf{x}) = \mathbf{x}^T\mathbf{A}\mathbf{x}$.
					- Our variables are $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$.
					- Our "Weighting Matrix" $\mathbf{A}$ is a **Diagonal Matrix**:
						- $$\mathbf{A} = \begin{bmatrix} 5 & 0 \\ 0 & 8 \end{bmatrix}$$
					- The slide says the gradient is $\nabla_{\mathbf{x}} f(\mathbf{x}) = \mathbf{A}^T\mathbf{x} + \mathbf{A}\mathbf{x}$. Because our matrix $\mathbf{A}$ is **symmetric** (it looks the same if you flip it), we use the shortcut: **$2\mathbf{Ax}$**.
					- $$\text{Gradient} = 2 \times \begin{bmatrix} 5 & 0 \\ 0 & 8 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$
					- ![](<../Photos/Pasted image 20260308162449.png>)