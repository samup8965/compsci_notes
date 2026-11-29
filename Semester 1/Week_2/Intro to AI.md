#### Adversarial Search
- #### Our Scenario
	- ![](<../Photos/Pasted image 20251006161622.png>)
- #### Our winning strategy
	- A policy for choosing moves such that whatever the opponent does, a winning is reached
	- Question
		- For a given position in some 2 player game of perfect information, can we find a winning strategy for the player whose move it is
- #### How chess can be seen
	- ![](<../Photos/Pasted image 20251006161852.png>)
	- However black moves white can move in a way that puts in a winning position

## Reading 6.1 - 6.4
#### Key words
- **Multi-agent environments**: Settings where multiple independent decision-makers (agents) interact, each pursuing their own goals.
- **Game-tree search**: A method of exploring all possible sequences of moves in a game, represented as a branching tree structure where each node is a game state and each branch is a possible move
- **Minimax search**: An algorithm that assumes you try to maximize your score while your opponent tries to minimize it; it searches for the move that gives you the best outcome assuming optimal play from both sides
- **Adversarial agents**: Opponents actively working against you to prevent you from achieving your goals (unlike random environmental factors)
- #### Three Stances
	- There are three approaches to multi-agent environments
		- Aggregate: Treat many agents collectively to predict board patterns without tracking indivduals
		- Environemental view: Consider asveraries as random environmental factors though this misses that adversaries actively work against you
		- Game theoretic view: Explictly model adversarial agents using game tree search
	- #### Chapter focus
		- We cover adversarial game tree search starting with minimax
			- An algorithm to find optimal moves in games
		- Pruning
			- Making search efficent by ignoring irrelevant branches
		- Practical limitations: When time is limited search must be cut off early
	- #### Evaluation methods
		- - Heuristic evaluation functions (estimating who's winning from state features)
		- Monte Carlo simulation (averaging many quick game simulations to completion)

#### Two-Player zero-sum games
- Games studied within AI like chess and GO are what we call deterministic
- They are two player turn taking games that are perfect information
- When we say that we we mean fully observable
- zero sum means whats good for one player is bad for the other there is no win win
- #### Some terminology
	- We use move as action 
	- Positon as state
	- Max is one player and Min is the other 
- #### How we define a game?
	- ![](<../Photos/Pasted image 20251008215311.png>)
	- Utility function gives a score to player p when the game reaches a terminal state this score tells us how desirable that outcome is for the player
	- In chess its 1 if p wins 0 f p loses and 0.5 if its a draw
- #### Example of game tree with tic tac toe
	- ![](<../Photos/Pasted image 20251008215610.png>)
	- Here we can see all the definitions in action in this examples the search tree is relatively small being only 9! but for chess there are over 10^40 nodes and so this game tree is a theoretical construct we cannot realise it in the real world

- #### 6.2 Optimal Decision in Games
	- Imagine MaX is playing tic tac toe against an opponent MIN. You cant just plan Ill move here then here then here and I win because your opponent gets to make moves too and they want to beat you
	- #### Why you need a conditional plan
		- Instead of one fixed sequence you need something like
			- If I move here and my opponent moves there Ill respond with this
			- But if he moves over there instead then Ill do something else
	- #### Two types of games
		- Binary games win/ lose only like tic tac toe
		- You use something called an AND OR search 
		- You look for a guaranteed no matter what the oppoent does
		- #### Scored games
			- This is like chess with point values
			- You need minimax search instead
			- You cant just aim for win or lose you want the best possible score assuming your opponent also plays optimally
		- We are not just planning moves we are planning responses to every possible move your opponent might make
- ![](<../Photos/Pasted image 20251008220415.png>)
- #### The setup and an introduction to the idea
	- Max is the triangle pointing up and MIN is the triangle pointing down
	- After one move by each player the game ends with a score and the numbers are at the bottom
- If you look at the tree we see it from MAX perspective so a higher number for MAX is better and lower is worse
- We see the possible options depending on what MAX chooses
- #### MINIMAX LOGIC KEY
	- Max needs to think what will min do in response to each of my moves if MAX plays a1 MIN will choose the lowest score because MIN wants to minimise
	- SO if we look at all the values were MIN tries to do this we get (3,2,2)
	- Max compares these outcomes and because of this he chooses a1 because it has the highest MIN its the best MAX can guarantee
	- MAX does not pick a3 hoping for 14 because MIN is not stupid
- #### High level minimax algorithm
	- ![](<../Photos/Pasted image 20251008221431.png>)
	- We have a recursive algorithm that calculates the value of any state in the game tree
	- At a terminal state the game is over so we just return the score
	- At a MAX node so its MAX's turn try all possible moves and pick the one with the highest minimax value
	- At a MIN node Try all possible moves and pick the one with the lowest minimax value so lowest for MAX is best for MIN
- Applied in 6.2
	- Terminal nodes have the values shown
	- After a1 we have a min node this has successors 3,12,8 we pick 3
	- do this with the rest we get 3,2,2
	- As max we pick the highest min which is 3 and so a1 is optimal
#### The Suboptimal opponent?
- Text makes a point that we assume that MIN plays optimally too but what if min makes mistakes
- The key insight is that minimax gives you the best guaranteed outcome assuming your opponent is also playing their best and its a conservative strategy.

- #### The actual algorithm
	- ![](<../Photos/Pasted image 20251008222317.png>)
	- This is composed of three functions that work recursively to find the best move for MAX
	- The first function
		- This is what you call to identify what the best move is 
		- It identifies whose turn it is MAX in this case
		- Calls MAX value to evalusate all possible moves
		- Returns the move that gives max the higest value
	- The second function
		- When its MAX turn
			- If terminal just return the games final score and no move
			- we set value and move to negative infinity as this is the worst possible starting point
			- For each possible action
				- What happens if MAX takes action a?
					- Well we call MIN because its MINS turn
					- If this value is better than the best seen so far update v and remember the move
				- We return the best value and the move that achieves it
	- The third function
		- If terminal same action as MAX
		- We set v to +infinity as this is worst for MIN as its high for MAX
		- Calcualte what happens if MIN takes action a
		- Call max on the state because its MAX's turn
		- If this value v2 is lower than the best seen so far v remember it and the move
- I go into the traveral of this algorithm in One
- We conclude that this algorithm is not feasible for complex games but does serve as a basis for analysis of games

#### 6.2.2 Optimal decisions in multiplayer games
- Here we extend minimax from 2 player games to games with 3 or more players
- In 2 player games we had a single valy because whats good for max is bad for min
- in multiplayer games each player has their own goals for we need a vector of values one for each player
- ![](<../Photos/Pasted image 20251008225147.png>)
- Here we have a 3 player game with players a,b,c each node shows a vector which shows starting from a then b then c utuility
- Each player chooses the move that gives them the highest value in theiir positon
- Each node chooses the option that benefits them they only compare their own utility and they choose nodes which maximises them
- The idea of alliances come to play for example if A and B are in weak positions and C is stronger its optimal for A and B to attack C and as soon as C weakens the alliance breaks
- If a game is not zero sum then collaboration can occur between two players so so say theres a terminal state where A = 1000 and B gets 1000 and 1000 is the highest utility then the optimal strategy is for both players to cooperate to reach this state

### Alpha Beta Pruning
- This is a crucial optimization that makes minimax search faster by eliminating branches that do not need to be explored
- What is the main idea?
	- As we search the tree we can sometimes prove that a branch wont affect the final choice so we can skip evaluating it. This is called pruning
- I trace the algorithm in One note

#### Move ordering
- The key insight is that Alpha beta pruning effectiveness depends heavily on the order in which you explore moves
- Take node D for example if we explored 14,5,2 we couldnt prune until seeing all the values but if we explored 2,14,5 after seeing 2 we would prune straight away
- #### Perfect ordering
	- Assuming b is branches and m is depth
	- we get **O(b^(m/2))** nodes instead of **O(b^m)**
		- That is roughly twice as deep in the same time
- #### Random ordering
	- - Examine about **O(b^(3m/4))** nodes
	- Still better than no pruning, but not as good as perfect ordering
- #### Dynamic move ordering techniques
	- Killer move heuristic
		- If a move was good at the previous position try it first here
		- These good moves are called killer moves
	- Iterative deepening
		- Little scenario for you to understand
			- Instead of searching to depth 4 you do depth 1 then 2 then 3 then 4
			- This may seem wasteful but each shallow search tells you which moves are good so you search those in the next iteration the better ordering saves you time
		- #### Example with chess
			- Say your at depth 4 in chess
			- ![](<../Photos/Pasted image 20251009130914.png>)
			- With iterative deepening we go to search 1 and create a ranking of all the moves say the ranking was C A D B then in depth 2 we use that order and so on
			- By the time we get to depth 4 we have a good order and so that wasted work saves us lost of time
- #### Transposition tables
	- This is like a hash solution 
	- Different move sequences reach the same board position solution is to keep this type of table 
	- When you reach s again via a different path just look up the stored value
- #### Type A and Type
	- ### **Type A Strategy - Wide and Shallow:**

		- Explore **all** moves to a fixed depth
		- Then use a heuristic evaluation function to estimate who's winning
		- Explores a **wide but shallow** portion of the tree
		- Traditional approach for chess programs

	### **Type B Strategy - Deep and Narrow:**
	
	- **Ignore** moves that look bad
	- Follow only promising lines as far as possible
	- Explores a **deep but narrow** portion of the tree
	- More common in Go (because branching factor is ~250 vs chess's ~35)
	- Recently, Type B has achieved world-champion level play in chess too (like AlphaZero)

### 6.3 Heuristic Alpha Beta Tree Search

- We move on to problems when we cant search all the way to end of the game like chess
- So we need to cut off search early at some depth 
- The estimate who is winning at those non terminal states
- ![](<../Photos/Pasted image 20251009131738.png>)
- So we replace is Termnal with is cutoff
	- This returns true if we should stop searching either terminal or reached depth limit. d tracks how deep we searched
	- Instead of utility which gives an exact final score only at terminals we have EVAL which gives an estimate of who is winning at any state
	- Each recursive call increases the depth by 1 and when we reach cutoff we stop
- #### More on evaluation
	- Eval is an estimate if the expected utility of state s for player p if we are in a terminal state EVAL must equal utility the actual final so checkmate is infinity and stale is 0
	- However for non terminals it must be an educated guess.
- #### What makes a good evaluation function
	- Computation must not take too long
	- Must be strongly correlated with actual chances of winning if eval says +5 that position should be good
		- Note dosent need to be linear but correlated

- We accept uncertainty by cutting off early. But we want our estimates to be as accurate as possible within our time constraints.

#### How to build an evaluation function
- The text describes this using features think of these as measurable properties
	- Like in chess number of pawns each side has number of knights
	- Then group similar positions together like two pawns vs one pawn endgames
		- Within this one category the eval function will estimate the proportion of each outcome so maybe 82 percent win 16 percent loss 2 percent draw and then expected value
	- #### What actually happens in chess
		- ![](<../Photos/Pasted image 20251009132600.png>)
		- ![](<../Photos/Pasted image 20251009132624.png>)
		- Simply adding these though assumes each feature contribution is independent which isnt true in chess
			- two bishops are worth more together and a bishops value increases in the endgame#

- #### Cutting off search
	- We discuss when and how to cut off the search 
	- ![](<../Photos/Pasted image 20251009133329.png>)
	- #### What is the problem with simple cutoffs
		- These can lead to errors due to approximate nature of eval functions
		- Suppose we are in a material based evaluation where the eval does
			- (my_material - opponnent materlai)
		- #### Chess scenario
			- ![](<../Photos/Pasted image 20251009133525.png>)
	- #### What is the Horizion effect and how does the picture help?
		- We have that the black bishop is doomed
		- Searching 8 ply deep black sees the bishop will captured and eval at depth 8 shows a big material loss
		- Blacks solution but its bad
			- Check the white king with a pawn for the king to move check again with another paw
			- This pushes the capture of the pawn over the horizon so beyond the search depth
			- ![](<../Photos/Pasted image 20251009133839.png>)
- #### How we solve wit singular extensions
	- Dont always cut off a fixed depth we can allow singual extenions where we search deeper in critical situations
		- These are search moves that are just clearly better than all other moves in a position deeper even when you would normally cut off
		- The logic is that if one is best the opponent has few replies so with fewer branches we can afford to go deeper
- #### Key principles for Cutting off
	- Fixed depth is simple but flaws
	- Quiescent are calm stable positions where no immediate tactics are happening
	- Not quiescent are checks captures
	- The rule is that we only cut off at these quiescent positions

#### Forward Pruning
- ### **Alpha–Beta Pruning**
	- **Purpose:** Cuts off branches that _definitely_ can’t affect the final decision.
	- **Safety:** Safe — never removes the correct move.
	- **Effect:** Speeds up the minimax search without changing the result.
- ### **Forward Pruning**

	- **Purpose:** Skips moves that _look bad_ (based on evaluation), even though they _might_ actually be good.
	- **Risk:** Saves time but may cause mistakes.
	- **Shannon’s term:** _Type B strategy_ (trade accuracy for speed).
	- **Humans do this too**  we only consider a few “promising” moves rather than all possible ones.
- #### What are some examples of Pruning Methods
	- Beam Search
		- Only keep the n best moves at each step
		- This is risky as it might accidentally discard the best move entirely
	- PROBCUT
		- - An improved version of alpha–beta that uses _statistics_ from past searches.
		- If a move is _probably_ bad (based on shallow search and past experience), prune it.
		- Found to make Othello program **64% better** than standard alpha–beta even with less time.
	- Late move reduction 
		- Assumes ordering has been done well
		- SO later moves are less likely but isntead of pruning we reduce the depth on them saving time and if a reduced search comes back we can re run with full deoth
- #### Search versus lookup
	- For things like opnenings and endgames we rely on game databases since using massive search is not needed that means we can lookup in constant time
	- So all position with 7 or fewer pieces have been solved extending to 8 is impractical

### 6.4 Monte Carlo Tree Search
- We explain why traditional alpha beta search does not work well for the game go so we explore Monte Carlo Tree search which solves problems using simulated games instead of heuristic
- #### Why alpha beta search fails in go

	- In Go, a player can have **up to 361 possible moves** (for every empty spot on the board).
	- This makes the **game tree explode in size**, so even with pruning, alpha–beta can only search **4–5 moves ahead (4–5 ply)** — too shallow to be useful.
	    
	- In chess, you can estimate strength by material (e.g., a queen > bishop).
    
	- But in Go, **territory and influence constantly shift**, and it’s unclear who is winning until near the end.
    
	- So a traditional **evaluation function** (used by alpha–beta) doesn’t work well
- #### Core idea behind Monte Carlo Tree Search
	- Instead of evaluating positions with heurisitc MCTS estimates the values of a move by running many simulated games called layouts or rollouts until they end
		- The value of a move is the average win rate from those simulations
		- For games like GO where its win lose we use win percentage
	- So instead of saying, “This position looks good because I have more pieces,”  
		MCTS says, “I’ve simulated 1,000 games from here, and I won 600  that’s probably a good move.”
	- SO how do we choose what moves to make during playout
		- We need a playout policy that biases moves towards the good ones
			- These can be learnt from neural networks
			- Or from game specific heuristics
	- Given a playout policy what do we do?
		- Need to decide two things from what positions do we start playouts and how many playouts do we allocate to each position
	- #### Answer
		- If we use Pure monte Carlo Search which is to run N random simulations from current game and choose the move with highest win 
		- This works well in simple games but not random ones hence Monte Carlo Tree Search
	- #### Monte Carlo Tree search
		- Solves this by having a growing search tree each iteration balances
			- Exploration - trying less visited moves
			- Exploitation - focusing on moves that have performed well
			- it repeats four steps 
				- Selection
				- Expansion
				- Simulation
				- Backpropagation
			- It strategically allocates simulations
- The method uses upper confidence bounds applied to Trees to balance exploration and exploitation

- ![](<../Photos/Pasted image 20251009142038.png>)
- Selection
	- We start at the root each node has its win percetnage and we move down following a selection policy so we keep expanding on the one with the highest probability so these happen in sequence once selection happens then expansion and simulation
- Expansion and Simulation
	- We reached 27/35 let me add one new possibility create a brand new node as 0/0 to represent the fact we havent explored it
- Simulation (Play out a random game)
	- Now let me test what happens from the new node playout a complete random game black wins
- Backpropagation
	- Black won let me tell all the ancestor nodes about this result travel back up the tree from the new node up to the root
- This process repeats hundreds of thousands of times

- #### Upper Confidence bounds - selection policy
	- ![](<../Photos/Pasted image 20251009143456.png>)
	
	- This formula has two parts Part 1 is the first bit exploitation
		
		- **U(n)** = total wins through node n
		- **N(n)** = total playouts through node n
		- This is just the **win rate** (average utility)
		- Example: 60/79 ≈ 0.76 (76% win rate)
		- This part says: "Pick nodes that have won a lot in the past"
	- Part 2 is exploration
		- - **C** = exploration constant (usually around 1.4)
		- **N(PARENT(n))** = number of playouts through the parent node
		- **N(n)** = number of playouts through this node
		- This part gets **bigger** when the node hasn't been visited much
		- This part says: "Give a bonus to nodes we haven't explored much"
- #### How they work together
	- From the nodes in the graph that number represents a combination of win rate and exploration
- #### Trade off
	- Early on Node with few layouts will get a high exploration bonus so we try everything
	- Later on the log term will grow and so win rate dominates so we exploit the best moves

- #### The final Decision
	- After running MCTS say a 1000 times we have a big tree with statistics now we need to make amove
	- Which child of the root do we pick
		- Do we pick the highest win rate in the tree above 10% 76% 18% so 76% because of the win rate
		- Or do we pick the one with the most playouts which is what MCTS does
			- 60/79 because we have 79 playouts
	- #### Why
		- ![](<../Photos/Pasted image 20251009144426.png>)
- #### The efficiency Argument
	- Example game: branching factor = 32, game length = 100 moves, budget = 1 billion states
	- **Minimax**: Can search **6 ply** deep (32^6 ≈ 1 billion)
	- **Alpha-beta**: Can search **12 ply** deep (prunes half the tree)
	- **MCTS**: Can do **10 million playouts** (each playout is 100 moves deep!)
	- #### Why is MCTS so effcient?
		- - Each playout only picks ONE move at each level (not all 32)
		- So one playout = 100 states, not 32^100 states
		- Linear growth (100 moves) vs exponential growth (32^6)
	- Alpha beta needs to know is this position good or bad on bad evaluation ruins everything as alpha beta will follow the wrong path
	- MCTS uses aggregate statistics - one bad playout does not matter much
- #### WHen is Alpha better
	- - Some games have "do-or-die" moves (one move wins/loses immediately)
	- MCTS might **randomly miss** that critical move in playouts
	- Alpha-beta **systematically** checks every move - won't miss it
- ![](<../Photos/Pasted image 20251009145109.png>)


### Chapter 5 - Constraint Satisfaction Problems
- #### Defining Constraint Satisfaction Problems
	- #### The three components
		- Variables like in algebra
		- Domains so possible values for each variable
			- Different variables can have different domains
		- Constraints
			- Each constraint has
				- Scope so which variable it affects
				- What combinations are legal
		- An example
			- **Example constraint:** X₁ > X₂
			- Scope: (X₁, X₂)
			- Rel: {(3,1), (3,2), (2,1)} ← all valid pairs
	- #### Some terminology
		- Consistent/legal - Dosent violate constrains
		- Complete is every variable has a value
		- Partial is some variables still unassigned
		- Solution means complete + consistent assignment
	- #### A common example
		- Sudoku 
			- - **Variables**: Each empty cell
			- **Domains**: {1, 2, 3, 4, 5, 6, 7, 8, 9}
			- **Constraints**:
			    - All different in each row
			    - All different in each column
			    - All different in each 3×3 box
- #### Example problem
	- ![](<../Photos/Pasted image 20251009152956.png>)
	- We have states modelled as nodes and we need to colour each state in a way that no two neighoring regions have the same colour 
	- The constrains on this would be
		- - SA ≠ WA, SA ≠ NT, SA ≠ Q, SA ≠ NSW, SA ≠ V

		Plus border constraints:

		- WA ≠ NT, NT ≠ Q, Q ≠ NSW, NSW ≠ V
	- And when we give these constraints we expand to all values
	- Why use CSPS
		- Many problems lend themselves to these problems
- #### Another example job scheduling
	You need to schedule tasks in a factory (like assembling a car) while respecting rules about:
	
	- **Order**: Some tasks must happen before others (axle before wheel)
	- **Duration**: Each task takes time (10 minutes to install axle)
	- **Resources**: Limited workers/tools (only one axle tool)
	- **Deadlines**: Finish everything by 30 minutes

#### **The CSP Formulation:**

- **Variables**: Each task (AxleF, WheelRF, etc.)
- **Values**: The start time of that task (in minutes)
- **Constraints**: The scheduling rules
    - Precedence: "Task A must finish before Task B starts"
    - Resource limits: "These two tasks can't happen at the same time"
    - Deadlines: "Everything done by minute 30"

#### **Why This Matters:**

Instead of manually trying to figure out a valid schedule (nightmare!), you:

1. **Model the problem** as variables, domains, and constraints
2. **Feed it to a CSP solver**
3. **Get a valid schedule** that respects all the rules

The CSP solver automatically handles the complex interactions between all the constraints and finds a solution (or tells you it's impossible).

#### **The Key Insight:**

**Scheduling = Finding start times that satisfy all the rules = CSP**

Real factories use this for complex schedules with hundreds of tasks, and CSP solvers can handle it efficiently!

That's the main takeaway - CSPs are a practical tool for real-world scheduling problems

### Variations on the CSP formalism
- CSPs are a framework that covers many problem types here are some examples
- Types of domains
	- FIxed set of options like red blue green or 1,2,3,4,5 problems like sudoku
	- These can be solved systematically
	- We can have infinite discrete so Integers strings
		- Examples of this are Job scheduling start times can be any integer
		- We need smart constraint representations as we cant list everything
	- Continuous domains
		- Real numbers
		- Linear programming is the most famous
	- Types of constrains
		- Unary
			- SA cannot be green so just restricts one variabke
		- Binary
			- SA != NSW
			- We can draw some constraight graph most CSP focus on these
		- Higher order
			- Between X,Y,X X < Y < Z
		- Aldiff
			- All variables involved in the constraint must have different values like sudoku
	- Why does this matter
		- The type of problem will need different techniques to solve
			- FInite domains can use standard CSP like backtracking
			- Continuous domains will need linear programming
			- Binary constrains simpler algorithms 
- #### There is cryptographic example

#### The dual graph transformation
- This is a trick to convert non binary constrains into binary ones
- In the original variables are things and constrains connect them
- while here we make constraints variables and then we need new constraights to connect them
- #### Example
	- **Variables:** X, Y, Z with domains {1, 2, 3, 4, 5}
	- - **C₁:** X + Y = Z (ternary - involves 3 variables)
	- **C₂:** X + 1 = Y (binary - involves 2 variables)
	- #### Step 1 We find all valid tupes for each constraint
		- ![](<../Photos/Pasted image 20251009155926.png>)
	- Now we need a constraint that says the tuples chosen the c1 and c2 must agree on their shared variables
		- So **R₁ = {((1,2,3), (1,2)), ((2,3,5), (2,3)), ((3,4,5), (3,4)), ((4,1,5), (4,5))}** ← only the compatible pairs
		- Assign say c1 2,3,5 and c2 2,3 and we have the solution x=2 y=3 and z= 5
- #### Why is this useful
	- This allows us to oconvert any CSP into binary CSP but
		- - **Pro:** Now all constraints are binary (easier for some algorithms)
		- **Con:** Domain sizes explode (C₁'s domain has many tuples, not just 5 values)
- #### Why keep global constraints
	- Saw we have an alldiff between (F,T,U,W,R,O)
	- To convert this into binary constrains we would need 15 
- #### Preference Constraints
	- All the constrains have been hard as in they must be satisfied
	- but problems have preferences
	- ![](<../Photos/Pasted image 20251009160632.png>)
- #### How do we handle these
	- We can encode costs and find a solution that satisfies all hard constraints and minimises total cost
	- Bottom line these turn CSPs into optimizations 


### Constraint Propagation: Inference in CSPs
- When solving CSPS there are two strategies
	- Search - try different variable assignments
	- Constraint propagation - use the constraints to eliminate impossible values before or during search - we are focusing on this
- Simple case
	- This handles **unary constraints** - rules about a single variable.

	**Example:** If you're coloring a map of Australia and South Australians hate green, the SA variable starts with domain {red, green, blue}. Since "no green" is a unary constraint, you simply remove green, leaving {red, blue}.

- ### Arc Consistency
	- This handles **binary constraints** - rules between two variables.

	- A variable X is arc-consistent with respect to another variable Y if:

	- For **every** value in X's domain
	- There exists **at least one** value in Y's domain
	- That satisfies their constrain
- Example
	- Suppose we have y = x^2 where both digits can be 0-9
	- Valid pairs are (0,0), (1,1), (2,4), (3,9)
	- So to make X arc consistent Xs domain shrinks to {0,1,2,3}
	- To make y arc consistent we have {0,1,4,9}
- When does it not work
	- ![](<../Photos/Pasted image 20251009162943.png>)
	- While with example 1 take the number 5 well 5 squared is 25 which is outside the range so we can remove it

- #### AC-3
	- Arc consistency algorithm
	- This is an algorithm that checks all constraints in your CSP and removes values from variable domains that cant be part of any solution - like a pruning algorithm
	- #### Core mechanism
		- Works by checking arcs which is just a directed constraint between two variables
		- for the arc between xi and xj ac-3 will ask can I remove any values from xi's domain
			- It does this by going through each value in Xi
				- Is there at least one value in Xjs domain that satisfies the constraint
				- If no remove if yes keep
	- ![](<../Photos/Pasted image 20251009164423.png>)
	- Due to time I have not traced it

#### Path Consistency
- Problem with Arc consistency if we have states in australis like WA NT SA which must all be different colours we can do pairwise checks and they would all pass look
	- ![](<../Photos/Pasted image 20251009164711.png>)
	- Every single one passes because it only looks at two variables at a time not with three simultaneously 
- So path consistency looks at triples of variables and checks paths through them
	- ![](<../Photos/Pasted image 20251009165034.png>)
	- A good way of thinking of it is can two variables be satisfied together with a third variable in between

#### K - consistency 
- This true if for any set k-1 variables all the way down to 1 is consistent 
- If we have n consisteny no backtracking needed
- K consistency is just about checking bigger and bigger roups of variables to catch problems earlier and reduce the search space

#### Global constraints 
- Regular constrains involve maybe 2 variables if binary 1 if unary
- Global involve many variables at once
- #### Alldiff constraint
	- All variables must have different values like sudoku or scheduling
- Key insight
	- If you mane m variables and n possible values m > n its impossible
	- ![](<../Photos/Pasted image 20251009170050.png>)
- Example with Airline scheduling - bounds propagation
- **Variables:**
	- F₁: passengers on flight 1 (plane capacity 165)
	- F₂: passengers on flight 2 (plane capacity 385)
- Initial domains are 
	- - D₁ = [0, 165]
	- D₂ = [0, 385]
- **Constraint:** F₁ + F₂ = 420 (must carry exactly 420 people)I
- Working out f1 new range lets find its minimum well if we have total 420 and f2 can carry 385 then 420 -385 is 35 so new min is 35
- What about f2 new min well do the same we get 255
- SO we tighten the bounds between them 

Example with  Atmost constriant
- ![](<../Photos/Pasted image 20251009170801.png>)

#### Sudoku under the principle
- ![](<../Photos/Pasted image 20251009195032.png>)
- ### Setup
	- - 81 squares total
	- Some squares are empty (have domains {1,2,3,4,5,6,7,8,9})
	- Some squares are pre-filled with a single digit
	- 27 different **Alldiff** constraints (one for each row, column, and 3×3 box)
- E6
	- Focusing on the square E6 what Alldiff constrains apply to E6
	- So its under row e - all squares in row e must be different
	- Column 6 - all sqaures in column 6 must be different
	- middle boc the center 3x3 must all be different
- #### Step 2
	- Apply arc consistency to remove values
	- So what valyes can E6 not be?
		- So we can remove 1,2,7,8 you can see why in the picture
		- From column 6 we can remove 5,6,2,8,9,3
		- After arc consistency we are left with {4} which is the answer
	- We can repeat this for different values 

#### 5.3 Backtracking Search for CSPs
- Sometimes after all the constrain propagation AC-3 you still have multiple values for variables so you need to search for a soltution
- Naive approach say we have 3 variables and 3 colours 
	- At level 1 you have 9 choices
	- At level 2 you have 6 
	- at level 3 you have 3 
	- The naive approach explores the same assignement multiple times like
		- ![](<../Photos/Pasted image 20251009200444.png>)
		- There 3! ways of doing this and thats just 3 elements
		- The complexity is n! d^n when there are d^n assignements
		- We need to remove redundant work
- #### Key insight Commutativity
	- We are saying the order does not matter for the result 
	- If we assign the same colours to each state but in a different order they are the same thing
	- So we impose an ordering i draw the tree in oneNote
- #### Simple bactracking algo
	- ![](<../Photos/Pasted image 20251009201853.png>)
	- Standard backtrack algo have traced in One Note 
	- Notice how we have one representation of state and we alter that representation instead of creating new ones for memory efficency
		- We dont need to copy entire assignments just add and remove from variable assignments

- #### CSP backtracking can be improved
	- By using domain independent heuristics that take advantage of the factored representation of CSPS
	- Examples
		- Minimum remaining value - picking variables with fewest legal values remaining
		- #### Factored representation meaning
			- ![](<../Photos/Pasted image 20251009205221.png>)
- #### Four ways to improve backtracking?
	- Which variable should be assigned next - MRV
	- In what order should its value be tried LCV
	- We have an inference in the function above but which one should we use
	- notion of intelligent backtracking
		- Can we backtrack more than one step when appropriate
		- Sometimes the problem is way back up the tree not just one level up save
		- ![](<../Photos/Pasted image 20251009205511.png>)
- Saving partial results
	- ![](<../Photos/Pasted image 20251009205616.png>)
- So lets go into each of these improvements
- #### 5.3.1 Variable and value ordering
	- So which variable do we assign next and which value do we try first
	- Could do static ordering like just in the order given
	- #### What are some better ways?
		- Pick the variables with the fewest legal values first
		- We do this because if a variable will fail anyway discover it early and backtrack sooner
		- ![](<../Photos/Pasted image 20251009210019.png>)
		- Degree heuristic
			- Pick the variable involved in the most constraints with other unassigned variables this is useful when all variables have equal options
	- #### Value ordering
		- Fail last
			- Try eliminate values that eliminate the fewest options for neighbouring variables this leaves max flexibility for the future
			- **Example**: When choosing a color for Queensland, prefer red over blue if blue would eliminate SA's last legal option
			- If you wanted to try all solutions though this does not matter
#### 5.3.2 - Forward Checking
- ![](<../Photos/Pasted image 20251009210636.png>)
- ![](<../Photos/Pasted image 20251009210659.png>)
- We catch dead ends faster

#### Intelligent backtracking
- backjumping
	- Keep a track of a conflict set for each variable these are the assignments that eliminate its possible values
	- SO when a variable fails backtrack to the most recent variable in its conflict set
	- In the example above: SA's conflict set is {Q=red, NSW=green, V=blue}, so backjump to V 
	- How to build them?
		- So as we are forward checking and removing from domains we can add to conflict sets 
		- This is made redundant by forward checking 
	- Conflict directed backjumping
		- The problem with the simple one is it only notices failure when a variable domain becomes empty but sometimes a branch is doomed earlier
		- ![](<../Photos/Pasted image 20251009211710.png>)
		- Dont really understand this just know its better and if we need to deep this more its here for reference
	- #### Pictures of algorithms not in notes
		- ![](<../Photos/Pasted image 20251016114314.png>)
		- ![](<../Photos/Pasted image 20251016114331.png>)

#### 5.5 The structure of problems
- The main idea here is that we can break big problems into smaller ones and below we go through an example
- ![](<../Photos/Pasted image 20251009212707.png>)
- Tasmania is not connected to the mainland so colouring tasmania and the mainland are independent subproblams hence we can solve them separately then combine
- #### Why this matters
	- If you have n variables with d possible values then  then the complexity is (d^n) which is exponential
	- While if we use decomposition we can split into n/c sumproblems
		- Then we we have n/c * d^c which is linear time
	- Concrete example
		- Suppose we had 100 boolean variables if we didnt split we would have 2^100
		- But if we did say 4 subproblems 2^25 *4 this is less than the second
- #### Tree Structured Problems
	- Complete independence is rare but tree structures where any two variables connect via one path are east to solve
	- Solution is Directional Arc consistency
		- Remember the definition for arc consistency 
		- With directional arc consistency we only check for consistency in one direction parent to chil
		- #### Example
			- ![](<../Photos/Pasted image 20251011091103.png>)
			- Step 1 is a topological sort which is what?
				- We order variables so each parent comes before its children
				- ![](<../Photos/Pasted image 20251011091153.png>)
			- Suppose we use the first one
			- Step 2 we apply DAC so we work backwards through the ordering and make each variable arc consistent with its parent
				- ![](<../Photos/Pasted image 20251011091347.png>)
			- The magic
				- We can now assign values and now backtracking is needed because we have DAC guaranteed compatibility at each step
				- ![](<../Photos/Pasted image 20251011091459.png>)
		- 
	- #### Note
		- ![](<../Photos/Pasted image 20251011091705.png>)
		- This is the actual algorithm now for time sakes this week I have not traced this algorithm if needed for revision or labs here it is. It should not take too long
- ### Cutset conditioning
	- #### The problem
		- Most constraint graphs are simply not nice trees they have cycles. We cant apply the tree algorithm directly
	- #### The solution
		- Break the cycles custset conditioning means
			- Find a cutset so a small set of variables that if removed turns the graph into a tree
			- Try all possible values for those cutset varaibles
			- Solve the remaining tree efficently
		- #### Example
			- ![](<../Photos/Pasted image 20251011092350.png>)
			- Here SA is connecting to many states creating cycles so lets cut it
			- ![](<../Photos/Pasted image 20251011092419.png>)
			- ### The algorithm
				- Step 1 Choose a cutset
					- We have picked SA
				- Step 2
					- Try all values for SA For each colour SA could be so red green blue
					- ![](<../Photos/Pasted image 20251011092542.png>)
					- If any of these attempts lead to a valid solution you are done
		- #### Key conditions
			- Cutset variables must make the remaining graph acyclic so no loops
			- If remaining CSP has a solution for a given cutset assignment return it together
			- #### Trade off
				- Smaller cutset = more efficent tree solving - fewer combinations but larger remaining tree to solve so larger n-c
				- Larger cutset = more combinations to try but n-c is smaller 
				- We want to find the smallest one
		- #### Quick example
			- Total time: **O(d^c × (n-c)d²)**
				- This being the combinations left to try
				- Remaining tree
				- We want to minimise c even if it means solving a slightly bigger tree
		- #### Example with 10 variables and 3 colours
			- Cutset size = 2
			- Combinations = 3^2 so 9
			- Tree size is now 10 - 2
			- So we have 9 x (8x9)
		- ![](<../Photos/Pasted image 20251011093729.png>)
- #### Tree Decomposition
	- This is a different approach to cutset Conditining. Instead of removing variables we group variables into clusters that form a tree structure
	- ![](<../Photos/Pasted image 20251011093951.png>)
	- #### Three requirements
		- A valid tree decomposition must satisfy
		- 1. Every variables appears in at least one tree node
		- 2.If two variables share a constraint they must appear together in at least one node
		- 3. If a variables appears in two nodes it must appear in every node along the path connecting them
			- If you notice SA is in 4 but it also appears in all nodes on paths connecting these nodes together
	- #### How do we solve Using Tree Decomposition
		- Step 1 - We apply the Tree CSP- SOolver. SInce the decomposition is a tree we use the efficient tree algorithm
		- Time complexity is
			- ![](<../Photos/Pasted image 20251011094407.png>)
		- For each cluster we solve all variables in that cluster together
			- An example would be {SA, NT, Q} needs all three colour combinations
			- So if d is 3 thats 27 combinations we can apply DAC between the clusters
			- Work through the Tree
	- #### Why is Tree width the Key metric?
		- So tree width is size of the largest cluster - 1
		- Looking at the figure that gives us 2
		- The smaller the tree width the faster solving because in the complexity above the with is the driving factor
		- We need to find decomposition with minimal tree width
- #### Tree decomposition vs CutSet Conditioning
	- Cutset is O(d^c × (n-c)d²)
	- Tree is Time: O(n·d^w + 1)
	- Which is better?
		- This depends on the graph so if the cutset is smaller than the width c < w + 1 then cutset wins however if the width is small tree decomposition wins
		- However cycle cutset can be executed in linear time memory while tree decomposition requires an exponential w

#### What is value symmetry
- In many CSPS multiple solutions are essentially the same solution with the labels swapped 
- Like in our original problem
	- **One valid solution:**
	- NT = red
	- SA = green
	- WA = blue
- But we have 5 other "different" solutions which are just permutations
- The waste?
	- With d colours every solution has d! versions and our search wastes time finding these
- The solution? Symmetry Breaking Constraints
	- Add a constraint that forces one canonical ordering
	- Like NT < SA < WA so NT gets the first colour and so on
	- We reduce the search space
- Trade off
	- **Easy cases:** Map coloring—simple to add NT < SA < WA
	**Hard cases:** Finding the perfect symmetry-breaking constraint is **NP-hard** in general
 


 
.
