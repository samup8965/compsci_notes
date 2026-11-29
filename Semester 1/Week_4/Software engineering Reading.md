- #### Abstract
	- **Main Argument:** Research has focused on novice students, but we studied new professional developers at Microsoft and found that understanding their struggles through an **organizational socialization lens** (not just technical skill development) reveals gaps in how CS education prepares people for industry work. This perspective can improve both university teaching and industry onboarding
	- The transition from student to professional developer isn't just about coding skills it's about learning to navigate an organization and professional culture.
- #### Introduction
	- Developers transition from novice to expert twice once in university (learning to program) and again in industry (learning to work within organizational constraints). These are fundamentally different experiences.
	- Universities focus heavily on "hard" technical skills that evolve with industry, but poorly support "soft" skills like documentation, communication, and teamwork yet these soft skills are major components of actual jobs.
	- Schein's framework identifies three components newcomers must master: **function** (technical tasks), **hierarchy** (power structures), and **social networking** (building connections). Universities teach function well but largely ignore hierarchy and networking.
	- University teamwork is egalitarian (everyone equal), but industry is hierarchical (unequal knowledge/power). Academic culture actively discourages the kind of cross-team networking that's essential in industry through anti-cheating policies, leaving students unprepared for two of the three critical newcomer challenges.
	- New developers are technically competent but unprepared for social/communication demands, causing unnecessary stress and poor early performance.
	- We'll show what tasks novices actually do, compare that to CS curricula, examine graduates' own reflections, then use socialization theory to suggest how education could better prepare students.
- ### Task Analysis on developers
	- The researchers adapted an existing task taxonomy for software developers but had to significantly expand it because novices spend much more time on non-coding activities than expected. The resulting taxonomy reveals that novice work includes substantial **communication, project management, tool learning, and social coordination** tasks largely absent from the original programming-focused taxonomy, reflecting the gap between what we think developers do (code) and what novices actually do (navigate an organization while coding).
	- **Core insight:** Novice developer work is far more socially and organizationally complex than pure programming tasks suggest.
- #### Task Example
	- **Section 3.3 (Task Example - Bug fixing and feature writing scenarios):** Even "simple" tasks like fixing a bug or writing a feature involve **far more social/organizational work than technical work**. The majority of steps involve communication, persuasion, coordination, meetings, getting approvals, and navigating organizational processes not coding. **The technical work is embedded within layers of social navigation.**
	- **Section 3.4 (Task Sample - Subject T's bug reproduction):** Real example shows the messy reality: A novice spent hours stuck on step 1 of a bug reproduction, requiring multiple interactions with a colleague who initially misunderstood the problem, then gave unhelpful generic advice. The novice had to **navigate social protocols** (not pressing for help until proving he tried the suggestions, even knowing they wouldn't work) while making no technical progress. **Social navigation skills are as critical as technical skills, but far more ambiguous and stressful for novices.**
	- Insight
		- The work is overwhelmingly social and organizational, not just technical problem-solving.
- #### Key takeaways from looking at the work in the novices
	- **Communication dominates novice work** (often the single largest time consumer), yet novices may actually need to communicate **even more** than they do. When novices struggle alone whether flailing in documentation, debugging in isolation, or trying to learn new APIs independently they are **less productive and more stressed** than if they had sought help earlier and more frequently
	- **The paradox:** Novices spend most of their time on non-coding tasks (communication, documentation, project management), yet they're still not communicating _enough_. The bottleneck isn't technical skill it's knowing when and how to navigate the social system to get unstuck
	- Project management and tooling overhead constantly interrupts technical progress, sometimes completely blocking new hires. The organizational friction of version control, environment setup, and coordination consumes disproportionate time and mental energy
	- #### Bottom line
		- The job is overwhelmingly about social navigation and organizational coordination, not solitary coding. Success depends on recognizing when you're stuck and actively seeking help, not on being able to figure everything out alone
- #### Some advice from the developers
	- **The trap:** The behavior that feels safe (appearing self-sufficient) actually undermines performance, while the behavior that feels risky (revealing ignorance by asking questions) is what leads to success. Novices don't realize this until after they've wasted significant time and stress trying to ramp up alone
- #### Persistence, Uncertainty and Noviceness
	- The critical insight: **Being a "mover" in industry can actually be counterproductive** when it means spending hours flailing alone instead of asking for help. The real skill isn't persistence it's **knowing when to stop persisting alone and seek help**, which is hindered by power inequality and social anxiety in organizational contexts
	- Industry novices fail not because they give up, but because they persist too long in the wrong direction due to social fears about revealing ignorance to more powerful colleagues.
- #### Large-Scale Software Team Setting
	- **The stakes are different:** In university, mistakes affect only your grade. In industry, seemingly "simple" changes have unforeseen consequences that can break other people's work, requiring constant coordination and awareness of the broader system.
	- **The surprise:** They didn't expect people to be so helpful or the company to be so invested in their development suggesting university culture (with its anti-collaboration/cheating policies) set wrong expectations about professional norms.

#### The reflection and some of the changes needed
- They're about to analyse three specific teaching methods (pair programming, legitimate peripheral participation, mentoring) that are currently **rare/uncommon** in CS education but which their data suggests address the social/hierarchical gaps that leave novices unprepared.
- **The argument:** These aren't just "nice alternative teaching methods" they should be **universally adopted** because they're the only approaches that actually prepare students for the organizational realities of professional software work, not just the technical aspects

#### Pair Programming
- Pair programming teaches the **social/communication aspects** of code (explaining rationale, persuading others your code is correct) and builds comfort with asking questions addressing some of function and social networking. **But it fails to address hierarchy** because both students have equal power, knowledge, and stakes (grades)
- In industry, novices face **asymmetric relationships** they're the least knowledgeable person working with experts who think at different levels (semantics vs. syntax), creating anxiety that pair programming doesn't prepare them for. The anxiety comes from not knowing who knows what, feeling incompetent relative to experts, and needing to navigate unequal power dynamics
- #### TLDR
	- Pair programming is better than nothing for teaching collaboration, but it's **egalitarian collaboration in a hierarchical-free zone**, which doesn't prepare students for the anxiety of being the least knowledgeable person seeking help from busy experts who have power over their career.

- #### Legitimate Peripheral Participation
	- **Legitimate Peripheral Participation (LPP)** means learning by joining a real community of practice as an apprentice observing experts, being mentored, and gradually moving from the periphery to the centre. This addresses **authenticity**: university projects are fake, but LPP-based courses create real or realistic community engagement
	- LPP-based approaches teach students to be legitimate newcomers in real communities, not just complete assignments in isolation. The most effective versions force interaction with actual hierarchies and social networks.
- #### Mentoring
	- **Mentoring is the most effective intervention** for newcomer success because it addresses all three components: function (teaching technical skills), hierarchy (providing organizational context from someone with authority), and social networking (introducing novices to their network and building relationships).

	**Why mentoring works better than self-directed learning:**
	
	- Mentors **proactively provide context** that helps newcomers align expectations with reality (more effective than novices seeking info alone)
	- They offer **incidental learning** (answering more than what was asked when the novice is ready)
	- They explain **design rationale, procedures, and how to fit in** both technically and socially
	- They reduce stress, anxiety, and unmet expectations while building self-esteem
	
	**Why novices struggle without mentors:**
	
	- They get derailed by minor obstacles (tools, procedures)
	- Cultural pressure to "figure it out alone" prevents them from asking "simple" questions
	- They consider too many solution paths using only surface knowledge from textbooks, which paradoxically **limits** their effectiveness
	- They can't access expert networks quickly for difficult problems

#### Information Foraging Theory
- **The key question:** If novices now turn to LLMs instead of asking colleagues for help, what happens to:

- Their social integration into the team?
- Their anxiety about revealing ignorance?
- Their ability to build the social networks they need?
- Learning organizational norms and context?
- **The tension:** LLMs might reduce the immediate stress of asking "dumb questions," but does relying on them **prevent the social learning** that the first paper identified as critical for success?

- #### The paper
	- **Main Goal of the Paper:** Extend Information Foraging Theory (IFT) beyond individual developers to **collaborative software engineering** where information sources include other people, not just documents/tools.

	**What is Information Foraging Theory (IFT)?** A cost-benefit model explaining how people search for information:
	What is enrichment?
		Changing environment 

- **Foragers** (developers) navigate an **information environment** (topology of patches connected by links)
- **Patches** = information sources (documents, web pages, **colleagues**)
- **Links** = ways to get between patches (hyperlinks, walking to someone's desk, sending an email)
- **Prey** = the specific information they're seeking
- **Cues** = hints about what information a link leads to
- **Information scent** = forager's assessment of whether following a link will be valuable
- #### What does Information foraging theory predict?
	- **Central principle:** Foragers try to maximize **valuable information gained (V) per cost (C)**, making decisions based on **expected** values since they can't predict perfectly

**Three Choices at Any Moment:**

1. Keep processing information in current patch (keep reading this document)
2. Navigate to adjacent patch (click a link, ask a colleague)
3. **Enrichment** - change the environment (create new documentation, add a Wiki page)

**The Gap This Paper Addresses:** IFT has been applied to solo developers using tools/documents, but not to **collaborative settings where colleagues are information patches** that can be "traversed" by asking questions. How does the theory work when information sources are people who actively help you search, not passive documents?

**Why This Matters:** If we understand the IFT cost-benefit calculations developers make when deciding whether to ask colleagues vs. search documentation, we can design better tools and processes to support collaborative work

- #### Key points of how IFT many influence Tool design
	- - **IFT Core Concept**: Information foraging is a cost-benefit model where developers (foragers) navigate between information sources (patches) trying to maximize valuable information (V) per cost (C). They make decisions based on _expected_ V and C, not perfect knowledge.
	- **Colleagues as "Living Patches"**: Unlike documents, colleagues generate information patches _in real-time_ when asked questions. This is fundamentally different from passive information sources.
	- The fundamental question is how does my tool reduce cost C and increase V
		- Obvious one is reducing cost of contacting others so if you create a tool where you provide easily accessible information you can reduce this this is why distributed software development is so difficult because the cost of reaching someone is increased
		- **Social Cost is Real Cost**: Cost C includes not just time, but **social/psychological costs** fear of looking incompetent, annoying colleagues, damaging relationships. This affects whether developers ask for help.
		- **Informant Burden Matters**: Most research focuses on finding experts, but ignores whether informants are willing, available, or annoyed. People get disgruntled being interrupted.
		- **Context Transfer is Valuable**: Interactions are more valuable when foragers can communicate what they've already tried and their goals, so informants don't waste time on already-visited patches. So if the tool can provide context on the inquiry this would be useful for the informant

#### How have LLMS Change Information Foraging Behaviour
- **LLMs as a new type of patch:**

- **Very low cost C**: No social cost (no fear of judgment), no informant burden, instant access, 24/7 availability
- **Moderate to high value V**: Can provide immediate answers without the cognitive/social overhead of human interaction
- **High information scent**: Developers can quickly assess if the LLM understands their question through iterative refinement

- #### Predicted behavioural changes
	- - **Lower threshold for seeking help**: Developers will forage earlier instead of "flailing alone" because social cost is eliminated
	- **Reduced human information seeking**: LLMs become the first patch to visit, colleagues become fallback when LLM fails
- #### How this interacts with social needs 5.3 Novice Paper
	- **LLMs solve the immediate problem**: They eliminate the anxiety barrier that prevented novices from asking "dumb questions." No fear of looking incompetent, no informant burden, no social cost.

	 **But they create a long-term problem**: Novices need large-scale team collaboration skills, not just answers.
- #### The prediciton
	- Novices will **rationally optimize for immediate task completion** (ask LLM) while **unknowingly sacrificing long-term socialization** (which has delayed, invisible costs). They'll become technically productive faster but remain socially peripheral longer.

#### 3rd Reading
- This goes into detail about Property Based Testing 

#### Formative coursework tasks
- #### Phase 1
	- Flag handling
	- Add basic flag parsing for -l -w -c
	- So parse command line arguments to detect flags
	- Control which counts to display based on flags
	- handle combined flags
- #### 1.2
	- count_longest_line function
	- Integrate into flag handling system
- #### Phase 2: Multiple file support
	- Modify argument parsing to handle multiple file paths
	- Loop through each file and process
	- track totoals across files
- #### 2.2
	- Sum up counts across all files
	- Display total row when multiple files processed
- #### 3.1
	- -m flag (charachter count) so if you have emjois and stuff wont count the bytes 
	- -c on the other hand will count every byte 

#### How to do 1.1
- If we can have say a dictionary of flags where the key is the flag and there value is just false
- Have an array of filepaths so we can collect them
- Then loop through arguments and skip the program name
	- Handle the special case of just - cause that means stdin 
	- For each argument check its not just - and it starts with - and the process each charachter
	- check is this charachter part of the dicitionary if so so set the flag to true
	- otherwise set to invalid
	- if it dosent start with - then its a filepath