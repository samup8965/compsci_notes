#### Welcome video
- - T**he Power of Data:** Understanding how data serves as the essential "fuel" for AI learning processes.
    
- **Facial Recognition Mechanics:** Examining how algorithms analyse human profiles and the current real-world applications (e.g., crime prevention in public spaces).
    
- **Convenience vs. Privacy:** Exploring the trade-off between streamlined living (like cardless ATMs and smart homes) and the risk of a "Big Brother" surveillance state.
    
- **Existential Risks:** Addressing the "Stephen Hawking" perspective evaluating if advanced AI poses a genuine threat to the survival of the human race.
    
- **Media vs. Reality:** Comparing the hyper-intelligent AI depicted in movies and TV to the actual capabilities of current state-of-the-art technology.
    
- **Expert Debate:** Engaging with specialists to weigh the societal benefits against the potential dangers of AI development.

- #### Generative AI case study
	- Debunking generative AI and large language models
	- #### What Generative AI & ChatGPT Are
		- - Generative AI tools (like ChatGPT) create text, images, code, etc. based on user prompts.
    
		- They are powered by **Large Language Models (LLMs)**.
		    
		- GPT = **Generative Pre-trained Transformer**.
		    
		- They work by predicting the next word based on patterns learned from massive datasets.
		    
		- They do **not “understand” truth**  they predict statistically likely outputs.
	- #### Generative AI is NOT a search engine
		- - It doesn’t look up facts like Google.
		- It generates responses from patterns in training data.
		- It may not fact-check automatically
	- #### Hallucinations and Accuracy Issues
		- - Models can confidently produce wrong information.
		- Even GPT-4 was shown to be wrong around **20% of the time** in some categories.
		- They may:
		    - Fabricate facts
		    - Make reasoning errors
		    - Be overly confident when incorrect
		- They have a **knowledge cut-off date** (e.g., GPT-3.5 trained on data up to Sept 2021)
	- #### How LLms Work Behind the Scenes
		- - Trained on massive datasets (books, Wikipedia, web content, forums, etc.).
		- Learn statistical patterns between words.
		- Use:
		    - Deep learning
		    - Neural networks
		    - Reinforcement learning
		    - Human feedback (to rank better responses)
		- They improve by fine-tuning and large-scale training
	- #### Training Data Issues
		- Key concerns with datasets like Common Crawl and The Pile:

		- **Trustworthiness**: Data includes unreliable sources (forums, emails, etc.).
		    
		- **Consent**: Data often scraped in “opt-out” systems.
		    
		- **Bias**: Overrepresentation of Western and English-language data.
		    
		- **Ownership questions**: Who owns online content used for training?
	- #### Major Limitations
		- - Inaccurate or unreliable outputs
		- Fabrication of information
		- Knowledge cut-off (no awareness of recent events)
		- Misleading confident tone
		- Output depends heavily on prompt quality
		- Cannot truly reason or understand
		-  Risky if used in decision-making without validation
- #### Face recognition case study
	- **What face recognition is** There are two distinct types: _face verification_ (confirming someone is who they claim to be, e.g. unlocking a phone) and _face recognition_ (identifying an unknown person in an image or crowd)
	- **How it works** The process has three stages: detecting a face in the image, locating key facial features (eyes, nose, mouth) to determine orientation, and then feeding the face into a convolutional neural network that produces a numerical "fingerprint." Similar numbers indicate the same person; different numbers indicate different people. Modern systems are trained on hundreds of millions of images of over a million people
	- **Training data and bias** The training dataset is critical. Early datasets were biased toward young white men (often university students), causing poor performance on women and people of colour. Getting a truly representative dataset remains an active research challenge
	- **Accuracy** In controlled settings (e.g. phone unlock), systems perform well but still have a ~10% false rejection rate at secure thresholds. In uncontrolled environments like crowded public spaces, accuracy drops significantly and false positives become common — meaning most "matches" to a known person will actually be wrong
	- **Avoiding or fooling the systems** People can evade recognition through makeup, sunglasses, hoodies, or exaggerated expressions. Spoofing attempts (e.g. using a photo) are countered by "liveness detection," though sophisticated attacks like 3D-printed masks can still defeat many systems
	- Key concerns include privacy and surveillance in public spaces, and the risk of falsely accusing innocent people. Accuracy has improved significantly with deep learning, but human experts still outperform the best systems. Combining humans and AI gives the best results. Other biometrics (gait, fingerprints) may complement face recognition. The professor's view is that this technology will be a _tool_ for humans, not a replacement.
- #### Amazon: Facial recognition bias claims are misleading
	- **The Study** MIT researchers tested facial recognition tools from five companies including Amazon, Microsoft, and IBM. Amazon's "Rekognition" tool performed the worst overall, with a 31% error rate when identifying the gender of dark-skinned women, compared to 22.5% for Kairos and 17% for IBM. Notably, all three companies achieved 100% accuracy on light-skinned men, highlighting a clear disparity.

		**Why the Bias Exists** The core problem is that training datasets are not sufficiently diverse. When algorithms are predominantly trained on certain types of faces, they struggle to accurately identify others particularly women and people of colour.

		**Amazon's Response** Amazon called the study "misleading," arguing it used an outdated version of Rekognition and didn't reflect their own internal research across 12,000 images of six ethnicities. They also stated that they advise law enforcement to only act on results with 99% or higher certainty and never as a sole source of identification.

		**The Researchers' Pushback** MIT researcher Joy Buolamwini countered that their test conditions were actually quite straightforward — straight-on profile images — meaning real-world performance would likely be even worse. She argued that any company selling a biased system should be questioned about the reliability of all their face-based products.

		**The Bigger Picture** The article raises serious concerns about the use of biased facial recognition tools by law enforcement, where wrongful identification could have very serious consequences for individuals.
- #### Adversarial Patch
	- An adversarial patch is a method used to trick machine learning models into making incorrect predictions
		- - A **physical object or pattern** placed in real-world images or videos, or
    
		- A **digitally altered section** added using algorithms.
		- These patches are designed to confuse AI systems (e.g., causing an object detection model like YOLOv2 to fail to recognise a person).
	- ![](<../Photos/Pasted image 20260219143650.png>)
	- Because the person on the right has that object the facial recognition detector cannot detect it

- #### 2.5 Discussing dilemmas of AI
	- #### Are we approaching a future with robot overlord?
		- **Robots as Tools, Not Overlords** The panel largely agreed that robots are tools, much like electricity or a knife  useful and transformative, but not inherently dominant or evil. However, one panellist cautioned against seeing technology as entirely neutral, referencing philosophers like Heidegger who argued that technology fundamentally shapes and changes human life and values
		- The group discussed how sci-fi narratives feed public fear of AI, but noted these stories reflect deeper human anxieties about losing our place as the dominant species rather than the actual reality of current AI capabilities. They also noted that Western culture tends toward dystopian AI narratives, whereas in Japan for example, robots are more culturally embraced as helpers and saviours.
		- While super intelligent AI is considered very far off, the panel acknowledged real current concerns particularly around military use of AI such as drones. They referenced a 2015 open letter signed by Stephen Hawking, Elon Musk and others urging caution around uncontrollable AI systems.
		- The panel agreed that keeping "humans in the loop"  ensuring machines are never fully autonomous in decision-making  is essential for now. They stressed the importance of developing AI ethics frameworks today, so that society is prepared if AI capabilities advance significantly in the future.
	- #### Will robot replace us?
		- The panel agreed that job displacement by AI is inevitable, but not catastrophic. They noted this has happened throughout history with every major technological shift  the difference this time is the speed of change, which can be disorienting for people. The concept of "future shock" was raised to describe this sense of overwhelm.
		- Unlike previous industrial revolutions that mainly automated repetitive manual work, AI now has the potential to affect white-collar and creative jobs too. However, the panel felt these jobs won't disappear entirely they'll be transformed, requiring more creativity, talent, and decision-making skills that machines can't replicate.
		- A key theme was that robots and AI never truly operate alone  there is always a human in the loop supervising, checking, and guiding. The example of AI diagnostic systems in hospitals was given, where doctors still review and validate machine decisions rather than blindly accepting them.
		- **Care Roles A Special Case** The panel raised an interesting tension around robots in care settings. While some worried this could dehumanise caring relationships, others argued that given existing shortages of human carers, technology could actually fill a critical gap and support the care system rather than undermine it.
		- **The Need for Education and Adaptability** The panel strongly emphasised that society as a whole needs to reshape education systems to prepare people for a world with AI. This isn't just a job for engineers  it's an interdisciplinary challenge requiring ethicists, social scientists, and people from all backgrounds. Key skills for the future include creativity, flexibility, resilience, and the ability to collaborate with machines.
		- **An Optimistic Outlook** Rather than seeing AI as a threat, the panel reframed it as an opportunity  a chance for humans to discover and enhance what makes us uniquely human, pushing us toward more creative, meaningful work that machines cannot do.
- ### Will robots be our colleagues
	- **Robots in Daily Life** The panel predicted robots will become as commonplace in our homes and workplaces as computers have, making it essential that robots can communicate naturally with humans  not the other way around. Human acceptance of robots is considered just as important as the technology itself.
	- **Colleagues or Servants?** An interesting distinction was drawn between robots as _colleagues_ (implying equality) versus _servers_ (implying human control). Current home assistants like Alexa and Siri sit firmly in the servant category, and the panel noted that many are problematically gendered as female.
	- **The "Robotizing Humans" Concern** Anthropologist Sherry Turkle's work was referenced repeatedly, raising the concern that rather than humanising robots, we risk robotising ourselves for example, children losing basic social courtesies when interacting with voice assistants.
	- **The Uncanny Valley** The panel discussed how robots need to be human-like enough to be accepted, but not so human-like that they become unsettling  a phenomenon known as the "uncanny valley." A balance must be struck.
	- The panel highlighted many positive uses  surgical robots, rescue robots in hazardous environments, automated drug research labs, and therapy robots like the PARO seal used with dementia patients in care homes, which has proven effective for wellbeing.
	- **Robot Pets and Emotional Attachment** A fascinating example was given of Japanese people holding Buddhist funeral services for Sony's AIBO robot dog when production stopped  showing genuine emotional bonds forming with machines. The panel debated whether this is harmful deception or simply a natural human tendency to form attachments, concluding it can actually be beneficial in therapeutic contexts.
	- 