- Ai agents are starting to eat Saas reading
	- Evaporating demand (simple tools)
		- - Demand for "simpler" SaaS tools is already starting to vanish.
    
	- Engineers now use agents to solve problems quickly and precisely (e.g., building an internal dashboard or writing a wrapper for $ffmpeg$) rather than finding a separate service.
    
	- Agents are also replacing less-pure software tools (e.g., generating high-quality UI/UX mockups or converting Markdown to a designed PDF presentation).
- Enterprise Saas under Scrutiny
	- - A significant, emerging trend is teams **questioning expensive renewal quotes** from large enterprise SaaS vendors (especially annual double-digit % increases).
    
	- "Could we just build what we need ourselves?" is now a real, viable option being actively considered, whereas it was quickly dismissed a year ago
- Complexity Reduction
	- - Most SaaS products have unused features/complexity to manage many customers.
    
	- Building in-house with agents means **only one customer (your organization)**, eliminating complexity and giving that customer (the engineer/organization) **complete control of the roadmap**
- The economics problem for Saas and Agent
	- - **Valuation Assumptions:** SaaS valuations rely on two factors:
	    1. **Fast Customer Growth.**
	        
	    2. **High Net Revenue Retention (NRR)** (often $>100\%$).
	- **The Growth Problem:** Demand for specific tooling/apps may decline, forcing companies to increase costly Sales & Marketing expenditure
	- **The Insidious NRR Problem:**

		- NRR measures existing customer spending (adjusted for churn). $>100\%$ means customers are spending more (upgrading, adding seats).
    
	- **The Hit:** Customers will start migrating parts of the solution to cheaper **self-built/internal platforms** to:

	    - Avoid paying for the next high-priced tier.
	        
	    - Remove 80% of user licenses by building internal dashboards/reporting via APIs
- Who is at risk?
	- Back office tools: especially those that are simple CRUD logic or simple dashboards/analytics on top of the customers own data
- If a product is "just a SQL wrapper on a billing system," it now has thousands of competitors (any customer engineer with an agent and a "spare Friday afternoon").


#### The 70% problem
- Engineers are dramatically more productive with AI, but the quality of everyday software is not noticeably improving
- Software quality is limited by human judgement and discipline not coding speed
	- The hard parts like requirements design edge cases and security still require human expertise
- Bootstrappers
	- Use AI to generate a complete initial codebase from a design/concept in hours, focusing on **rapid validation**.
- Iterators
	- Use AI for continuous tasks like code completion, refactoring, generating tests, and documentation.
- Knowledge paradox
	- Hidden cost -> experienced engineers are constatly shaping an constraining the AI output applying their expertise like refactoring adding edge cases
	- Junior engineers accept the output readily
	- Ai helps experienced developers more than begineers because seniors know how to guide and correct the eager developer
- The 70 percent problem
	- **The Wall:** Non-engineers (and even some juniors) can get **70% of the way** to a working prototype quickly, but the final 30% becomes an exercise in diminishing returns.
	- **Two Steps Back" Pattern:** Fixing an AI-suggested bug often breaks something else, leading to a painful **whack-a-mole cycle** because the user lacks the mental models to understand the root cause
- What actually works
	- - **AI First Draft":** AI generates the basic code 4$\rightarrow$ Manually **review, refactor, add error handling, and write thorough tests/docs**.5
    
	- **"Constant Conversation":** Start **new chats for distinct tasks** to keep context focused and minimal.
    
	- **"Trust but Verify":** Use AI for generation $\rightarrow$ **Manual review of critical paths** $\rightarrow$ Automated testing of edge cases $\rightarrow$ Security audits
- ### Implications for the Future: Agentic Engineering

	- **Shift to "Agentic":** Systems will transition from just responding to prompts (responders) to being able to **plan, execute, and iterate autonomously** (collaborators).
    
	- **Agent Capabilities:** Proactively identifying issues, launching/running tests, inspecting UI, and **validating solutions**.
    
	- **The New Skill Set:** **Strong system design, better requirement specification, and precise natural language communication** (English as the "hottest new programming language")
- ### The "Demo-Quality Trap" & Software as Craft

- **The Trap:** Teams rapidly build impressive demos that work beautifully on the "happy path," but fall apart under real-world use (edge cases, confusing UI, poor accessibility, non-sensical errors).
    
- **The Lost Art of Polish:** **True software quality** requires obsession over detail (error messages, slow connections, full user experience), which may not be AI-generatable.
    
- **The Renaissance:** AI will free developers from routine tasks, allowing them to focus on **craft, empathy, and building truly polished, self-serve experiences**