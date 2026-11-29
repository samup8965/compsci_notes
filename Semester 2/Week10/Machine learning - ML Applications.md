
- Just need to do the first and second parts

- ![](<../Photos/Pasted image 20260508091512.png>)


- ##### Putting it all together - Summary of the different chapters
	- ![](<../Photos/Pasted image 20260508091629.png>)
	- ![](<../Photos/Pasted image 20260508091915.png>)
	- ![](<../Photos/Pasted image 20260508092114.png>)
	- ![](<../Photos/Pasted image 20260508092208.png>)
	- ![](<../Photos/Pasted image 20260508092421.png>)
	- ![](<../Photos/Pasted image 20260508092606.png>)
	- He goes through the machine learning pipeline so
	- Step 1
		- before coding you evaluate the nature of the task. Most tasks will fall into these four categories
			- Supervised learning
			- Unsupervised learning
			- Classification
			- Regression
			- Usually the type of data you have labeled or unlabeled dictates the task you can actually perform
	- Step 2
		- Data collection: Gathering the data we need
		- Data processing (Chapter 3)
			- - **Limited Data:** Handling small datasets.
			- **Scaling:** Using techniques like **Normalization** and **Standardization**
			- Handling gaps in the dataset
		- Data Splitting - Also week 3
			- Dividing data into training, Validation and Test sets
				- Using bootstrapping
				- Some only use training/test, validation is standard for model tuning
	- Step 3: Model development
		- Model selection
			- Linear models? Neural networks
		- Model Training
			- We want to update learnabale parameters within the model
				- Gradient descent, Backpropagation for neural networks
			- Loss functions (week 5) the training objective like MSE for regression and cross entropy for classifcation
		- Model evaluation
			- Does the model meet quality requirements
				- Using techniques like k-fold cross validation
				- Metrics beyond just the loss function -> Accuracy, f1 score MAE, MAPE
		- Question asked
			- While a loss function (like MSE) can technically be used to evaluate a model, real-world tasks often require additional metrics.
				- Loss functions minimise error during training
				- Evaluation metrics -> Used by humans to judge real world utility
- ![](<../Photos/Pasted image 20260508094727.png>)
- Then he goes through an example of the whole things so say we have a scenario where we have a dataset of images with labels (identifying each as a dog or cat)
	- Step 1
		- **Type:** This is a **Supervised Task** because the dataset contains labels (ground truth)
		- **Category:** It is a **Classification** task (identifying the category of the image).
	- Step 2
		- **Data Splitting:** The data must be divided into training, validation, and test sets.
		- Data processing: A crucial step for images is Data scaling
			- - - **Reason:** Pixel values can vary significantly; they should be scaled into a finite range (e.g., between 0 and 1) to ensure consistency.
	- Step 3
		- **Model Selection:** For image data, a **Neural Network**—specifically a **Convolutional Neural**
		- This is because it performs better on visual data
		- Then we do model training
			- **Optimization:** Use **Gradient Descent** and **Backpropagation**.
			- **Loss Function:** Use **Cross-Entropy Loss**, as this is standard for classification tasks
		- Model evaluation -> Primary metric is accuracy 
- ### Now we move to Typical challenges
	- ![](<../Photos/Pasted image 20260508095410.png>)
	- These challenges are primarily associated with step 2 being data preparation and step 3 being model development
	- Some typical challenges include
		- We discussed limited data in previous weeks some others are
	- When it comes to Data processing we have
		- - **Data Scaling:** Ensuring data is within a specific scope using **Normalization** or **Standardization**.
    
		- **Missing Values:** Deciding how to handle gaps or null entries in the dataset.
	- Advanced data and Integration challenges
		- Multi-modal data integration: Combining different types of data (images, text and numerical data) into one system
		- Imbalanced data: When one class (healthy) significantly outweighs another (disease) making it harder for the model to learn the minority
		- **Outliers:** Data points that differ significantly from other observations, which can skew results.
		- **Noisy Data:** Irrelevant or "garbage" data that can interfere with the model’s ability to find patterns.
		- **High Dimensionality:** Dealing with datasets that have a very large number of features or variables.
	- For the exam we discuss -> data scaling, missing values and the advanced data and integration challenges


- ![](<../Photos/Pasted image 20260508101313.png>)
- In real world health datasets, features often have different units and numeric ranges
	- The risk of Raw data
		- If features are fed into a model without processing, the model may overfit to features with larger numbers (insulin which ranges 0 to 800) and ignore features with smaller ranges like age. This unfairly biases the prediction toward the variable with the largest scale
	- The solution? Scaling techniques
		- Normalaization
			- **Goal:** Scale features to a value between **0 and 1*
			- **Equation:** $x_{scale} = \frac{x - x_{min}}{x_{max} - x_{min}}$
			- Use this if you dont care about the underlying distribution of the data
		- Standardization
			- G**oal:** Scale features to a **Gaussian distribution** with a **mean of 0** and a **standard deviation of 1**.
			- **Equation:** $x_{scale} = \frac{x - \mu}{\sigma}$
			- When to use: Use this if your data or tsk has an underlying assumption of a specific distribution
	- Whatever you do you must apply the transformation to both training and the test dataset
- ![](<../Photos/Pasted image 20260508103312.png>)![](<../Photos/Pasted image 20260508103312.png>)
- Missing values are common in real world health data like patients forgetting to record glucose levels. Leaving these unaddressed can lead to biased models and reduced performance
- The goal -> Data imputation
	- The objective is to find alternative values to replace the missing white circles in your data with estimated black circles so the model can process the dataset effectively
- Potential Solutions: Three Categories
	- ![](<../Photos/Pasted image 20260508103840.png>)
- We see a case study in the slide it tells us that
	- **Insulin:** Almost **50%** of rows have missing values.
	- **Skin Thickness:** Roughly **30%** missing values
	- **Glucose/BMI:** Very low percentage of missing values (near 0%).
- For exam be ready to identify the most appropiate method for a given feature based on its clinical relevance and the amount of data missing


- ![](<../Photos/Pasted image 20260508104059.png>)


	- ![](<../Photos/Pasted image 20260508104705.png>)
	- ![](<../Photos/Pasted image 20260508104720.png>)
	- ![](<../Photos/Pasted image 20260508104742.png>)
	- ![](<../Photos/Pasted image 20260508104755.png>)
	- The key takeaway is that selection of an imputation method must be based on the characteristics and the needs of the task
		- Always fit the imputation on the training data and apply the same transformation on validation/test

- ![](<../Photos/Pasted image 20260508105228.png>)
- In complex fields like cancer research, a single patient provides data in many formats
	- Text, images, biological data
- The hurdle is that you cannot use one single model for everything. For example, a CNN is good for scans but not for text based medical records.
- Solutions
	- Early fusion
		- **Process:** 1. Transform different data types (images, text, etc.) into **latent embeddings** (vectors of the same dimension). 
		2. Combine (fuse) these embeddings into a single feature vector **first**. 
		3. Feed the fused vector into **one single model** for training.
		4. Timing -> You do the complex processing/fusion earlier and train the model later
			1. Pros -> Simpler at the final stage because you only train and manage one model
			2. Requirement -> Requires good domain knowledge of the data to perform effective embedding in the first place
	1. Late fusion
		1. **Process:**
			1. Train **separate, specific models** for each data type (e.g., Model 1 for images, Model 2 for text).
			    
			2. The models provide individual outputs or predictions.
			    
			3. **Combine** the outputs of these trained models at the very end to reach a final decision.
		2. Timing -> You train the specific models first and perform the fusion later
		3. **Pros:** Highly **flexible**. You can use the absolute best model architecture for each specific data type
		4. But you must ensure the outputs of the different models are on the same scale so they can be aggregated
	2. Understand timing and model count


- ![](<../Photos/Pasted image 20260508110300.png>)
- Imbalanced data and outliers bias the model toward the **majority class**, leading to poor generalization and unreliable predictions for minority groups.
	- In figure 2 we see the diabetes dataset there are 500 patients without diabetes but only 268 with it. Hence the model with favour the no-diabetes pattern because it sees it more often
	- **Outliers (Fig 3):** In tumor cell data, "High Risk" cells typically have a cell fraction around **0.7**. However, some data points appear at **0.2** or **0.4**. These are outliers numbers that are abnormal for that specific class.
- ##### Some solutions
	- Addressing Outliers (Thresholding)
		- You can set a threshold
			- _Example:_ If a normal cell fraction for high risk is known to be above 0.5, any data point below **0.5** can be safely **deleted or removed** from the dataset.
	- Addressing Imbalance: SOlution 1 - Sampling
		- The goal of sampling is to balance the classes so the model pays equal attention to both.
			- **Oversampling:** Increasing the number of samples in the **minority class** (e.g., duplicating or generating new "diabetes" cases).
			- **Undersampling:** Reducing the number of samples in the **majority class** (e.g., removing some "no-diabetes" cases).
	- Addressing Imbalance: Solution 2 - Weighted Learning
		- Instead of changing the data you change the loss function
			- You introduce a weight parameter before the loss item
			- You assign a higher weight to the minority class. This forces the loss function to pay more attention to the minority class during the training process, even if there are fewer samples

- ![](<../Photos/Pasted image 20260508111031.png>)
- Noisy data can mislead model training, cause overfitting and reduce reliability 
	- Robustness paradox
		- A small, slight amount of noise can actually help a model become more robust and generalize better.
	- But if the noise is too high as seen in fig 4 the model will fixate on noise patterns instead of true biological signal like shape of cell
- Solutions - Denoise methods
	- **Filtering Approaches:** Traditional methods used if the background noise or location of the noise is known.
	- **Deep Learning Denoising:** Advanced AI methods (e.g., NVIDIA's **Noise2Noise**) can transform a heavily noisy input into a "Denoised Result" that is significantly clearer.
- Batch Effect Correction (Systematic noise)
	- Batch effects are systematic biases arising from technical inconsistencies rather than biological
		- **The "Kilburn Building" Analogy:** If everyone takes a photo of the same building with different phones, the images will differ due to camera brand, resolution, and lens quality. Those differences are "Batch Effects."
		- Biological example -> Data from the same disease cell type might look like two completely different groups simply because they were collected in different labs or machines
	- Batch effect correction algorithms merge these datasets which prevents a model like clustering to incorrectly classify data into two groups based on the machine rather than actual biology



- ![](<../Photos/Pasted image 20260508112151.png>)
- High dimensionality occurs when a dataset has an extremely large number of input features. Common in advanced biological data
	- Overfitting: Models may learn noise or specific details of the high dimensional data that dont generalize to new sets
	- **Computational Burden:** Processing thousands of features per sample requires massive memory and power.
	- Makes it harder to understand which features drives the decisions
- Examples of this
	- - **scRNA-seq (Single-cell RNA sequencing):** A typical dataset can have millions of cells, with **1,000 to 5,000 variable genes** per cell.
	- **Spatial Transcriptomics:** Combines gene expression with spatial locations, adding even more complexity.
- Solutions
	- Instead of deleting features randomly we can use methods to compress the data while keeping the most important information 
		- - **PCA (Principal Component Analysis):** A traditional method to find the most important "directions" in the data.
		- Autoencodsers -> A neural network structure that compresses input features into a lower dimensional latent space before reconstructing them. You then perform the task on the compact latent vectors
	- Feature selection - Sparse learning
		- Involves identifying and keeping the most important features or connections
			- **Redundancy:** Research shows that up to **95% of parameters** in some models are redundant or useless.
			- Regularization like l1 encourage sparsity helping the model ignore unimportant connections
			- "Pruning" away the useless 95% of neurons or connections results in a much cheaper, faster, and simpler model.




- So now we move to challenges with model development
- ![](<../Photos/Pasted image 20260508113638.png>)
- 
	- So once the data is prepared, you must select the appropriate model. This decision is influenced by two factors
		- Data type
			- Numerical/Static data: Like handwritten digit recognition, an MLP or CNN is common
			- Sequential/Text data: For **Text Generation**, you generally require recurrent architectures like an **LSTM (Long Short-Term Memory)** to handle the sequence.
		- Model complexity
			- You must assess your hardware and funding before you choose a model
				- - **Exponential Growth in Complexity (Fig 10):** Since the deep learning era began around 2012, the complexity of AI models has increased rapidly. Currently, the computation used to train notable AI systems **doubles every six months**.
				- The training cost: Training state of the art models from scratch is extremely expensive
					- _Example:_ To train a model at the level of **GPT-3 Large**, it would cost approximately **billions of pounds**.
					- _Practical Reality:_ Because of these costs, most universities and research groups cannot train these large models from scratch.
	- ![](<../Photos/Pasted image 20260508113710.png>)
	- O


- ![](<../Photos/Pasted image 20260508114300.png>)
- While performance is important, interpretability is critical for building trust and ensuring reliability. This is especially true in high stakes fields like clinical applications and disease prediction
- Users like clnicians and docts and patients need to understand how a model reached a specific conclusion before they can trust and act on its results
- The black box problem
	- This challenge is most common with complex models like Deep neural networks
		- **Complexity:** These models have thousands of interconnected neurons and layers.
		- **The "Mystery Box":** While we know these models are powerful and "work," it is often impossible to tell which specific connection or feature led to a particular output (e.g., identifying an image as an apple).
		- **Consequence:** Because the internal decision-making process is hidden, deep learning is often referred to as a **"Black Box."**
- So interpretability refers to how understandable the model structure is and we want to move it away from black box


- ![](<../Photos/Pasted image 20260508115142.png>)
- White box modelling is a method where the internal logic and operations of the model are explicitly clear and understandable to humans 
- Example of this
	- ![](<../Photos/Pasted image 20260508115611.png>)


- ![](<../Photos/Pasted image 20260508115644.png>)
- Last one is result interpretability
	- SO while model interpretability focuses on the structure of the AI, result interpretability focuses on how understandable and actionable the output is for domain experts
- Feature importance
	- In high-stakes research, like finding protein biomarkers for breast cancer, scientists use AI to sift through massive amounts of data to find what truly matters.
		- The process: AI analyzes thousands of different protein expression to identify which ones distinguish a cancer cell from a normal cell
		- The output (Fig 15) -Algorithms for **feature importance selection** show that while there are many inputs, only a small handful are "super important."
		- AI results are not the final words. The result must be given back to biologists and tested in a wet lab to ensure the AI finds are right
- Uncertainity 
	- Knowing how confident is important 
	- With uncertainity the model provides a confidence level often shows like a shadow or shaded area
		- Models are usually highly confident in linear sections of data but have low confidence at turning points where data may be sparse
	- Clinical value -> If AI predicts cancer with only 5 percent confidence a doctor may feel relaxed but keep monitorung
		- If AI predicts cancer with 99 percent confidence, it triggers immediate, additional testing to confirm
