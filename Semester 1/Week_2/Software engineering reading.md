- ### Dan Luu - "Why is it so hard to buy things that work well"
	- This reading in the context of Brooks Buy versus Build possible silver
- #### Core insight at the start
	- The authors core insight is that there is a massive gap between theoretical story we tell ourselves (efficient markets mean the best products/services, inefficiencies cant persist) and a lived reality which is its incredibly hard to find competent people even when your willing to pay for quality
	- He points out how this cocktail party efficiency has become a thought terminating cliche and people use it to shut down observations about obvious problems
	- if It were really a problem the market would have fixed it
	- In reality this logic falls apart when you look at
		- Tech companies desperate for talent yet have discriminatory hiring
		- Expensive does not mean good fancy accouting firms make errors
	- Another key point
		- Markets cannot efficiently allocate what buyers cant accurately evaluate so there is a persistent mess where mediocrity thrives

- #### Key insight
	- Markets for products or services stay inefficent because there is no mechanism to profit from correcting consumer misperceptions
	- Take financial markets if something is mispriced informed people can arbitrage it and make money which fixes the mispricing hence these inefficiencies disappear it
	- But with consumer products even if you know people are making the wrong choices like switching from Iphone to android for backwards reasoning you cant really monetize that knowledge. You cant short bad consumer decisions
		- Hence misconceptions persist indefinitely
			- There is a good example that even when some actors exploit an inefficiency like Greenspan they have limited capacity one firm cant hire enough to correct the market
- #### Core point
	- Even when you try to get expert help or buy best in class solutions it often does not work because the experts/products are fundamentally broken
	- #### The insight
		- The problem isnt just consumer ignorance its that the entire information infrastructure is unreliable
			- Experts dont know their own field - AC guy example
			- Industry leading products are fundamentally broken by design
				- the data sync product _cannot physically work_ with Postgres due to architectural flaws
			- Even outsourcing "solved problems" fails he gives examples with shipping services just dont deliver packages, mark them delivered anyway
		- #### The broader message
			- The conventional wisdom of "focus on core competencies, buy everything else" breaks down because the things you're supposed to buy don't actually work.
			- Companies end up needing to build in-house (even CPUs!) not because they're control freaks, but because the market alternative is non-functional garbage that nobody's incentivized to fix.
- #### Core point
	- he focus on core competencies and outsource everything else idea becomes a zombie idea that people follow religiously even when it makes no economic or practical sense
		- #### The insight
			- Its often cheaper and faster to build in house even for things that seem obviously outside your wheelhouse and sit idle 99% of the time
				- The chip startup example 
					- Maintaining a wafer saw thats used <1% of the time is still cheaper faster and more reliable than outsourcing
			- #### The trap
				- The cultural trap is that once "focus on core competencies" becomes gospel people stop thinking. They migrate to Saas outsourced solutions for fake reasons like saving money when the migration actually costs more and works worse
				- The unusually unreasonable people are the people who refuse to outsource their thinking to to business mantras and actually evaluate each cease on its merits
			- #### The broader point 
				-  American business culture has absorbed this outsourcing logic as unquestionable wisdom. Companies waste enormous resources migrating to worse, more expensive solutions because _that's what you're supposed to do_. The ideology overrides reality. Meanwhile, the few companies that actually think through each decision independently (like his chip startup) get massive competitive advantages that should be arbitraged away but aren't, because most companies are following the script instead of reasoning.
- #### Core point
	- Markets reward marketing over actual quality so we live in a world of lemons where genuinely good products cant survive
	- #### The insight
		- Companies succeed by lying, not building good products
			- (MongoDB won by making false claims about correctness/performance, not by actually being correct/fast
		- It requires heroic, career-risking individuals to expose the truth (Kyle Kingsbury spending years getting trashed and underpaid to test databases), and almost nobody will do that - an unusually unreasonable person
		- Even when someone builds genuinely superior products, they fail as businesses (Volvo made actually safer cars, went broke, had to become a luxury niche brand because _consumers don't value real safety_)
	- #### The brutal conclusion
		- **The brutal conclusion**: The "unusually unreasonable" people whether individuals or firms who insist on actual quality rather than marketed quality are punished by the market. They burn personal/company capital fighting a system that doesn't reward them. Most give up or get acquired and neutered
- #### Core point
	- American culture's assumption that "everyone will screw you over" becomes a self-fulfilling prophecy that makes functional markets impossible.
	- #### Culture loops
		- **The "you deserve it" mentality**: Americans blame victims for not protecting themselves against every possible contingency (laptop stolen? Should've watched it every second. This normalizes a low-trust society where theft/exploitation is treated as an immutable law of nature rather than a cultural choice. But visit Korea/Japan and you can leave your laptop for hours it'll be there. It's not "how the world is, it's how American culture is
		- #### Contracts/ trust breakdowns
			- - Contracts so complex they're meaningless
			- Vendors that deliberately break promises (because everyone expects it)
			- Legal enforcement too expensive to pursue
			- No choice but to build in-house because outsourcing = getting screwed
	- #### Amazon vs Korean delivery example
		- Amazon needs multiple barcodes and complex tracking because they assume everything will get stolen/lost. Korea just drops unlabeled boxes at your door because _why would they lose track?_ Different baseline assumptions about trust create completely different operational realities
	- #### Conclusion
		- The same "everyone is adversarial" mindset exists _inside_ companies (director: "unless it's legally binding, a VP's promise means nothing"). When trust is impossible both between and within organizations, functional cooperation becomes impossible. You end up in a world where you have to do everything yourself because delegation/outsourcing means getting exploited
- #### Core point
	- The low trust dysfunction isnt inevitable at scale its a cultutral choice that becomes invisible to people inside it
		- #### Cultural norms are seen as laws of nature
			- Americans look at Korean chaebols (nepotistic family succession) or Japanese university practices and think "that's absurdly inefficient." Meanwhile, American companies operate with:
				- VPs whose promises are worthless unless legally binding
				- Empire-building because you can't trust other departments
				- Leadership cultures so dishonest that high-performing people leave
		- #### Counterexamples which prove this
			- - Intel under Andy Grove and Google under Eric Schmidt actively _enforced trustworthiness_ and stamped out bad politics—that's why they dominated
			- When leadership changed and stopped enforcing honesty, "normal" BigCo dysfunction seeped back in
			- Wave (his current company) operates with actual trust and it works fine
		- #### The message
			- Every culture thinks its dysfunctions are univeral law
			- Americans think trustless adversarial relationships are reality
			- Theyre not theyre expensive cultural choices that cripple organisations


#### Core point
- Build is not magic - dysfunctional organizations will build broken products just as easily as they buy broken ones
	- #### The insight
		- The problem is not really build versus buy its whether your org can actually execute
	
	- #### When does build fail?
		- - Dysfunctional teams ignore people explaining why designs are fundamentally broken (same as the bought products)
		- When companies create internal monopolies "efficiency" through eliminating duplication), the team owning the canonical product has no competitive pressure and rots just like a monopolistic company
		- Sales/marketing people drive out product people, and the internal tools become as bad as external products
- ### The final takeaway message
	- The reason buy fails isn't because external markets are inherently broken it's because **organizations are bad at making good products**, period. Building in-house only works if you have:
		1. People who actually understand quality (the "unusually unreasonable" ones)
		2. A culture that empowers them rather than crushing them
		3. Leadership that enforces craftsmanship, not monopolistic internal empires
	1. **The root issue is cultural/organisational dysfunction not the tactical choice of build vs buy**

# Development speed is not bottleneck
- This is a big part of discussion around vibe coding revolves around a pace of development while it was a never a key in constraint in succeeding with a product
- #### Core point
	- Speed of building features is not the bottleneck figuring out what ti build is
	- Vibe coding sells itself on speed so build without engineers but this misunderstands how sucessful products actually emerge
	- #### The prototyping vs product type
		-  Prototypes can be fast and disposable (vibe coding works great here)
		- Products need sustained quality or customers leave
		- Speed doesn't matter if you're building the wrong thing quickly
	- #### The real product development process is chaos
		- - Amazon didn't have a master plan leading to AWS and Kindle—they tried tons of stuff
		- Gmail rewrote the frontend _six times_ and backend _three times_ before launch
		- Paul Buchheit (Gmail creator) would ship features, watch everyone hate them (including himself), learn, and move on
	- #### Key quote
		- We never know upfront what will work in a product we try stuff see what works stick with what does drop what does not
	- #### Key message
		- Building faster doesn't help if you don't know what you're building. The constraint isn't "can we code this quickly" it's "do we understand what people actually need and can we recognize signal from noise
### Core point
	
**Core point**: Even when you can build fast, you're still bottlenecked by validation time and communication quality—not coding speed.

**The insight**:

**Google is the perfect counterexample to "speed = success":**

- Nearly 300 retired products (Google+, Wave, Buzz, Reader, etc.)
- Unlimited engineering resources, could build as fast as they wanted
- If speed mattered, incumbents with massive teams would always win—but they don't

**The real bottlenecks:**

**1. Validation takes forever** Even with tens of millions of users, experiments need _weeks or months_ for statistical significance. Building 10x faster doesn't help when you're waiting months to learn if the change worked. And you can't just run 10x more experiments simultaneously—it creates metric chaos where you can't tell what's causing what.

**2. Communication destroys everything** Poor communication causes rework that can _double_ the total effort. When you rework the rework, it compounds exponentially (reverse compound interest). The author's consulting company gives huge time estimates not because of technical uncertainty, but because **communication quality varies wildly** and determines costs more than anything about the actual scope.

Value-adding work often ends up being "just several percent of the whole effort" because most time is wasted on:

- Building the wrong thing
- Rebuilding it when communication fails
- Building unnecessary features

**The devastating conclusion**:

Making development faster would actually make things _worse_—you'd just build the wrong things faster and create more expensive rework faster. Speed amplifies dysfunction; it doesn't solve the fundamental problems of knowing what to build and coordinating humans.

**The meta-point**: "Move fast and break things" misses that breaking things is expensive, and the bottleneck isn't your ability to move—it's your ability to know where you're going

#### Core point
- **Coding speed was never the bottleneck in product development understanding what to build was.**

AI tools let us generate code faster, but this solves the wrong problem. We're substituting an easy question ("How do we code faster?") for the hard one ("How do we build successful products?").

More code ≠ better product. Without understanding the code or the problem, we just accumulate technical debt and rework faster. The real challenge has always been knowing _what_ to build, not _how quickly_ we can build it



## Validation and Verification in Software Testing
- Validation?
	- Are we building the right product so dies it meet the users needs
- Verification
	- Are we building the product right

- ![](<../Photos/Pasted image 20251010132438.png>)


#### Video on Wat
- I think the point with this video is that there are many illogical results in languages that do not make sense in the video we call these wats

#### Python wats
- Python does not follow the rule there should be one and preferably only one obvious way to do it
- #### String interpolation
	- The better string concatenation it means inserting variable values directly into a string usually by placeholders instead of joining manually
	- Most common and modern way is with f strings
- #### Task 1
	- Python currently has **four** ways to do string interpolation:

	1. Old-style `%` formatting
	2. `str.format()`
	3. `string.Template`
	4. **f-strings** (introduced in Python 3.6 via PEP 498)
	
	That clearly looks like a _violation_ — there’s more than one way!
	However, it can also be _partially justified_:
	- Older methods exist for **backward compatibility** (so old code doesn’t break).
	- The **new, preferred, and “obvious”** way is f-strings.
	- Over time, community conventions have made f-strings the _standard_, so in _modern_ Python, there really **is** one obvious way
- #### Task 2
	- The obvious was is using F strings
- #### Task 3
	- You can just use print and insert the variables
- #### Task 4
	- Essential complexity is you need a way to mix variables thats the nature of programming
	- Accidental
		- Having four systems for interpolation adds extra learning and decision making that is not needed
	- Arbitrary
		- Keeping older styles around purely for historical reasons adds inconsistency and confusion
- #### Task 5
	- Does it affect you even if you only use one?
		- Yes even if I use one to understand older systax you need to know the others or read other documentation
- #### Task 6
	- Copying a list - theres 5 ways
	- Checking if a file exists

## Coursework 2
- Testing Fizzbuzz
- ## Concise Notes
- DRY - do not repeat yourself

**Key Points from Tom Dalling's FizzBuzz Journey:**

1. **More complex ≠ better**: Each iteration added complexity and cost time. The goal is functionality without bugs, as cheaply as possible.
2. **YAGNI Principle** (You Ain't Gonna Need It):
    - Don't add flexibility "just in case"
    - Complexity = technical debt (you pay interest on it)
    - If changes never come, simple code wins
    - If changes do come, use the time you saved to implement them then
3. **Context matters**: Complex solutions aren't _always_ wrong—sometimes you genuinely need them (terabytes of output, many users, strange requirements)

**The Real Lesson:**

- Principles like DRY and YAGNI are **guidelines, not rules**
- Good software engineering requires **situational judgment**
- Balance multiple factors specific to your context
- Don't mechanically apply principles

**On FizzBuzz as Interview Question:**

- **Screening**: Poor choice (biased, people train for it, unclear what simple vs. complex answers reveal)
- **Learning tool**: Excellent for exploring software engineering concepts

**Bottom line**: Keep it simple unless you have a specific reason not to. Premature optimization and over-engineering waste time