- ![](<../Photos/Pasted image 20260327101524.png>)
- #### Introduction
	- CNNs are an alternative to multilayer perceptrons and widely used in image understanding here we will be mainly going through the architecture of CNNs
	- We also go into deep learning before that and understand what that actually is
- ![](<../Photos/Pasted image 20260327103257.png>)
- ##### Some core definitions
	- Neural Network based: Deep learning refers to techniques for learning that specifically use neural networks
	- Representation (Feature learning) -> This is a type of representation learning where the model uses a learning method to perform "feature enginerring" and calculate features directly rather than relying on hand designed features created by humans
	- The meaning of deep -> The term deep refers to specifically to the number of layers in the neural network. A deep neural network has many many layers 
- #### Comparison of approaches
	- Classical machine learning we have something like
		- Input -> Hand-designed features -> mapping from features -> Output
	- Representation learning 
		- Input -> Simple features -> Mapping from features output
	- Deep learning -> Input -> Simple features -> Additional layers of more abstract features -> Mapping -> Output ( So it learns the features itself)
	- What do I mean by simple features?
		- This refers to the raw unprocessed data used as initial input where no human effort has been spent hand designing it
			- Like in images the simple features are individual pixel values
			- Natural language -> The simple features are the words
- #### Couple notes on the Hierarchical Context
	- Ai contains machine leearning
	- Machine learning contains representation learning
	- Representation learning contains deep learning

- ![](<../Photos/Pasted image 20260327105023.png>)
- We reinforce a bit the traditional machine learning pipeline
- ##### Traditional Pipeline
	- ##### Feature Extraction (Manual Feature engineering)
		- Instead of using raw data directly, researchers use domain knowledge to design specific features
			- For images: Beyond simple pixel values, researchers use image processing techniques to design
				- Colour properties
				- Lighting conditions
				- Texture
				- Shape of objects
			- For Text: Instead of just using raw words, reasearchers design
				- lingustic features
				- Semantic features
	- #### Feature Refinement
		- Because manually designed features can be noisy or redundant, a second stage of processing is required to create a "new feature representation" of improved quality. This is often called dimensionality reduction. Specific methods include
			- Feature Selection: Choosing which combinations of features perform best together
			- Feature Mapping
				- **Principal Component Analysis (PCA):** A method to find "principal directions" in the feature space where objects differ the most.
				- It acts as a feature compression method to remove noise by projecting data onto these directions
			- Can even use things we know like non linear conversion: Using methods like basis functions or kernel methods to convert linear features into non linear ones
	- #### Prediction
		- Only after these manual engineering and refinement steps is the final feture passed into a predicton model and so on from there
	- The defining trait of this strategy is the high requirement for human intervention and domain specific smarts to decide what the features should be before the model ever sees them

- ![](<../Photos/Pasted image 20260327110206.png>)
- ![](<../Photos/Pasted image 20260327110300.png>)
- In this approach, the manual feature design and post processing stages of traditional machine learning are removed and replaced by a Neural Network
- #### Key characteristics
	- Representation Generator: The neural network acts as the feature extractor, learning to generate high-quality features automatically from raw objects
	- Predictor -> This a model like linear model or a multilayer perceptron that takes the learned features and produces the final decision.
	- End-to-end System: The representation generator and the predictor are trained together. It is called end to end because it takes raw objects as input at one end and returns a decision as output at the other
- #### Modern practice - Foundational models - (Extra question asked by student)
	- You do not often train the entire representation generator from scratch due to the massive data and computing power required so instead you use foundational models (pre-trained models)
		- Pre-trained models: These are trained by others to encode vast amounts of language or visual information
		- Adaptation -> You take the information from the middle of these generators and modify it to suit your specific data or task
	- #### Two ways to use the pre-trained models
		- Fixed feature vectors -> The pre-trained models wights are fixed
			- It provides constant feature vectors to your own predictor
			- You only train the predictor
		- Architectural Integration (Mixed models)
			- You dig into the architecture and use parts of the pre trained network
			- You add extra layers or weights of your own design
			- During training, you do not touch/ change the pre trained part but you train the weights of your added layers
- ![](<../Photos/Pasted image 20260327112336.png>)
- Here we see how end to end systems that process raw inputs directly into high level outputs without visible intermediate feature engineering
- #### Key Examples of End-to-end systems
	- Image similarity
		- Input: A pair of raw images (represented by pixel values)
		- Output: A binary decision (These two images contain similar structures)
	- Video Content Description
		- - **Input:** A video, which the system treats as slices of images characterized by pixel values.
		- **Output:** A text description (e.g., "This video is about volleyball").
	- Text-Based Question Answering
		- - **Input:** Raw text for both a question and a potential answer.
		- **Output:** A decision on whether the answer is correct.
- #### Black Box nature
	- In these systems, the user or developer does not see intermediate numbers or manually designed features. The only raw numbers involved are
		- - **Pixel values** for images.
		- **Word positions** and identification for text.
- #### Industrial and Practical AI
	- These systems are the standard for practical and industrial AI. The primary shift is that all calculations and feature extractions are done automatically by a large network rather than by a human designer.

- ![](<../Photos/Pasted image 20260327113552.png>)
- Not much said here just that we cover RNNs next year and we are going to cover CNNS now

- ![](<../Photos/Pasted image 20260327113717.png>)
- #### Concept of Attention
	- A standard neural network might decide two images are similar but cannot explain why. The attention mechanism is a mathematical operation designed to help the model identify important  information
		- Mechanism -> It uses weight functions to calculate different weights for different parts of the input
		- Identification -> Parts of the input with higher weights are identified as the contributing parts or the most important content for the final decision
		- Human Analogy -> Just as a human identifies two images as similar by focusing on the flowers rather than the background, the attention mechanism helps the network pay attention to the flowers
	- She then covers different networks like CNNS and RNNS (covered next year) and the most popular which are transformers
	- The important thing to note here is that the attention mechanism provides a mathematical way to locate important information, forming the foundation of modern transformers

- ![](<../Photos/Pasted image 20260327114759.png>)
- Here we go into some techniques used to make the training of large deep neural networks more effective as standard gradient descent alone is not enough
- #### Pre-training
	- Instead of starting a network's training from a "random guess," you begin with a model already trained by someone else on a different task or dataset.

	- **Knowledge Transfer:** You use a network that has already captured "good knowledge."
    
	- **Cross-Task Training:** You can train a network on Task B or C to help it perform better on your target Task A.
	- **Examples:** Using models like **ResNet** or **VGGNet** that were originally trained on **ImageNet** data.
- #### Batch Normalization
	- This involves processing the outputs of hidden layers to improve stability.
		- **Mechanism:** For each hidden layer, you **remove the mean** and **scale by the standard deviation** (normalization).
		    
		- **Intuition:** It acts as an extra constraint that restricts hidden layer outputs to a particular region, preventing them from "going anywhere as they like." This helps the network stay focused on a certain solution.
- #### Regularization
	- To prevent overfitting
	- We go more into this later 
- #### Skip connection
	- This is a specific type of network connection famously proposed in **ResNet**.

	- **The Problem:** There is a concern that as information passes through weight layers ($f(x)$), it might lose important information from the original input ($x$).
	    
	- **The Solution:** You take the original input $x$ and **add it back** to the output of the weight layers. This is represented as $f(x) + x$.
	    
	- **Effect:** Empirically, it is observed to improve performance and "ease the training burden." The lecturer notes that while it is an empirical observation used in design, it effectively manages to obtain high-quality results.
- ![](<../Photos/Pasted image 20260327115902.png>)
- We go into this again so we know regularization is used to prevent overfitting by deliberately "distracting" the model so it does not over-focus on the training data
- #### Regularization Techniques
	- ##### Parameter Norm Penalties ## ($L_2$ Regularization)
		- The standard formula is
			- $$O(\mathbf{w}_{NN}) = loss(\mathbf{w}_{NN}) + \lambda \frac{1}{2} \|\mathbf{w}_{NN}\|_2^2$$
			- We add an extra term to the loss function to shift the training focus away from just the training data
	- #### Data Augmentation
		- This involves creating fake data by introducing deliberate changes to the original training set
			- Image Domain: Rotating, distorting, or scaling images
			- Text domain: Changing certain words to other words
	- #### Noise injection
		- - **Weight Noise:** Adding small perturbations to the network weights to move them away from the exact values updated by gradient descent.
		- **Dropout:** Randomly removing a percentage of neurons during training by setting their connections to zero. This is described as being equivalent to adding noise to the weights
	- #### Early stopping
		- Instead of waiting for the model to converge perfectly on the training data, training is stopped earlier to prevent the model from learning the training set "too well" and losing generalization.
	- #### Sparse representation
		- The model is forced to have more zeros in its hidden representations, introducing deliberate "emptiness" to the learned features.
	- #### Ensemble Methods
		- Training multiple models separately and combining their outputs (e.g., through **voting**) to make the final decision. This overcomes overfitting by accounting for the perspectives of many different models.
	- The philosophy with all of this is to deliberately introduce changes to either the model or the data to prevent over focusing on training examples and give the model a chance to generalise

- ![](<../Photos/Pasted image 20260327130224.png>)
- #### Dimensional Neuron Arrangement
	- While traditional MLPs use a 1D arrangement (a flat vector of neurons), CNNs arrange neurons in multi-dimensional grids to preserve the spatial structure of data (like images)
		- 2D Neurons: Arranged by width and height
		- 3D Neurons: Arranged by width, height and depth. This is essential for processing colour channels (RGB) or stacked feature maps.
- #### Specialized Layer types
	- The "recipe" for a CNN involves three main types of layers that perform different functions
		- Convolutional Layers: These are the core building blocks. They apply filters to the input to extract features (like edges, textures, or shapes)
		- Pooling Layers: These layers are used to reduce spatial dimensions (width and height) of the data. This helps decrease the computational load and makes the detection of features more robust to slight shifts in position
		- Fully Connected (FC) Layers: Found at the end of the network, these are identical to standard MLPs. Every neuron in this layer is connected to every neuron in the previous layer to perform the  final classification based on the extracted features
- #### Training COnsistency
	- Despite the unique architecture the math engine behind the CNNs remain the same as other neural networks
		- Optimization -> Using Stochastic Gradient Descent
		- Learning: Relies on Backpropagation to update the weights of the filters and connections
	- Hard to visualise but the depth in a 3D arrangement is the number of feature maps not the number of layers

- ![](<../Photos/Pasted image 20260327132655.png>)
- Here we go through the distinction between 1D, 2D and 3D neural arrangements and how data is structured and passes from one layer to the next
- #### 1-D Neuron Arrangement (MLP)
	- In a standard multilayer perceptron, neurons are arranged in a single line
		- Data Structure: The input to the next layer is a vector
		- Visual: Think of a flat list of values where every neuron in one line connects to every neuron in the next
- ##### 2D Neuron Arrangement
	- Data Structure: The input to the next layer is a matrix
	- Dimensions: It has a defined height (rows) and width (columns)
	- Example: A single colour channel of an image, such as just "Red" channel in an image
- ##### 3D Neuron Arrangement
	- Data Structure: A 3D tensor (extended version of a matrix)
	- Dimensions: It includes height, width, and depth
	- **Colour Images:** A colour image is a 3D tensor where the depth is **3** (one slice each for Red, Green, and Blue).
	- **Videos:** A video adds a time dimension. If you have 10 frames of an RGB video, the depth becomes $3 \times 10 = 30$ slices.
- #### Why does this matter for images
	- The 2D and 3D arrangements are what make CNNs superior for image processing. Unlike an MLP, which flattens an image into a 1D vector and loses the neighbour relationship between pixels, the 3D arrangement preserves the spatial structure (26 x 26 pixels) while accounting for the colour depth.

- #### Convolutional Layer
	- ![](<../Photos/Pasted image 20260327135404.png>)
	- #### Local connectivity
		- At this point I was feeling a bit lost but remember this
			- If you were looking at a large picture of a face, a single neuron doesn't need to look at the **entire** image at once to find an eye; it only needs to look at a **small patch**.
		- In a standard MLP (Fully connected), every neuron has to talk to every single pixel in the previous layer. If you have a 10 x 10 image (100 pixels), one neuron needs 100 connections. Which is a lot of data for one neuron to handle
			- The CNN way: We tell the neuron, "You are only responsible for this tiny 2x2 square of pixels"
			- The receptive field: That tiny 2x2 square is called the receptive field
			- Now instead of 100 weights, the neuron only needs 4 weights
	- #### Weight sharing
		- Imagine you have a magnifying glass (a filter) that is specifically designed to find "vertical lines"
			- Instead of giving every part of the image its own unique magnifying glass, we use the exact same one and slide it across the entire image from left to right, top to bottom
			- Why do this -> If a vertical line represents the edge of a nose, it should not matter if that nose is in the top left corner or the bottom right -> the same vertical line detector should work everywhere
			- Since we use the same weights for the whole image, computer has less to rememeber
	- #### Putting it all together
		- ![](<../Photos/Pasted image 20260327140546.png>)
- ![](<../Photos/Pasted image 20260327140620.png>)
- #### The setup
	- The input -> We have a 7x7 grid. Each cell is labelled $h_{ij}$ (like $h_{11}$ for the top-left corner).
	- The filter (w): A smaller 3x3 grid of weights ($w_1$ to $w_9$). These are the knobs the AI turns during training to learn features like edges or curves
- #### The calculation
	- When you place that 3x3 filter over the top-left corner of the input, you are looking at 9 input values ($h_{11}$ to $h_{33}$). To get **one single number** as an output, you do a simple "match and multiply":
		1. Multiply the top-left input ($h_{11}$) by the top-left weight ($w_1$).
		    
		2. Multiply the next input ($h_{12}$) by the next weight ($w_2$).
		    
		3. ...Do this for all 9 spots.
		    
		4. **Add them all up** and add the **Bias**.

		- This is the $w^Tx + b$
- #### The activation (The Relu Filter)
	- Once you have that sum, you pass it through the ReLU activation function
	- How it works -> If the number is negative, turn it into 0. If its positive, leave it alone
	- Why? -> It helps the network decide if a feature (Like a vertical line) is actually present in that spot or not
- #### Here we see how the sliding function progresses
	- ![](<../Photos/Pasted image 20260327141438.png>)
	- ![](<../Photos/Pasted image 20260327141808.png>)
	- The strides are just shifting one pixel the pattern is like this
		- - **Left to Right:** You start at the top-left corner. You calculate, slide right by 1, calculate again, and repeat until you hit the right edge.
    
		- **Top to Bottom:** Once you finish the first row, you move back to the left side but drop **down by 1 pixel** (because the stride is 1) and start the next row.
	- #### Activation map
		- Notice how the 7x7 input is turned to 5x5 output
		- The reason why is
			- Because the filter has a physical width (3 pixels), it "uses up" some of the margin. You can only fit **five** 3x3 squares across a 7x7 space before you hit the wall. The same thing happens going from top to bottom—you can only fit **five** 3x3 squares vertically.
		- Anyway the resulting 5x5 grid of numbers is called the activation map. It is essentially a map that tells the next layer -> "I found a feature I was looking for in these spots"
		- #### Why is it called an actiavation map
			- If your 3x3 filter is designed to find "horizontal lines," the numbers in the 5x5 output will be **high** where a horizontal line exists in the original image and **low (or zero)** where there isn't one. It is literally a "map" of where that specific feature is "active."
- #### What if we change the stride size to 2
	- ![](<../Photos/Pasted image 20260327142514.png>)
	- Using similar logic to the previous one now we get 
		- ![](<../Photos/Pasted image 20260327142541.png>)
- #### Equation to calculate the activation map
	- ![](<../Photos/Pasted image 20260327142626.png>)
	- Equation given in the picture
	- #### Some real world Tips
		- - **Overlap matters:** If your stride is **small** (like 1), the local regions overlap a lot. This captures more detail but takes more work. If the stride is **large**, you might skip over small details but the process is much faster.
    
		- **The "Padding" Hack:** Sometimes the math doesn't work out to a whole number (e.g., $7.5$). In engineering, we don't just give up; we do **Padding**. We literally draw a border of "0"s around the image to make it bigger until the math works perfectly.
		    
		- **Hyperparameters:** Things like Filter Size and Stride are choices **you** make. There isn't one "correct" number; you adjust them based on how much detail you need to capture from the image.
- ![](<../Photos/Pasted image 20260328134437.png>)
- In this example the 3x3 filter has a specific pattern
	- - **Top row:** all $0$s (Ignore).
	- **Middle row:** all $1$s (Highlight).
	- **Bottom row:** all $-1$s (Contrast/Subtract).
- When this filter slides over the handwritten digit, it is looking for horizontal edges. Because of the 1s and -1s sitting right net to each other, the math will result in a high number only when there is a sharp change from light to dark horizontally
- Now look at the activation map we can see that the horizontal parts  are bright and clear while the vertical parts are much dimmer
- #### Old school vs New school
	- Before deep learning experts would need to make these filters 
	- Now we dont tell the AI what numbers to put in the filter we start with random numbers and say here is a picture of 3 and here is a lable of 3 figure out the filter numbers

- ![](<../Photos/Pasted image 20260328135354.png>)
- Now our filter cannot just be a flat square it has to be a cube that reaches through all the colour layers (Red, Green, and blue) at once
- #### 3D Filter (The "Brick")
	- If your input depth (Like 3 colour channels) you filter must match that depth
		- - **The Rule:** The filter's depth **must** be the same as the input's depth ($d$).
		- So say if the input is 16 x16 x3 and you choose a 2x2 filter size your actual filter brick is 2x2x3 so now we have 12 weights
- #### Why is the output 2D?
	- Even though you are using a 3D brick to scan a 3D image, the output (the Activation Map) is 2D
	- Why? -> Because as that 3D brick sits in one spot, it multiples all 12 of its weightd against the 12 pixels its touching and squashes them down to one number (the weighted sum).
		- You slide the brick left/right and up and down
		- You do not slide it "in and out" of the depth because it already covers the whole depth
		- Since you only slide in two directions (width and height), the map of results is a flat 2D grid
- #### Calculating by size
	- To calculate the size of the activation map we go through an example
		- ![](<../Photos/Pasted image 20260328140359.png>)
	- #### Key takeaway
		- We see how one filter always creates one 2D activation map. If we want a 3D output we need multiple features
- ![](<../Photos/Pasted image 20260328140517.png>)
- Here we explore how if one filter is a magnifying glass for horizontal lines then having multiple filters is like having a team of experts looking for different things like edges circles and colours all at the same time
- ##### Multiple Filters = Multiple Activation Maps
	- In real CNN, we do not just use one filter. We use a set of T filters where T > 1
		- Each filter has its own unique weights (different expertise)
		- Each individual filter produces its own 2D activation Map
		- When you stack those 2D maps together, you get a new 3D volume of data
- #### Dimensions of the output
	- This is highly likely to be on the exam which is being able to calculate the size of this new 3D block
		- Height and width still determined by the sliding equation from before
		- Depth -> The depth output is always equal to the number of filters you used
- #### Example from slide
	- Input 32 x 32 x 3
	- Filter: we have 6 -> 5 x 5 x 3 filters
	- Stride is 1
	- #### The calculation
		- Width/Height -> $\frac{32 - 5}{1} + 1 = \mathbf{28}$
		- Depth: We used 6 filters so depth is 6
		- We have final output as 28 x 28 x 6
- By adding more filters you make the model more expressive so for example filter 1 might find vertical edges
	- Filter 2 might find horizontal edges
	- Filter 3 might find green patches
- By the time you get to the end of the layer, you have not just processed the image you have converted it into a feature map that tells the next layer exactly where every important shape and colour is located

- ![](<../Photos/Pasted image 20260328141517.png>)
- Here we see a complete pipeline of how we take a raw image and pass it through a "pipeline" of several convolutional layers to extract increasingly complex information
- #### The input layer (The only fixed part)
	- The first block in the diagram is your raw data. Its dimensions are not up to you as a designer they are dictated by the task
		- Colour images -> The depth is fixed at 3
		- Videos: -> The depth is determined by the number of frames you are processing
		- Grayscale -> its 1
- #### Hidden convolutional layers (Your design choices)
	- As the data moves from left to right through the "blocks" you (the designer) has total control over the dimensions 
		- Depth -> This is determined solely by the number of filters you choose to apply in that layer
		- The red brackets show the different thicknesses, meaning different layer use different number of filters
		- Height and Width -> These shrink because as you move deeper into the network. This shrinkage is caused by the filter size and stride choices you make for each layer (the shrinking equation comes into play)
- #### The visual
	- Early layers: These have a larger height/width. They look for simple things like edges or colours.
	- Later layers -> Usually have smaller height/width but greater depth (more filters). They combine the simple edges from previous layers to "see" complex shapes like eyes, noses etc

- ![](<../Photos/Pasted image 20260328144109.png>)
- #### The goal: Down-sampling
	- The main purpose of a pooling layer is to reduce the size (height and width) of the activation maps.
		- Why? It saves computational power (fewer parameters to deal with) and helps the model become less sensitive to the exact location of a feature
		- Key detail -> It processes each activation map separately so if you have 6 maps, you get 6 smaller maps back
- #### The method: Max vs Average
	- Unlike the Convolutional layer, there are no weights to learn here we just follow a rule for the numbers in the window
		- **Max Pooling (Most Common):** You look at the numbers in your $2 \times 2$ window and just pick the **largest one**.
		- Could do average pooling as well
- #### Sliding process (Stride)
	- In pool we often use a stride of 2 with a 2x2 filter
		- The result -> This means the windows do not overlap; they sit side by side
		- The Shrinkage -> We cut the height and width of the image 

- ![](<../Photos/Pasted image 20260328150035.png>)
- Now we discuss how the 3D world of CNNs meets the 1D world of MLPs
	- #### The flattening process
		- By the time the data reaches the end of the convolutional and pooling layers its still a 3D volume ( a stack of activation maps). To use an MLP we have turn that  3D block  into a single long list of numbers
			- - **How it works:** You take every single pixel from every single slice and line them up in a row.
				- **The Math:** If your 3D cube is $32 \times 32 \times 5$:
				    
				    - $32 \times 32 = 1,024$ pixels per slice.
				        
				    - $1,024 \times 5 \text{ slices} = \mathbf{5,120}$ **total values**.
				        
				- **The Result:** A 1D vector (array) with 5,120 inputs.
	- #### Passing to the MLP
		- Once its flattened this long list is fed into the MLP and
		- Every one of those 5,120 values connects to every neuron in the next layer (hence the name "Fully Connected").
		- The MLP uses these 5120 features to calculate the final output
	- #### In a nutshell
		- - **Convolutional/Pooling:** Feature **Extraction** (What is in the image?).
    
		- **Fully Connected:** Feature **Classification** (What do those features mean?).
- ### Putting it all together
	- ![](<../Photos/Pasted image 20260328151155.png>)
	- ##### Two main phases
		- - **Feature Learning:** This is the "eye" of the network. It uses a sequence of **Convolution + ReLU** and **Pooling** layers to find patterns. As the transcript mentions, you usually apply a pooling layer after each convolution to keep the data size manageable.
    
		- **Classification:** This is the "brain." Once the patterns are found and **Flattened**, the **Fully Connected** layers and **Softmax** function determine which category (Car, Truck, Van, etc.) the image belongs to.
		- #### When can you skip pooling
			- The lecturer adds a practical engineering tip here: you don't _always_ need a pooling layer. If your **Activation Map** is already small enough after the convolutional step, you can skip the down-sampling. You only use pooling when you specifically need to "reduce the size."
		- #### Prediction Layer (Softmax)
			- For a complete structure, the very last step is usually a **Softmax** function.

			- **The Goal:** It takes the numbers from the final hidden layer and turns them into **probabilities**.
			    
			- **The Result:** Instead of just random numbers, you get a clear output like "98% chance this is a Car, 2% chance it's a Truck."
	- ##### Why are CNNS good at image tasks
		- - **2D/3D Neuron Arrangement:** They don't treat an image like a flat list; they respect its shape.
    
		- **Local Connectivity:** They focus on "local patterns." In the visual world, an "eye" or a "wheel" is a local pattern. By focusing on these small patches, the network understands the world much like we do.