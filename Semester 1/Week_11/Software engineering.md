#### Lecture 1 -> Packaging
- Understand why code is packaged
- Understand the function of the TOML file, the frontend and the backend
- Understand one way to package python code

- #### What is a package?
	- A package is a way to organise your python code
	- In a package, you would (normally) group modules together
	- Packages are installable by you (and by others, if you want) upload it to repositories if you want
	- ![](<../Photos/Pasted image 20251212203516.png>)
	- Module -> collection of functions
	- Packages -> collection of modules
- #### Distributing packages
	- ![](<../Photos/Pasted image 20251212203655.png>)
	- pip is a great package manager 
	- No further notes needed
- #### Package Structure
	- Packages group several modules together (normally..)
	- README.md: Human readable info
	- src/: The source code
	- tests/: Tests
	- dist/: the distribution archives consists of two things
		- The source package which is a recipe for building a package from source
		- More commonly there is a prebuilt version copying around compiled code
	- LICENCSE: The license text
	- pyproject.toml: information for the build backend to build the package

- #### Building packages
	- Two sorts of packages:
		- Source distribution -> contains only the source code, user builds locally (tar.gz)
			- Built customised to your system however sometimes they can fail ad you need to install more stuff
		- Binary distribution -> source code and pre compiled extension, developer builds a wheel file
			- Dont need to compile anything and is usually smoother
	- TOML file gives information for your project to be built (PEP621)
	- Back end (many available) actually does the heavy lifting (PEP517)
	- ![](<../Photos/Pasted image 20251212205430.png>)
- #### Practical section
	- ![](<../Photos/Pasted image 20251212205612.png>)
	- He then follows the tutorial
- ![](<../Photos/Pasted image 20251212210003.png>)
	- PYPI is the main repository where python packages are published
	- TOML file for metadata. Modern python projects use a pyproject.tomo file to specify things like the project name, version, dependencies and which build to use
	- Build front end -> This is the tool that reads your TOML configuration and orchestrates the building process
	- **Don't forget other essentials** - Beyond just code and configuration:
		- **License** - Specifies how others can legally use your code
		- **README** - Provides documentation explaining what your package does and how to use it


- ### Lecture 2 Quality Management
	- ![](<../Photos/Pasted image 20251212212029.png>)
- #### Quality management
	- Origins in manufacturing industry:
		- Quality assurance: define processes that will get quality product
		- Quality control: Apply the processes to remove bad quality products
	- ![](<../Photos/Pasted image 20251214133144.png>)
	- Applying quality management from manufacturing to software is harder 
	- Fit for purpose means it meets the user needs its efficient and reliable
		- Done in time
		- Within budget
	- Some quality metrics may conflict like you may want maximum performance but many want to minimise the cost of producing
	- Formal QM is vital for long-lifetime products
- #### QM in software industry
	- ![](<../Photos/Pasted image 20251214133720.png>)
	- What the first bullet means?
		- It means QAs role is limited to creating documentation writing down procedures, standards checklists and guide lines
		- Saying how things should be done rather than actually ensuring quality
		- This is passive QA writes rules but does not actively participate in quality verification
	- Second bullet
		- This is more broader and more active view of QA where it gets involved after developers complete their worn

- #### An independent QM team - why have one
	- The product manager has constraints given by the company may have an incentive to sacrifice quality and if they are involved in the quality management process there is a conflict of interest

- #### Software quality
	- ![](<../Photos/Pasted image 20251214134508.png>)
	- Software quality is hard to measure because unlike manufactured goods software quality is hard to assess
	- Quality often only emerges after long term use 
		- example: Windows ME looked fine initially but crashed frequently over time
	- Specifications are hard to provide -> cannot easily define what software should do as compared with what a car is supposed to do
		- So natural language descriptions are not that accurate
	- Quality assessment is largely subjective and manual

- #### Determining Software Quality
	- ![](<../Photos/Pasted image 20251214135148.png>)
	- Highlights that its a manual and subjective process again
- #### Is functionality king?
	- ![](<../Photos/Pasted image 20251214135428.png>)
	- Quality considers both functional and non functional characteristics -> so what it does and how well it does it
	- Companies tend to prioritize functional until non-functional breaks
- #### Being Process driven
	- ![](<../Photos/Pasted image 20251214135647.png>)
	- Key assumption: If the development process is good , the product will be good -> this is not always true
	- External factors like commercial pressure novelty can influent this
	- We should create a quality culture: unit tests, test driven development
	- Use standards based on past successful practices
	- Involve software engineers when creating standards (not just management imposed)
- #### Quality Plans
	- ![](<../Photos/Pasted image 20251214140118.png>)
	- Not relevant in todays development
- #### Setting Standards
	- ![](<../Photos/Pasted image 20251214140240.png>)

- #### Selecting Standards
	- ![](<../Photos/Pasted image 20251214140343.png>)
	- 	- Involve software engineers when creating standards (not just management imposed)
	- But also dont let developers decide their own standards because they will end up abandoning them
- #### Quality Reviews
	- ![](<../Photos/Pasted image 20251214140522.png>)
	- - **Pair reviews** (2 people) are super effective at preventing bugs
	- Proven in software engineering literature
	- Can do line-by-line code inspections
	- Easier to review testing code than implementation code
	- ![](<../Photos/Pasted image 20251214140809.png>)
- #### Program Inspections
	- ![](<../Photos/Pasted image 20251214140840.png>)

- ![](<../Photos/Pasted image 20251214140945.png>)

- #### Can we really measure external qualities
	- ![](<../Photos/Pasted image 20251214141213.png>)
	- External qualities (maintainability, reliability, usability) are hard to measure, so we use **internal attributes**:

		- Depth of inheritance trees (in OOP)
		- **Cyclomatic complexity** (measures code complexity)
		- Lines of code (longer programs = more bugs typically)
		- **Code coverage** (shown to help find more bugs)
		- ![](<../Photos/Pasted image 20251214141304.png>)
- ![](<../Photos/Pasted image 20251214141452.png>)
- ### 1. **"Difficult to quantify ROI on metrics"**

- **Sub-point**: "Software has improved without metrics!"
- **Meaning**: Hard to prove that metrics actually provide return on investment. Historically, good software was built before we had all these metrics, so maybe they're not necessary?

### 2. **"No set and accepted standards for metrics, measurement or analysis"**

- **Meaning**: There's no universal agreement on which metrics to use or how to measure them. Different companies/teams use different metrics, so it's inconsistent and hard to compare.

### 3. **"Measurement may require development and maintenance of specialized tools – costly!"**

- **Meaning**: To collect metrics (like code coverage, cyclomatic complexity), you often need special tools and infrastructure. This costs money and time to set up and maintain.

### 4. **"Software processes may not be standardised, or poorly followed, so too much process variability"**

- **Meaning**: If different teams work differently, the metrics won't be comparable or meaningful. The data becomes unreliable because processes aren't consistent.

### 5. **"Measurement will add more process and more overheads"**

- **Meaning**: Collecting and analysing metrics takes time away from actual development work. It adds bureaucracy and slows things down.

## Overall Message:

This slide is presenting the **counter-argument** to using metrics. It's saying: "Yes, metrics sound good in theory, but in practice they have these problems that might make them not worth the effort


![](<../Photos/Pasted image 20251214141627.png>)

### 1. **Low defects**

- Minimize bugs and errors in the software

### 2. **Required standards of maintainability, reliability, etc.**

- Software should meet non-functional requirements
- Should be easy to maintain and update over time
- Should work reliably without crashing

### 3. **Software standards are important for QA as they identify best practice**

- Standards capture what has worked well in the past
- They provide guidelines for developers to follow
- Help ensure consistency across the team

### 4. **Good Processes and good standards (can) encourage good quality software**

- Note the word "(can)" - not guaranteed, but helps
- This reflects the **process-focused approach**: if the development process is good, the product will likely be good
- Standards + processes together create a quality culture

### 5. **Code reviews systematically check code for errors and standards compliance**

- Code reviews are one of the **most effective** quality assurance techniques
- They check both for bugs AND whether developers are following standards
- Systematic = done regularly and thoroughly

### 6. **Measurement can be used to gather quantitative data about internal attributes to predict external qualities**

- **Internal attributes**: Things we can measure (lines of code, cyclomatic complexity, test coverage, inheritance depth)
- **External qualities**: Things users care about (maintainability, reliability, usability)
- We measure internal attributes as **proxies** for external qualities because external qualities are hard to measure directly
- Example: High test coverage (internal) → likely fewer bugs → higher reliability (external)