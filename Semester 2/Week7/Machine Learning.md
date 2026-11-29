- ![](<../Photos/Pasted image 20260320095133.png>)
- ANNs were originally designed to mimic the human brain
	- The goal is that scientists wanted to simulate how a biological cell works to understand human intelligence
	- We have moved away from trying to perfectly copy biology and now incline to performing specific tasks
- Some history 
	- ![](<../Photos/Pasted image 20260320095828.png>)
	- ![](<../Photos/Pasted image 20260320095931.png>)
	- #### Some notes on the history
		- **Perceptrons (1957):** The "Ancient" ancestor. It’s the simplest form of a single artificial neuron.
		- **Convolutional Neural Networks (CNNs) (1969/1980s):** The foundation of **Computer Vision**. Even though they became famous recently, the "Neocognitron" idea started in the 60s.
		- **Recurrent Neural Networks (RNNs/LSTM) (1982/1997):** The foundation of **Natural Language Processing (NLP)** before "Transformers" took over. They were designed to handle sequences (like sentences).
		- #### Engine of AI: Backpropagation
			- **What it is:** It is essentially the "Chain Rule" from calculus applied to the Gradient Descent we learned in the last lecture.
			- **Why it matters:** It allows us to calculate the gradient for millions of weights across many layers efficiently. Without this, "Deep" learning would be computationally impossible.
			- #### 2010s
				- She marks **2010** as the turning point where "Deep Learning" became a household name. This happened because of two things:

					1. **Massive Data:** The internet provided enough training examples.
					    
					2. **GPUs:** Graphics cards allowed us to run the matrix math of backpropagation thousands of times faster than a standard CPU.
- ![](<../Photos/Pasted image 20260320100552.png>)
- We start by looking at the units which is what the network is built up from
	- **The Units:** A network is simply a collection of individual units called **Artificial Neurons**.
	- **The Connection:** The "intelligence" doesn't come from one super-neuron, but from how these neurons are connected. By wiring them together, they can approximate complex, nonlinear functions that a single linear model (like the ones we studied in the last lecture) could never handle.
- ![](<../Photos/Pasted image 20260320100852.png>)
- We break down the structure of a neuron into three functional stages that map to computer code so we have
	- **Inputs (Dendrites):** The cell receives multiple signals from other neurons. In AI, these are our **input features** ($x_1, x_2, \dots, x_n$).
	- **Connection Strengths (Synapses):** Not all signals are equal. Some connections are strong, and others are weak. In AI, we call these **Weights** ($w_1, w_2, \dots, w_n$).
	- **Accumulation (Cell Body):** The neuron sums up all these weighted signals in its nucleus.
	- - **Firing (Axon):** If the total accumulated signal is "strong enough," the neuron fires a signal to the next cell. In AI, this is handled by an **Activation Function**.
- This is naive but its enough for our purposes

- ![](<../Photos/Pasted image 20260320101213.png>)
- #### Mapping it to the maths
	- **Synapses/Connections (Weights):** Each input signal ($x_1, x_2, \dots, x_d$) is a scalar value. These are scaled by a weight ($w_1, w_2, \dots, w_d$), which represents the "strength" or "connection" of that signal.
	- **The Adder (Summation):** This is where the accumulation happens. The model sums the weighted inputs and adds a **bias ($b$)**. - Like the linear model
	- Activation function ($\phi$): This represents the firing part of the neuron. It is a function used to change the output or squash the amplitude of the signal based on whether the accumulated signal is strong enough
- #### The equation
	- $$y = \phi \left( \sum_{i=1}^{d} w_i x_i + b \right)$$
	- Bear in mind that for a neuron given d inputs, it is modelled by d + 1 parameters (the d weights plus the 1 bias)
- ![](<../Photos/Pasted image 20260320101841.png>)
- We go through a few different choices for the activation function
- Identity function
	- Simplest version where the output is exactly the same as the input. No change occurs to the signal
	- Threshold function
		- Performs strict binary firing so either fires 1 or -1
	- Sigmoid and Tanh
		- - **Sigmoid:** Outputs a value between **0 and 1** using the formula $\phi(v) = \frac{1}{1 + \exp(-v)}$.
		- **Tanh (Hyperbolic Tangent):** Outputs a value between **-1 and +1**.
	- **Rectified Linear Unit (ReLU):** Extremely popular in computer vision/image understanding.
		- If the input is negative, it outputs **0** (the neuron does not fire).
		    
		- If the input is positive, it outputs the **input value itself** ($\phi(v) = v$).
- ![](<../Photos/Pasted image 20260320102231.png>)
	- On its own, one neuron is essentially just a multi-input, single output linear model. It calculates a weighted sum of inputs plus a bias
	- The nonlinearity is injected by the activation function 
	- She points out that a single neuron by itself does not offer much in terms of complex processing or firepower
	- The magical results come from connecting many of these units together
- ![](<../Photos/Pasted image 20260320102559.png>)
- The SLP expands the single neuron model by organizing units into two distinct sections
	- Input layer: These are input features on the left we have an example of one neuron the input layer is just the neuron receiving  the input features
		- When we scale instead of passing it to one neuron we pass it to multiple
	- Output layer -> In the single example its just one neuron but now we have a column of neurons each which get inputted 
	- We have a multi-input, multi-output linear model - still linear though
- ![](<../Photos/Pasted image 20260320103429.png>)
- Hidden layers are like something more which is added between the input layer and the output layer
	- You can add many layers in between as she shows. Within each of these hidden layers you can add as many neurons as you like - these neurons have the same formulation as before
	- A connection rule is that each neuron in a hidden layer connects to the outputs from the previous layer
	- #### Why is this powerful
		- Hidden layers allow the model to formulate more complex, nonlinear functions
		- Partial solutions
			- Each hidden node finds a partial solution to the problem. These partial results are then combined by the next layer to find the final answer
		- The flexibility allows you to build models with many hidden layers and many neurons so we have a arbitrary architecture
- #### XOR Example
	- ![](<../Photos/Pasted image 20260320104159.png>)
	- ![](<../Photos/Pasted image 20260320104214.png>)
	- As shown in the first slide the XOR creates a specific pattern of four data points
		- **Class 0 (Zero):** Located at $(0,0)$ and $(1,1)$.
		- **Class 1 (One):** Located at $(0,1)$ and $(1,0)$.
	- If you look at this plot, these points are arranged diagonally. The lecturer points out the critical issue -> this is not a linear classification problem such that you cannot draw a single straight line (a linear separating boundary) that puts all the ones on one side and all the zeros on the other so the single layer perception would fail
	- #### How hidden neurons come in handy
		- In slide 13 we see Multi layer perception with a hidden layer. Each hidden neuron acts as a tool to find a partial solution
			- Hidden neuron 1: Finds one linear boundary (One line)
			- Hidden neuron 2: Finds a second linear boundary 
			- The output node: Its job is to combine these two partial solutions
		- By combining the two lines the network creates a non linear boundary like a V and now the problem is separable so AI can correctly classify
- ![](<../Photos/Pasted image 20260320105052.png>)
- We show what happens when we keep adding complexity so more layers and more neurons 
- Looking at the XOR problem
	- - **0 Hidden Layers:** Only a single straight line is possible. It fails the XOR test.
    
	- **1 Hidden Layer:** Can form a "V" or a wedge shape (as we saw in the previous slide).
	    
	- **2 Hidden Layers:** Can create even more intricate shapes.
- Can also look at another classification problem meshed classes and see a similar pattern
- #### Is bigger always better?
	- A student asks if more layers automatically mean more accuracy. The lecturer’s answer is a clear **no**:

	- **Solution Space:** Adding layers gives you a **bigger solution space** (more possible functions). However, a simple problem like XOR doesn't _need_ a massive solution space. Using a giant model for a small problem is unnecessary.
	    
	- **The "Monster" Problem:** If the model is huge but you don't have enough high-quality **training data**, it becomes "a monster to handle." You will struggle to find the best solution in that vast space.
- #### Modern AI bottleneck
	- - **Data Consumption:** Today’s massive neural networks require an enormous amount of training data to "fill" that large solution space effectively.
    
	- **Hardware:** This is why companies like NVIDIA are focused on faster GPUs. Handling these "larger neural networks" requires immense computing power to navigate the complex math.
- ![](<../Photos/Pasted image 20260320110412.png>)
- We formally define MLP which is also known as Feed-Forward Artificial Neural Network. It establishes the rules for how many nodes or neurons should be in each section of the model
	- #### Structure of an MLP
		- - **Input Layer:** The yellow squares.
    
		- **Hidden Layer(s):** The blue circles (must have at least one).
		    
		- **Output Layer:** The green circles.
	- #### Formalizing Node counts
		- The number of neurons in the outer layers is usually fixed by the data, while the inner layers are up to the designer
		- Input Layer Count: This is equal to your **feature dimension** (the number of input features in your data). If you have 10 features, you have 10 input nodes.
		- Output Layer Count: This is task specific 
			- - For a binary classification, you might have two neurons.
    
			- To predict a 1,000-dimension vector, you would have 1,000 neurons.
		- Hidden Layer/Neuron Count
			- These are **hyperparameters**. As the transcript notes, we don't know the "best" number in advance. We have to make a guess and then find the best setting through **hyperparameter tuning** based on the specific data and task.
- ![](<../Photos/Pasted image 20260320111003.png>)
- We present a practical example of MLP and demonstrates how to calculate the total number of parameters (weights and biases) that a model must learn which is a common exam question
- #### Architecture: 9-4-2
	- - **Input Layer:** 9 input features ($x_1, \dots, x_9$).
    
	- **Hidden Layer:** 4 hidden neurons.
	    
	- **Output Layer:** 2 output neurons.
	- #### Input to hidden
		- Each neuron has one weight per input plus one bias
		- Inputs per neuron is 9
			- Parameters per neuron is 9 weights + 1 bias
			- WE have 4 hidden neurons
			- so 10 x 4 is 40 parameters
	- #### Hidden to output
		- Inputs per neuron is 4 
		- Parameters per neuron is 4 weights + 1 bias = 5
		- Total parameters = 5 x2 = 10
	- We get 50
- #### Formulation equations
	- **Hidden Neuron output ($z_j$):** Takes the weighted sum of all 9 inputs ($x_i$) plus a bias ($b_j^{(h)}$) and applies the activation function $\phi$.
	- **Output Neuron output ($y_k$):** Takes the weighted sum of the 4 hidden outputs ($z_j$) plus a bias ($b_k^{(o)}$) and applies the activation function $\phi$.
- Practice this for the exam

- ![](<../Photos/Pasted image 20260320112154.png>)
- Here we use a simple one input to one output scenario to show how the function landscape changes. Even with just a single input the model can go from a single line to something crazy. 
- Here is the example we show using differenting number of hidden layers can effect the landscape and we use sigmoid as the activation function
- She notes that while we use usually use the same activation function within a single layer we can switch between different ones
- ![](<../Photos/Pasted image 20260320112300.png>)
- **Random Weights:** The complex curves shown in the graph (red, black dashed, and blue dotted lines) are generated using **random weights**. This shows the potential "shape" the model can take before it is even trained.
- #### Reading the architecture
	- ![](<../Photos/Pasted image 20260320112824.png>)
- #### Model expressivity
	- The lecturer emphasizes that the flexibility of these shapes shows how **expressive** a model can be.

	- By changing the **architecture** (layers/neurons) and the **weight values**, you can obtain functions with almost any shape.
	    
	- This explains why MLPs are so powerful: they can "wrap" themselves around nearly any data pattern, no matter how nonlinear it is.
- ![](<../Photos/Pasted image 20260320152434.png>)
- #### Mapping function Perspective
	- Another way to view this is as a powerful nonlinear mapping function
	- **Original Features ($x$):** The raw data in its $D$-dimensional space ($x_1, \dots, x_d$). In this space, the relationship between data points is often nonlinear and messy.
	- The Transformation ($z = \phi(x, W_{NN})$): Everything from the input layer to the last hidden layer acts as a complex function. It takes x and warps it into a new space
		- **New Features ($z$):** The output of the final hidden layer ($z_1, \dots, z_D$) represents a set of "better" features.
	- #### Neural Networks vs Basis functions
		- In basis functions we had to choose functions like $x^2$ to create new features
		- With neural networks this is a learned mapping. Instead of a human picking the basis functions we train the weights so the network finds the best way to transform the data into a space where prediction becomes linear
- ![](<../Photos/Pasted image 20260320153152.png>)
	- After the hidden layers have cleaned up the data into new features, we finally need to make a decision or a prediction
	- #### Output layer
		- The output layer is often called the prediction layer
			- In a standard setup the output layer takes the new clean features and performs a linear prediction. Because the hidden layers did the hard work of untangling the data, the output layer only needs to do a simple calculation to classify the examples or predict a value
			- #### Modern variation
				- Nowadays its not just a simple linear layer. Sometimes the prediction layer itself is another small, simple multilayer Perceptron that does some final bit of processing before spitting out the final answer
	- #### Putting it together
		- - **Input:** Raw materials ($x$).
    
		- **Hidden Layers (Feature Learning):** Processing the raw materials into refined parts ($z$).
		    
		- **Output Layer (Prediction):** Assembling those parts into the final product (the prediction).
	- ![](<../Photos/Pasted image 20260320153752.png>)
	- #### Preparing the input
		- We explain how a 2D image is turned into a format the MLP can understand 
			- **The Image:** An image of a digit (like "3") is a grid of $28 \times 28$ pixels.
			- Grayscale values: Each pixel is a number. 0 is black, 1 is white and everything in between is gray.
			- The vector: The grid is "flattened" into one long vector. Since 28x28 = 784, the input layer must have 784 nodes
	- #### Task and Architecture
		- Input an image and classify it into one of the 10 classes 
		- The output layer is therefore 10 neurons
		- The hidden layers: Here the architecture with two hidden layers each containing 16 neurons 
	- #### Calculating the weights (Exam Practice)
		- Based on the architecture 784-16-16-10, 
		- #### Layer 1 (input to hidden 1)
			- Parameters per neuron: 784 weights + 1 bias = 785
			- 785 x 16 = 12560
		- #### Layer 2 (Hidden 1 to hidden 2)
			- Parameters per neuron 16 weights + 1 bias = 17
		- #### Layer 3 (Hidden 2 to Output)
			- Parameters per neuron: 16 weights + 1 bias = 17
			- 17 x 10 = 170
		- 12,560 + 272 + 170 = 13,002 

- ![](<../Photos/Pasted image 20260320160315.png>)
- Now we move from architecture which is more about how the network is built to training which is how the network learns
- #### Two ways
	- ##### Hebbian Learning
		- - **Inspiration:** This is a biological approach. It is based on the idea of how neurons in the brain strengthen their connections.
    
		- **The Logic:** Often summarized as "neurons that fire together, wire together." It is a variational method that doesn't necessarily rely on a mathematical "error" signal, but rather on the correlation between the activity of connected neurons
	- #### Gradient-Based Training
		- - **Inspiration:** This is rooted in **Optimization Theory**.
    
		- **The Logic:** This is what we’ve been discussing with Gradient Descent. It involves calculating an error (loss), finding the gradient of that error, and mathematically moving the weights to minimize that error. This is the foundation of most modern AI training.
- ![](<../Photos/Pasted image 20260320160743.png>)
- If we translate the complex scientific description into simple logic rules for artifical neural networks
	- Rules 1 -> If the neurons on both sides of a synapse (connection) are activated at the same time, the strength of that synapse should be increased. In our model, this means we increase the weight w
	- Rule 2 (Asynchronous activation): If one neuron fires but the other does not (they are not synchronsied), then the connection is weakened or eliminated. In our model, we decrease the weight.
- #### Translation to AI math
	- When the slide talk about connection strength, it refers to the numerical weight we have been calcualting
	- Activation = Signal (x or y): When she says activated simultaneously she means the input signal and the output result are both on high values

- ![](<../Photos/Pasted image 20260320161448.png>)
- We identify two specific signals that determine how a weight ($w_{ij}$) changes:
	- **Pre-synaptic signal ($x_i$):** This is the input signal sent from **neuron $i$**.
	- **Post-synaptic signal ($z_j$):** This is the output signal fired by **neuron $j$**.
- The idea is that the connection between these two neurons should only be uodated based on their individual activities
- #### Weight update formula
	- The general formulation is $\Delta w_{ij} = F(x_i, z_j)$ in its simplest form its written as 
		- $$\Delta w_{ij} = \eta x_i z_j$$
		- **$\Delta w_{ij}$:** The amount of change to the weight.
		- **$\eta$ (eta):** The **learning rate**, which controls how much we adjust the weight in one step.
		- **$x_i z_j$:** The multiplication of the input and output.
			- - If both are positive/active simultaneously, the result is a positive increase to the weight (strengthening the connection).
			- If either is zero, the weight does not change.
	- #### Stability issues
		- This can be unstable because the rule only ever adds to the weight when both neurons fire, the weights can grow infinitely large over time if there isnt a mechanism to weaken them or stop growth
- ![](<../Photos/Pasted image 20260320162106.png>)
- In this case we are trying to teach a single layer Perceptron to mimic an AND gate
- #### The setup: Simulating an AND Gate
	- **The Goal:** We want the neuron to learn that if it sees two positive inputs ($1, 1$), it should fire a positive output ($1$). Otherwise, it should fire a negative output ($-1$).
	- The data: The table shows four training samples.
		- Each has two inputs ($I_1, I_2$)
		- Target output ($O$).
	- The architecture
		- 2 input nodes $I_1$ and $I_2$
		- **1 Output Neuron:** $z_1$
		- **3 Parameters to Train:** $w_{11}$ (weight for $I_1$), $w_{21}$ (weight for $I_2$), and $b_1$ (the bias).
		- We use the bias trick to treat the bias as a weight connected to constant input of 1
	- #### Applying the Hebbian Math
		- How we apply the update formula $w_{ij}^{(t)} = w_{ij}^{(t-1)} + \eta x_i z_j$.
		- For this example the learning rate **$\eta$ is set to $1$**.
		- To update the weights using a sample, we look at the received signal x and the fired signal z
			- - **For $w_{11}$:** It connects $I_1$ to the output. So, $\Delta w_{11} = (I_1 \times O)$.
    
			- **For $w_{21}$:** It connects $I_2$ to the output. So, $\Delta w_{21} = (I_2 \times O)$.
			    
			- **For $b_1$:** It connects the constant $1$ to the output. So, $\Delta b_1 = (1 \times O)$.
	- #### Step by step logic
		- If we use the first sample from the table we do this
			- - **Update $w_{11}$:** New weight = Old weight + $(1 \times 1)$.
    
			- **Update $w_{21}$:** New weight = Old weight + $(1 \times 1)$.
			    
			- **Update $b_1$:** New weight = Old weight + $(1 \times 1)$
			- What are we doing 
				- We are taking the input and the output for each if it was sample 2 we would do
					- If we used the second sample ($1, -1, -1$):

					1. **Update $w_{11}$:** New weight = Old weight + $(1 \times -1)$.
					    
					2. **Update $w_{21}$:** New weight = Old weight + $(-1 \times -1)$.
- ![](<../Photos/Pasted image 20260320163454.png>)
- our initial weights are all 0 then we do the calculation we did in the previous slide 
- Using the rule $w_{new} = w_{old} + (Input \times Output)$,
- After step 1 we get 1 for all 
- Geographically this looks like The equation of the line is now $I_1 + I_2 + 1 = 0$ 
	- The line in the bottom is the decision boundary created by those new weights
- #### We repeat this
	- ![](<../Photos/Pasted image 20260320163901.png>)
	- ![](<../Photos/Pasted image 20260320163925.png>)
	- ![](<../Photos/Pasted image 20260320163952.png>)
	- The pink line remains which separates the points from each other and can separate the one case from all the other cases
- ![](<../Photos/Pasted image 20260320164205.png>)
- In this example we start with the weights as 0 but now we start from the bottom up and then if we apply the rule over and over 
	- ![](<../Photos/Pasted image 20260320164300.png>)
	- ![](<../Photos/Pasted image 20260320164315.png>)
	- ![](<../Photos/Pasted image 20260320164330.png>)
	- The line is the same 
	- #### Key takeaway with the order of shuffling
		- The order in which you show the examples to the network changes the path the weights take and we see with the two examples
		- In modern practice
			- We don't manually design the order. Instead, we **shuffle** the data and feed it to the model. If we want to repeat the training, we shuffle it again to ensure the model isn't biased by the sequence of data.
	- We stufy Hebbian eventhough its not used on the massive complex neual networks of 2026 it has biological inspiration
	- But we see how its instable and often fails to converge when the model becomes complex
- ### Gradient Based Training
	- ![](<../Photos/Pasted image 20260320192503.png>)
	- This is the actual common practice
	- #### Training workflow
		- We use the neural network weights ($W_{NN}$) to transform raw inputs ($x$) into new features ($z$).
		- These features ($z$) are sent to a linear predictor (with its own weights $W_P$ ) for tasks like classification or regression
		- Instead of training layers separately we train the neural network weights ($W_{NN}$) and the predictor weights ($W_P$) **simultaneously** using a single loss function based on the final prediction.
	- #### Optimization Methods
		- Nothing new or fancy here because the methods are the same ones used for simpler models
			- **Stochastic Gradient Descent (SGD):** Updating weights after every single training sample
			- **Mini-batch Gradient Descent:** Updating weights after processing a small group (batch) of samples. This is the standard in practice.
	- This is more accurate because it directly minimizes a specific error which is the loss
	- And unlike Hebbian which can grow weights infinetly, gradient based methods are stable and converge.

- ![](<../Photos/Pasted image 20260320193215.png>)
- #### Shows the whole thing - Two part machine
	- **The Feature Extractor (Red Box):** This includes the **Input Layer** and all the **Hidden Layers**. Its job is to take the "Original Features $x$" and compute the "New Features $\phi(x, W_{NN})$." As noted in the black box at the bottom, this creates an **effective representation** of the data.
	- **The Prediction Layer:** This is the final layer that takes those new features and tries to solve the task (like identifying a digit).
- #### The loss function
	- **Inducing a Loss:** The prediction layer generates an output, which is compared to the **Ground Truth** (the correct answer).
	- **Ground Truth Injection:** Because this is **Supervised Learning**, the loss function compares what the model _thought_ the answer was versus what the actual answer _is_.
	- **The Parameters:** The loss function ($Loss(\phi(x, W_{NN}), W_P)$) depends on both the neural network weights and the predictor weights. We minimize this loss to find the best settings for all these weights at once.
- #### Training Pipeline
	- ![](<../Photos/Pasted image 20260320193602.png>)
	- Similar to what we have seen before
	- We Construct the model function so we decide on the archtitecture are we choosing a single Neuron, Single player perception or a multilayer perception
	- Then you construct the loss function so you decide how to measure error based on your specific task
		- - **Sum-of-squares error:** Used if you are doing **Regression**.
		- **Cross-entropy loss:** Used if you are doing **Classification**.
		- **Perceptron criterion:** A classical method the lecturer mentions she will explain later, though it isn't used much in modern AI.
	- Then we do model training which is optimising the loss function 
		- Use Stochastic Gradient Descent for this
- ### Case Study to better show everything
	- ![](<../Photos/Pasted image 20260320194000.png>)
	- In this specific case study the objective is to train the simplest possible unit
		- The model: A single neuron model
		- The formulation: As shown in the equation $y = \phi \left( \sum_{i=1}^{d} w_i x_i + b \right)$, the neuron takes a weighted sum of d inputs, adds a bias and applies an activation function
		- The target is that we only need to optimize the specific weights and the bias for this one single unit
		- The loss function we are using here is the perceptron criterion which is a specific way to measure error for this classical model
			- Optimization method: Stochastic Gradient Descent - weights are updated after looking at one training sample at a time
	- ![](<../Photos/Pasted image 20260320194449.png>)
	- The percepton of Rosenblatt is specifically defined by two things
		- Task -> It was developed strictly for binary classification so separating data into two distinct groups
		- Activation function: Unlike modern MLPS that may use Sigmoid or ReLU, Rosenblatts perceptron is restricted to a threshold function
			- $$\text{output} = \begin{cases} 1 & \text{if } \mathbf{w}^T\tilde{\mathbf{x}} \geq 0 \\ -1 & \text{if } \mathbf{w}^T\tilde{\mathbf{x}} < 0 \end{cases}$$
		- Model is linear so can only find a separate line to separate classes
- ![](<../Photos/Pasted image 20260320195905.png>)
- $$\mathbf{w}^{(t+1)} = \mathbf{w}^{(t)} + \eta y_i \tilde{\mathbf{x}}_i$$
	- - **$\eta$ (eta):** The learning rate (must be $> 0$).
	- **$y_i$:** The ground truth label ($1$ or $-1$).
	- **$\tilde{\mathbf{x}}_i$:** The feature vector for the sample.
	- The red box constraint -> You only update the weights using a misclassified sample. If the neuron gets the answer right, the weights do not change
- #### The implementation
	- Start with random weights (typically between -1 and 1)
	- Loop for a set number of iterations
	- Sample processing: For every training sample $(x_i, y_i)$
		- Calculate the Activation -> see what the neuron predicts with current weights
		- If the prediction does not match the label $y_i$, apply the update rule
	- The loop continues until the samples are correctly samplified or the iteration limit is reached
- #### Hennian vs Perceptron Learning
	- The algorithm is smarter than the Hebbian rule
	- Hebbian: Updates based on correlation (if the neurons fire together). It can be unstable because it keeps updating even if the model is already doing a good job
	- Perceptron -> Updates based on error. It is specifically designed for binary classification and stops changing once it finds a line that separates the classes

- ![](<../Photos/Pasted image 20260320200822.png>)
- We define the objective function as a sum specifically targeting mistakes
	- $$O(\mathbf{w}) = - \sum_{i \in \text{Misclassified Set}} y_i (\mathbf{w}^T\tilde{\mathbf{x}}_i)$$
	- Correctly Classified: If the neuron gets it right, the penalty is zero and the model does not care about easy samples it already understands
	- Incorrectly classified -> If the neuron fails, it applies a penalty equal to the amplitude of the error
	- The logic is 
		- Since $y_i$ is the ground truth (1 or -1) and $\mathbf{w}^T\tilde{\mathbf{x}}_i$ is the prediction, a misclassification means they have opposite signs. Multiplying them results in a negative number. The leading **negative sign** in the formula turns that into a positive "penalty" score that the model wants to reduce to zero.
- ![](<../Photos/Pasted image 20260320201358.png>)
	- Here we show the process of Stochastic gradient so we take the error loss funtion we partially derive it with repect to the weights
	- In Gradient descent we do
		- $$\mathbf{w}^{(t+1)} = \mathbf{w}^{(t)} - \eta (\text{Gradient}) = \mathbf{w}^{(t)} + \eta y_i \tilde{\mathbf{x}}_i$$
		- Which is what we showed earlier
- ![](<../Photos/Pasted image 20260320201822.png>)
- - **Case 1 & 2 (Correct Classification):** If the true label and the activation output match (both $-1$ or both $+1$), the model is already correct. **No change** is made to the weights.
- **Case 3 & 4 (Misclassification):** If the labels do not match, the weight update is triggered.
	- **If True Label is $-1$ (but prediction was $+1$):** You **add $-\eta \tilde{\mathbf{x}}_i$**. This effectively "pushes" the decision boundary away from that feature vector to make it less likely to be classified as positive next time.
	- **If True Label is $+1$ (but prediction was $-1$):** You **add $+\eta \tilde{\mathbf{x}}_i$**. This "pulls" the boundary toward the feature vector to help classify it as positive in the future.

- ### Backpropagation
	- ![](<../Photos/Pasted image 20260320204451.png>)
	- #### What is backpropagation?
		- The technical definition: It is a method for calculating the gradient of the loss function with respect to every single weight in every layer of the network. The gradient tells us exactly how to adjust a weight to reduce the error
		- The intuitive definition
			- It is a process of calculating the error contribution of each individual neuron. After the network makes a prediction, we look at the total error and pass pack the blame  to each neuron that contributed to that mistake
	- #### The mechanics: Chain Rule and Layers
		- Composite functions: Because a neural network is designed in layers, the final loss is a composite function (function within a function). The output of Layer 1 becomes the input for layer 2 and so on
		- The chain rule: To calculate the gradient of a composite function we must use this rule from calculus
			- $$\frac{dz}{dx} = \frac{dz}{dy} \times \frac{dy}{dx}$$
			- This allows the error signal to be multiplied layer by layer as it travels from the output back to the input
	- #### Information flow
		- - **Feed-forward:** Data flows from input to output to make a prediction.
    
		- **Back-forward:** Information about the error flows from output to input to update the weights.
- ![](<../Photos/Pasted image 20260320205403.png>)
- If we only optimize the $Loss(\mathbf{w}_{NN})$ based on training data, the model might become too complex and meorize the data which leads to overfitting
- We use $L_2$ Regularisation (Weight Decay)
	- $$O(\mathbf{w}_{NN}) = loss(\mathbf{w}_{NN}) + \lambda \frac{1}{2} \|\mathbf{w}_{NN}\|_2^2$$
	- **Regularisation Term:** Using the **$L_2$ norm** (the sum of the squared weights). This penalizes the model for having very large weights.
	- Large weights indicate the model is working too hard to fit specific data points so by keeping the weights small the model remains simpler and more smooth which helps it generlize better
	- #### 3. The Hyper-parameter $\lambda$

		The parameter **$\lambda$ (lambda)** controls the "strength" of the regularisation:
		
		- **$\lambda \geq 0$:** It is a **hyper-parameter** that must be set before training.
		    
		- **High $\lambda$:** Forces weights to be very small (prevents overfitting but might cause underfitting).
		    
		- **Low $\lambda$:** Allows the model to focus more on the training data (allows for more complexity).
- ![](<../Photos/Pasted image 20260320205915.png>)
	- ![](<../Photos/Pasted image 20260320210054.png>)
	- The core question
		- To perform dgradient descent, we need to know the gradient for every layer so to solve it. It would be 
			- $$\frac{\partial O}{\partial \mathbf{W}^{(h_1)}}, \frac{\partial O}{\partial \mathbf{W}^{(h_2)}}, \frac{\partial O}{\partial \mathbf{W}^{(h_3)}}, \frac{\partial O}{\partial \mathbf{W}_p} = ?$$
		- #### Why is this hard?
			- Because layer 3 depends on layer 2 and layer 2 depends on layer 1 you cannot calculate the derivative for $\mathbf{W}^{(h_1)}$ witout knowing what happened in the layers after it
			- This is why we need backpropagation. The error signal must start at the output where the loss is measured and flow backwards through the chain to reach the weights at the beginning 
	- ![](<../Photos/Pasted image 20260320212239.png>)
	- This is where we show the feedforward information flow, which is the first half of the training process. This is the stage where the network actually thinks or makes a prediction so that it can calculate its error 
	- #### The feedforward effect
		- - **Step 1:** Raw input $x$ is processed by Hidden Layer 1 to create $z^{(h_1)}$.
    
		- **Step 2:** That result ($z^{(h_1)}$) is passed to Hidden Layer 2 to create $z^{(h_2)}$.
		    
		- **Step 3:** That result ($z^{(h_2)}$) is passed to Hidden Layer 3 to create the final feature representation $z$.
		    
		- **Final Step:** Those features are fed into the prediction layer to calculate the **Objective Function $O$** (the loss).
	- #### Why feedforward
		- The arrows at the bottom of the diagram (blue, red, and green) emphasize that each layer's output is the **input** for the next layer.

		- As the lecturer says, you start from the "original feature" and "move forward."
		    
		- This is exactly why MLPs are called **Feedforward Neural Networks** ->the signal never loops back during the prediction phase.
	- #### The math of the composite function
		- The equations at the bottom show the "nested" nature of the network that we discussed earlier:

		- $z^{(h_2)}(z^{(h_1)}, \mathbf{W}^{(h_2)})$ literally means "the output of layer 2 depends on what layer 1 gave it."
		    
		- You cannot calculate the loss $O$ until every single layer in front of it has finished its own calculation.
	- ![](<../Photos/Pasted image 20260320213027.png>)
	- #### Direction of calculation
		- Unlike the forward pass, this process starts at the end (the loss) and works its way back to the beginning (the input layer)
			- **Step 1:** Calculate the gradient for the prediction weights ($\mathbf{W}_p$).
			- **Step 2:** Move back to Hidden Layer 3.
			- **Step 3:** Move back to Hidden Layer 2, then Layer 1.
		- Doing the math by hand is not neccessary in the real world but understanding the flow is important
	- #### Chain rule in action
		- The colored boxes at the bottom show the **Chain Rule** equations required for each layer. Notice how the equations grow longer the further back you go:
			- **Hidden Layer 3 (Green):** Needs two terms.
			    
			- **Hidden Layer 2 (Red):** Needs three terms.
			    
			- **Hidden Layer 1 (Blue):** Needs four terms.
		- As we discussed earlier you must know the graident of the layers after you are to calculate the gradient of the current layer
	- #### Reusing information
		- This "Backward" flow is computationally brilliant because of **Dynamic Programming**.

		- To calculate the blue box (Layer 1), you don't start from scratch.
		    
		- You simply take the result you already calculated for the red box (Layer 2) and multiply it by one more derivative. This makes backpropagation much faster than calculating each layer's error independently.
	- ![](<../Photos/Pasted image 20260320214411.png>)
	- ![](<../Photos/Pasted image 20260320214455.png>)
	- - **From Loss to Layer 3 (Green):** The calculation for Layer 3's weights starts with the gradient of the loss with respect to the output ($\frac{\partial O}{\partial \mathbf{z}}$).
    
	- **From Layer 3 to Layer 2 (Red):** Notice the blue and green boxes inside the red box. The math we just did for Layer 3 is **passed back** and plugged directly into the equation for Layer 2.
	    
	- **From Layer 2 to Layer 1 (Blue):** The orange and brown boxes indicate that the accumulated error from the later layers is passed all the way back to the very first hidden layer.
	- #### The efficiency of it all
		- If you look at the blue box (Layer 1), it looks like a nightmare of a calculation. However, because of backpropagation:

		- You don't actually calculate $\frac{\partial O}{\partial \mathbf{z}} \times \frac{\partial \mathbf{z}}{\partial \mathbf{z}^{(h_2)}}$ again.
		    
		- You simply take the "result" you already have from the red box and multiply it by the local derivative of Layer 1.
- #### Some examples
	- ![](<../Photos/Pasted image 20260320215202.png>)
	- The goal here is to separate the red dots from the blue dots using a standard MLP trained with Cross entropy loss and stochastic Gradient descent. Data follows a moon shape that is not separable by a simple straight line
	- #### Impact of lambda
		- ![](<../Photos/Pasted image 20260320215512.png>)
- ![](<../Photos/Pasted image 20260320215641.png>)
- These are some of the calculations we may need to do in an exam setting so
	- For example calculating the total number of parameters so here I will give you the answer but doing this by hand is needed
		- The lecturer defines a "simple" network with the following structure:

		- **Input Layer:** 2 neurons ($x_1, x_2$).
		    
		- **Hidden Layer:** 1 layer with 2 neurons ($z_1, z_2$).
		    
		- **Output Layer:** 2 neurons ($\hat{y}_1, \hat{y}_2$).
		    
		- **Parameters to Train:** * **8 Weights:** $w_1$ through $w_8$.
		    
		    - **4 Biases:** $b_1, b_2$ (feeding the hidden layer) and $b_3, b_4$ (feeding the output layer).
		        
		    - **Total:** 12 parameters.
		- We use the sigmoid as activation instead of a hard threshold
			- **Why Sigmoid?** It is "differentiable," meaning we can calculate its gradient. This is a strict requirement for the **Backpropagation** steps we just learned.
	- #### Exam expectations
		- - **Forward Pass:** Given specific values for $x$ and $w$, calculate the values of $z_1, z_2$ and the final predictions $\hat{y}_1, \hat{y}_2$.
    
		- **Backward Pass:** Given a target value ($y$) and a loss (like Mean Squared Error), use the chain rule to calculate how much one specific weight (e.g., $w_1$) should change.
	- ![](<../Photos/Pasted image 20260320220232.png>)
	- ![](<../Photos/Pasted image 20260320220659.png>)
- Need to be able to do the forward pass calulcations 
- Need to be able to do the backward pass caluclations 
- Look at the final bit of the lecture when you are ready to practice
	- Go on discussion forum apparently theres a mistake on the slides