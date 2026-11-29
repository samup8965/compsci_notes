- Develop understanding of machine learning algorithms and how they learn
- How do we use data to train software?


- #### Difference between AI and Machine Learning
	- **What is AI Made Of?** The lecture breaks AI down into several components: machine learning, robotics, natural language understanding, speech processing, computer vision, and haptics. Most current AI falls under _narrow AI_  systems designed for specific tasks  rather than _broad AI_, which would be a fully autonomous, human-like intelligence.

	- **How Machine Learning Works** Using the example of NETtalk, a ground breaking 1980s system that learned to convert written text into speech, the lecturer explained the core machine learning process. The system starts with no knowledge, makes predictions, compares them to the correct answer, measures the error, and adjusts itself to do better next time repeating this thousands of times until it improves significantly.
	
	- **The Classic Machine Learning Workflow** Three key steps are outlined using a cat/dog image classifier as an example:
	
	- First, create a labelled dataset of examples (training and test sets). Second, train the algorithm by showing it examples repeatedly, letting it learn from its mistakes. Third, evaluate the trained model on data it has never seen before  this is crucial to check whether it has genuinely learned to generalise, or has simply memorised the training examples.
	
	- **The Key Takeaway** Unlike traditional programming where rules are hard-coded, machine learning systems teach themselves by learning patterns from large numbers of examples  making them powerful but also dependent on the quality and quantity of the data they're trained on
- #### Machine learning workflows
	- **How Humans Learn** Humans learn through experience trying things, seeing what works, and improving over time. The example of a baby learning to pick up objects illustrates this: repeated attempts gradually train the nervous system to move more accurately.
	- **How Traditional Computers Work** Conventional computers simply follow pre-set rules written in their code. A robotic arm on a factory floor, for instance, only does exactly what its programming tells it to do nothing more.
	- **What Makes Machine Learning Different** Machine learning bridges these two ideas by developing computer systems that learn rules from data themselves, rather than being explicitly programmed with them. This mirrors the human learning process more closely.
	- **Why It's Increasingly Relevant** Two major developments have made machine learning highly practical today  the explosion of available data (the "big data" revolution) and the dramatic increase in computing power. Together, these have turned machine learning from a theoretical concept into a widely applicable real-world tool.
- #### Three main steps
	- ![](<../Photos/Pasted image 20260219153500.png>)
	- #### Video 1
		- ![](<../Photos/Pasted image 20260219153719.png>)
		- ![](<../Photos/Pasted image 20260219153751.png>)
		- ![](<../Photos/Pasted image 20260219153807.png>)
		- ![](<../Photos/Pasted image 20260219153818.png>)
		- **The Setup** The example uses a dataset of items that are either blue circles or green squares, each with a numerical value. Some items have also been given a "star" and some haven't. The goal is to build a model that can predict whether a new item would receive a star or not.

		**The Approach** This is a classic classification problem in machine learning. The dataset is split into two parts a training set, which the algorithm learns from, and a test set, which is used to evaluate how well the trained model performs on data it hasn't seen before.
		
		**The Key Point** The test set acts as a real-world check  it tells us whether the classifier has genuinely learned the underlying pattern (what makes something likely to get a star) or has simply memorised the training examples. Good performance on the test set suggests the model could be useful in practical applications.
- #### Video 2
	- ![](<../Photos/Pasted image 20260219154115.png>)
	- ![](<../Photos/Pasted image 20260219154130.png>)
	- ![](<../Photos/Pasted image 20260219154204.png>)
	- **How Training Works** The algorithm is repeatedly shown examples from the training set over and over until it identifies a pattern  a rule that explains the data. In this case, the rule the machine learned was: _give something a star if it is blue and has a value greater than six._

		**Performance on Training Data** When this rule was applied back to the training data, it got 19 out of 20 correct a 95% accuracy rate. The only mistake was misclassifying one green item.
		
		**The Critical Question** The section ends on an important open question  just because the model performs well on data it has already seen doesn't mean it will perform well on new, unseen data. This is the fundamental challenge in machine learning: a model that has simply memorised training examples may struggle when faced with real-world data it hasn't encountered before. This is why testing on a separate test set is so important
- #### Video 3
	- ![](<../Photos/Pasted image 20260219154512.png>)
	- **Applying the Rule to Test Data** The learned rule  give something a star if it is blue and greater than six  was applied to the test dataset (data the model had never seen during training). Working through each example, the model correctly classified most items, only making one mistake: a item with a value of 9 that did have a star, but which the model incorrectly predicted would not.

		**The Results** The model achieved 90% accuracy on the test data, compared to 95% on the training data. The slight drop is normal and expected  models typically perform marginally better on data they were trained on.
	
		**Why This Matters** The fact that the model performed well on unseen test data (90%) is a positive sign. It suggests the model has genuinely learned a useful rule rather than simply memorising the training examples. This is considered a successful outcome for step 3 of the machine learning workflow  evaluating real-world performance on new data.
- #### Using the model in practice
	- **A Seemingly Successful Model** On the surface, the model looked impressive  95% accurate on training data and 90% on test data. By technical measures, it appeared to be working well.

		**The Recruitment Reveal** The example is reframed as a recruitment scenario, which exposes a serious problem. The blue/green shapes represent male and female applicants, and the numerical values represent aptitude scores. The historical data revealed that the company had been hiring men with aptitude scores above 6, but only hiring women if they scored 9 or above  a clear double standard.
		
		**Bias Baked In** Because the model was trained on this historically biased data, it learned and replicated that bias. It essentially concluded that the company should hire men scoring above 6  encoding an existing prejudice into an automated decision-making system.
		
		**The Bigger Lesson** This is a powerful illustration of one of the most critical problems in machine learning  if the training data reflects historical discrimination or bias, the algorithm will learn and perpetuate that discrimination, presenting it as objective and accurate. High accuracy scores can mask deeply unfair outcomes, making biased models potentially more dangerous than human decision-making because they appear neutral and scientific.

- #### Neural Network
	- **What is a Neural Network?** Neural networks are machine learning algorithms inspired by the human brain. The brain is made up of billions of neurons connected to each other, and computer scientists have created a simplified mathematical version of this structure to use as a powerful classification tool.
	- **How a Single Neuron Works** Each artificial neuron adds up all the signals coming into it. If that total crosses a certain threshold, the neuron "fires" and sends signals on to the next layer of neurons. The strength of connections between neurons (called synapses) can be positive, negative, or weak, controlling how much signal passes through.
	- **A Practical Example  Detecting Diagonals** To illustrate how a network works, a simple example was used where a 3-layer neural network (input layer, hidden layer, output layer) was built to identify diagonal patterns in a tiny 2x2 pixel image. Images are converted into strings of numbers (vectors) and fed into the input layer. The signals then pass through the hidden layer and reach the output neuron  if it fires, the image is classified as a diagonal; if not, it isn't. The example showed the network correctly identifying both diagonal patterns and correctly rejecting a non-diagonal one.
	- **Deep Neural Networks** Modern adaptations called deep neural networks  with many hidden layers have proven extraordinarily powerful at complex tasks like image classification and speech recognition, in some cases approaching human-level performance. They are now widely used in applications ranging from medical imaging to facial recognition

- #### Bias in the data
	- **AI Safety** The paper highlights that AI's ability to make autonomous decisions without human intervention creates unpredictable risks. Unlike traditional safety concerns (e.g. nuclear technology), AI threats require no expensive infrastructure anyone with the relevant skills can create AI tools anywhere. The paper calls for international cooperation to establish universal regulatory standards, as current global regulations remain inconsistent.
	- **Privacy** AI development relies on vast amounts of personal data, creating serious privacy risks. The paper notes that AI can derive private information from public data, and can infer information about third parties beyond what individuals originally consented to share. It calls for stronger legal protections, clearer consent frameworks, and new regulatory approaches suited to the AI era.

#### Stuff I need to do with my group
- Two rotating roles are suggested a coordinator (managing collaboration) and a reporter (communicating outcomes to the tutor).
- #### Activities
	- Activity 3.1 requires students to introduce themselves on the group discussion board, sharing their background, programme, and future aspirations, as well as contact details
	- Activity 3.2 asks groups to agree on a set of ground rules covering how they will communicate, meet, assign tasks, interact with their tutor, and handle situations where a member cannot contribute. This must be submitted by Tuesday.
	- Activity 3.3 is the first graded assignment  a 500-word blog post choosing one of five application areas (Health, Retail and Business, Autonomous Vehicles, Government and Law, or Society and Ethics) and exploring the data available for AI in that area, potential applications, and possible biases. An infographic or diagram must also be included.