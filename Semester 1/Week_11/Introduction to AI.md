- Classical planning tasks are often encoded using a planning domain definition language long for PDDL
- Each PDDL specification consists of
	- Domain file
		- defines predicates used to describe situations and the action schema determining how situations may change (so how actions interact with the predicates)
	- Problem file:
		- defines valid objects, the initial situation S0 and the goal situation ST
	- PDDL has special provisions to support object equality via (UNA)
	- The action schemas that tell us the actions in the EC that define the pre conditions for an action and what are its effects
	- A PDDL situation is just a set of predicates that hold
	- ![](<../Photos/Pasted image 20251211210009.png>)
	- The predicates here are very different from the ones in event calculus
- #### Example domain for house robot
	- ![](<../Photos/Pasted image 20251211210057.png>)
- #### Firstly the rectification with predicates
	- Take a look at the previous lecture to understand rectifcation
	- In PDDL domain you write predicates directly as logic statements like Bob is in the hall is written as in bob hall
	- In event calculus you have fluents like holds(in(bob,hall), t) the predicate is lifted up to become an object that you can reason about
	- This is what rectifcation is turning a statement into an object you can reason about
	- The point is here that in PDDL predicates are just logical statements about the world not objects
- The action schema
	- If you look closely at the logic in the labelling. The logic for these actions to take place are just true or false statements 
- Quick look at effects
	- The effects in event calculus are initiates and terminates which are
	- Remember after the event the fluent becomes true or false depending at time t
	- In this case after the action go we state was bob isnt and what he is so he is not in r and he is in s
		- We have a terminate statement first within the not
		- Then we have an initiate statement
- We have a description of how our actions behave and we also need a description of our situations

- #### Problem file example 
- 
	- ![](<../Photos/Pasted image 20251211212757.png>)
	- This refer to the domain of the problem we define some objects and then define the initial situation and the goal situation 
	- He talks about state constraints in event calculus things that hold permanently like the hall being adjacent to the sitting room
		- The PDDL does not have timepoints its only in event calculus we do this so as far as PPL is concerned its just a time point
	- How do we distinguish which are permanents in a PDDL description
		- If we look at the effects none of them have adjacent so none of the actions cause adjacent to change so to either stop or start holding and thats how we can tell
- #### Summary of some syntax differences
	- ![](<../Photos/Pasted image 20251211213626.png>)
	- Mentions that in the action schema we separate three things -> the pre conditions , the negative effects and then the positive effects and we build a list of this so a conjunction of these things
	- ![](<../Photos/Pasted image 20251211213751.png>)
	- To understand what the action schema is doing we keep in mind these three lists
	- ![](<../Photos/Pasted image 20251211214021.png>)
	- Showing the same idea
- #### Summary of what we have seen so far
	- ![](<../Photos/Pasted image 20251211214319.png>)
	- ![](<../Photos/Pasted image 20251211214354.png>)
	- Example translation
		- ![](<../Photos/Pasted image 20251211214457.png>)


#### PDDL vs EC descriptors
- ![](<../Photos/Pasted image 20251211214834.png>)
- If you look at the translation that claude gave it follows the rule here just swap out holds for holdsAT
- We also mention that the initial situation may have state constraints like the adjacent axioms right

#### He goes through an example of PDDL to EC translation
- I do it on One note
- ![](<../Photos/Pasted image 20251211215124.png>)

#### PDDL Situations in EC
- PDDL does not have explicit timepoints but when translating to EC each non permanent situation corresponds to a particular timepoints
- So we need to add them right he then describes what our initial and final situations will be 
	- ![](<../Photos/Pasted image 20251212100710.png>)
	- So we have covered translation so far but now we need to think about the reasoning
- #### Database Semantics
	- ![](<../Photos/Pasted image 20251212101042.png>)
	- Previously we have pointed out that we challenges when it comes to reasoning in FOL because our entailments follow open world assumptions
	- SO any possible model is equally plausible as any other
	- Look at the yale problem from last week
		- Sneezing could lead to shooting 
		- Sneezing could lead to not shooting
	- This could affected our narrative now last week we solved this with circumscription
	- There is another way
		- Instead of assuming that all models are the same we can have a preference, we want the smallest model the one that makes the fewest things equal this is called closed world assumption
	- In plain terms it means -> if my theory says nothing about this particular formula then we assume its false
	- ![](<../Photos/Pasted image 20251212101521.png>)
	- #### Distinguishing them
		- Circumscription was a very precision tool as in we only needed particular predicates to behave in a certain way and we changed our theory just for those predicates
		- Closed world theory completely changes our theory-> Now things that are not explicitly true are assumed to be false
		- Now if you combine this with unique names you define this database semantic
			- Lookup our table there is a result
			- If its not there then empty list -> so no result for the query
			- This is very useful for databases and helpful in planning because we do not need to compute circumscription
		- ![](<../Photos/Pasted image 20251212101936.png>)
- ### PDDL vs EC reasoning
	- ![](<../Photos/Pasted image 20251212102125.png>)
	- He says here that for any action such as carry we can calculate its preconditions
	- We check if those preconditions for my action are already present in our current situation and if they are then that action is possible then its not possible
	- What is the result of doing this particular action 
		- ![](<../Photos/Pasted image 20251212102319.png>)
		- Everything that is stopped gets removed the description and everything that has a positive gets added
- #### Reasoning example
	- go to one Note
	- ![](<../Photos/Pasted image 20251212103933.png>)
	- This is showing the formal equivalence between PDDL reasoning and event calculus reasoning 
	- In PDDL action a is possible in situation S if all preconditions are in S and we do set membership checking
		- The Event calculus equivalent is
			- ![](<../Photos/Pasted image 20251212104339.png>)
	- The resulting situation which is state transition is given by the S' = (S \ del(a)) ∪ add(a)
		- We removed deleted predicates and add new ones so simple set operations
	- In event calculus
		- ![](<../Photos/Pasted image 20251212104515.png>)
- What does this mean
	- PDDL has database semantics it has simple set operations and its direct computation
	- While event calculus is logical inference while it has a rigorous logical foundation and can handle time it is slower
- In the lecture he says
	- - **PDDL planners use efficient database-style operations** (set operations)
	- **But theoretically, they're doing Event Calculus reasoning**
	- **The formal EC framework proves these operations are correct**


### Forward Search planning
- ![](<../Photos/Pasted image 20251212104821.png>)
- Given a PDDL domain and problem we fix an enumeration of ground actions
- A = {aᵢ | 0 ≤ i ≤ n} -> this is a complete set of all possible instantiated actions
- #### Step by step algorithm
	- Determine valid actions for situation s
	- For each PDDL situation S find which actions are valid 
	- Aₛ = {aⱼ ∈ A | pre(aⱼ) ⊆ S}
		- AN action aj is valid in situation S if all its preconditions are satisfied contained in S
	- For each valid action aj produce a new situation using the formula S' = (S \ del(aⱼ)) ∪ add(aⱼ)
	- Then we build the search tree each situation becomes a node each valid action becomes an edge. We recursively generate the tree
	- Then we search the tree to find a situation S such that Sₜ ⊆ S'
	- This same tree can be built using event calculus but set operations are just more efficient but they are formally equivalent 

#### Exercise for revision
- ![](<../Photos/Pasted image 20251212105736.png>)

### Lecture 2 - Classical Algorithms and Automated planning
- ![](<../Photos/Pasted image 20251212110452.png>)
- Starting from where we left last time we established this tree from forward search planning 
- If we are going to do any sort of efficient search we are going to need a cost model like the A* algorithm 
	- It uses the cost of reaching the node and an underestimate of getting from that node to the desired node
- Now we could say that the cost of reaching a node is the number of steps to get to that node like action 1 and action 2 so on. So using the depth
- Then to count the cost of getting from the current node to desired node
	- So we could count how many goals we do not yet have to reach the situation we have
- We do not mention any ordering at all so far (for the branches)
	- Non linear paths determine the searching based on the paths so far
- ![](<../Photos/Pasted image 20251212120054.png>)
- Instead of doing search directly you could encode the planning problem as a SAT problem
	- Is there a sequence of actions of length l that reaches that goal so using the logic we have been seeing
	- Gives some history that historically A* has been used but now modern SAT solvers are fast and a good alternative

#### Quick look at the take home exercise from previous lecture
- ![](<../Photos/Pasted image 20251212120800.png>)
- He asks the question in this action schema we have one action Move
- Why do we need two action schemas and what is the distinction between them
	- In the first one 
		- ![](<../Photos/Pasted image 20251212121004.png>)
		- We are moving from wherever it is to the table
		- Second we are not moving to the table so to another block
		- Why do we need this?
			- ![](<../Photos/Pasted image 20251212121111.png>)
			- There is a big difference in the effect
			- Suppose we move c on top of a if you look at the effect this means that a will no longer be clear
			- We have distinction of effects depending if we move it on the table or on top of another block
 
- ### New scenario
	- ![](<../Photos/Pasted image 20251212121455.png>)
	- We still have blocks
	- We have a predicate in the picture it says fluent but remember in PPL its rectificed anyway this tells us if something is on the block or not
	- ![](<../Photos/Pasted image 20251212121606.png>)
	- Now we have fluents for whether a block is on top of another block
	- We have a fluent for whether the block is on the table
	- We are also going to be more specific about what our agent is doing. Is he picking up a block ? is the arm free?
		- ![](<../Photos/Pasted image 20251212121811.png>)
	- #### Actions considered
		- If we are operating on the table so a block is on the table the robot can pick it up if its free
		- If the robot has a block and it puts back down on the table then it can these actions are visualised here
			- ![](<../Photos/Pasted image 20251212122016.png>)
		- Now the same thing but instead of the table we are putting it on top of a block and removing from a block
			- ![](<../Photos/Pasted image 20251212122100.png>)


- #### Formalising the two table operation in Event Calculus
	- ![](<../Photos/Pasted image 20251212122238.png>)
	- Go to OneNote
	- He does another example too this is also in OneNote

- #### Comparison between the two formalisations
	- We do not need the distinctions in the first formalisation since we have split everything up
	- We essentially got rid of equality because the predicates do it for us.
	- This is a good example how the knowledge representation needs more or less infrastructure at the reasoning level


- He asks the question -> Well with forward search we needed to look at all the ground actions so with this formalisation (the second one) how many ground actions do we have?
	- Well pickup has 5 instances because if you look right at the top of the formalisation we have 5 constants
	- Another 5 for putdown
	- ![](<../Photos/Pasted image 20251212125557.png>)
	- Stack up for each block if we allow a being placed on itself
		- a can be placed a,b,c,d,e
		- b can be placed on a,b,c,d,e
		- So on giving 25
	- Same applies for stack down so 25 as well
	- giving 60
- If there were 50 objects -> 50 + 50 for pickup and pick down
	- Same logic if we assume a can be placed on a (50 x 50) x 2 = 5000
	- Giving 5100
- The calculation would be slightly different if we did not allow identical

- The point he makes
	- ![](<../Photos/Pasted image 20251212130622.png>)
	- The branching factor will be very large and this is an issue picture summarises it well
	- We need a good heuristic and lots of pruning to reduce the paths
	- So what else can we do?
		- We have lots of valid actions but we want relevant actions actions as well
- #### Valid vs Relevant Actions
	- ![](<../Photos/Pasted image 20251212131411.png>)
	- We cant put down a as it has c on top of it
	- I also cannot grab d from the top of e because they are not stacked
	- This is expensive computation
	- ![](<../Photos/Pasted image 20251212131604.png>)
	- We could also try to do the reverse so our goal is the scenario in the second bit
	- So what was the last action?
		- well a was stacked on b so the third one
		- Other actions are possible but dont make sense
		- This is what people do, they look at the last action

- #### Regressing actions
	- ![](<../Photos/Pasted image 20251212135841.png>)
	- 
	- As we know when planning backwards you start from the goal and work backwards and ask what state allowed me to achieve this goal
	- Goals are partial descriptions -> they only specify what matters
	- #### Why are goals more general?
		- Forward states must be complete
			- block A is on B, block C is on the table, the robot arm is empty..."
		- Goal states are partial
			- "I want block A on block B" (don't care where C is!)
	- In forward search you only track positive literals so what is true
	- However in backward search you need bot positive and negative literals?
		- When working backward you might need to specify that something should not be true to enable an action
		- To pick up block A you need `¬Holding(anything)` (hand must be empty)
		- So the negative condition becomes part of your regression goal
	- ![](<../Photos/Pasted image 20251212140555.png>)
		- Action a achieves at least one of G literals
		- Action a does not undo any of G literals
			- We cant do an action that negates one of the goals
		- This is how we cut down on our branching in our goal orientated search
	- So we ask if the last action was putting a on top of b what was the situation before?
		- ![](<../Photos/Pasted image 20251212140917.png>)
- Regression example in One note to put it together


#### Backward Search planning
- ![](<../Photos/Pasted image 20251212142709.png>)
- We first build the tree with out goal situation S_T
- For each goal G determine relevant actions A_G = {a_i ∈ A | a_i relevant for G}
- Each relevant action generates a regressed goal G'
- Recursively build a tree: goals as nodes and actions as edges

- **2. Relevance Check:** An action is relevant for a goal if it can help achieve it (the conditions mentioned in your previous image determine this)
- Then we do the calculation for G' if it is relevant
- The search succeeds when G' ⊆ S₀
	- The initial situation S0 entails all goals in G'
- Easy case vs hard case
	- ![](<../Photos/Pasted image 20251212143429.png>)
	- ![](<../Photos/Pasted image 20251212143504.png>)
- ![](<../Photos/Pasted image 20251212143608.png>)


#### Some examples he skipped go through these
- ![](<../Photos/Pasted image 20251212143653.png>)
- ![](<../Photos/Pasted image 20251212143706.png>)
- ![](<../Photos/Pasted image 20251212143918.png>)


#### Efficiency of Backwards planning
- ![](<../Photos/Pasted image 20251212144000.png>)
- #### Backward search still has issues
	- Even though we reduce branching compared to forward search it is still not enough
	- Take this example
		- ![](<../Photos/Pasted image 20251212144734.png>)
		- Its effects do not include On(a,b)
		- But it might seem relevant because maybe we need arm empty as a side effect for something else
		- The relevance check may say this could be useful because it frees the arm
		- Because we are tracking not holding C or arm empty as part of our goal the simple relevance check may not eliminate it thats what some of the slides above show
		- The basic backward checks
			- Does this action achieve something I need
			- Is this action physcially possible given what must be true
				- In order to check this you need state constrains
					- ![](<../Photos/Pasted image 20251212145226.png>)
- #### Practical reality
	- ![](<../Photos/Pasted image 20251212145402.png>)
- #### The alternative
	- You code encode the planning problem as a logical formula
	- Use a SAT solver to find the satisfying assignment
	- Extract plan from the solution
- The bottom line is there is no best planning approach is depends on
	- - Problem size and complexity
	- Available computational resources
	- Need for optimality vs. speed
	- Types of constraints in your domain
 