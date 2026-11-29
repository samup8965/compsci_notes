#### Chapter 8
- -  be able to define the syntax and semantics of first-order logic;
- be able to translate between formulas of first-order logic and their natural language glosses; 
- be able to define the notions of _satisfiability_ and _validity_, and understand their relationship;
- be able to define _prenex form,_ _Skolemization_ and _clause form,_ and be able to transform formulas into equisatisfiable sets of clauses;
- understand the notion of _most general unifier_ and be able to reproduce the rules of _resolution_ and _factoring_;
- be able to explain what is meant by the _correctness and completeness_ of resolution theorem-proving. (Proofs of the relevant theorems are not examinable.

#### 8.1 Representation Revisited
- **Main Argument:** Different representation languages have different strengths and weaknesses for knowledge representation
- #### For example
	- Programming languages are good at storing facts in data data structures like World[2,2] in put
	- Its bad a deriving new facts from existing ones (requires domain-specific code written by programmers)
	- Bad at: Handling partial/uncertain information (e.g., "pit in [2,2] OR [3,1]")
- #### Propositional logic
	-  Good at: Declarative approach (separate knowledge from inference; inference is domain-independent)
	-  Good at: Handling partial information (using disjunction `∨` and negation `¬`)
	-  Good at: Compositionality (meaning of combined statements depends predictably on parts)
	- Bad at: Concisely describing complex environments (requires writing separate rules for each object/square)
- #### First Order Logic
	- - Good at: Structured representation (can express general rules once, like "Squares adjacent to pits are breezy")
	- More expressive than propositional logic
- **Procedural vs. Declarative:** Programming languages require you to write _how_ to do things; logic languages let you write _what_ is true and let the system figure out inference

- #### 8.1.2 Combining the best of formal and natural languages
	- First-order logic combines the best features of formal logic (clarity, compositionality) with the expressiveness of natural language by organizing knowledge around objects and relations
	- #### The building block of First Order Logic
		- **Objects** (nouns/noun phrases)
			- Things that exist: people, houses, numbers, Ronald McDonald, colors, wars
			- Can be simple entities or complex (e.g., "one plus two" is an object)
		- **Relations** (verbs, adjectives, adverbs)
			- Unary relations (properties): red, round, prime, smelly
			- N-ary relations: brother of, bigger than, inside, owns, occurred after
			- Describe how objects connect to each other
		- **Functions** (special relations)
			- Relations with exactly one output for a given input
			- Examples: father of, best friend, plus, one more than
			- "One plus two" = function "plus" applied to objects "one" and "two"
- #### Why does first Order logic work?
	- **Declarative:** Like propositional logic separates knowledge from inference
	- **Compositional:** Meaning comes from parts combined together
	- **Expressive:** Can write general rules once (e.g., "Squares neighboring the wumpus are smelly") instead of repeating for each case
	- **Universal quantification:** Can express "some or all objects" not just specific facts
- #### What does Ontological commitment mean?
	- What the language assumes reality contains
	- For example propositional logic assumes facts that are true or false
		- Model: We assign true or false to each proposition
	- First order logic - Assumes Objects with relations among them
		- The model is more complex it must represent objects and their relations

## 8.2 Syntax and Semantics of First-Order Logic
- #### What is a model?
	- A model is a possible world that gives meaning to the logical sentences you write. Its the bridge between abstract symbols and real things
	- Like in propositional logic models
		- Symbol P -> True or false
		- Symbol Q -> True or False
		- Thats it with this model
	- #### First Order Logic models
		- These have actual objects in them
		- #### Domain
			- the set of objects that exist in the possible world
			- It must contain at least one object
			- Example could be
				- Example domain: {Richard, John, Richard's left leg, John's left leg, Crown}
		- #### Relations
			- Connect these objects
				- King of relation links Richard to England
				- Evil property applies to john
		- #### Functions
			- These map objects to objects
			- Like the father of function
- #### Example in text
	- - Richard the Lionheart (King of England 1189-1199)
	- King John (his brother, ruled 1199-1215)
	- Richard's left leg
	- John's left leg
	- A crown
	- ![](<../Photos/Pasted image 20251016141741.png>)
- #### Relations and functions in Models
	- A relation is simply as set of tuples of objects that have a particular connection so 
	- ![](<../Photos/Pasted image 20251016141936.png>)
	- Richard is brother of john and john is brother of richard
	- We have the on head relations
		- { <Crown, John> } - so the crown is on johns head
	- We have the person property
		- {Richard, John} — both are persons
	- King property
		- Just {John}
	- #### Functions
		- A function is a relation where each input has exactly one output
			- So left leg function
				- Richard> → Richard's left leg
				- John -> Johns left leg
		- Each person maps to exactly one left leg
- #### Key difference
	- Relation can have many tupes with the same first element while the the function must have exactly one output per input
	- So brother of relation you can have multiple brothers
	- But left leg you can only have one left leg

- ## Symbols and Interpretations
	- ![](<../Photos/Pasted image 20251016142716.png>)
	- Atomic Sentences: these are basic facts like king john
	- Complex sentences use logical operators
	- Atmoic sentences have two forms so predicates like King(john) or Brother(Richard,John) and term = term so richard = LionHeart
- ### Symbols and Interpretations in First Order Logic
	- Three types of Symbols
		- Constant symbols - stand for objects
			- So like Richard, John, Crown
			- In the model: map to actual objects
		- Predicate Symbols - stand for relations
			- Examples Brother king Onhead Person
			- Each has arity (number of arguments)
			- Brother (x,y)
			- King(x)
		- Function symbols - just stand for functions
			- leftleg Mother
			- These also have arity but its just one x that maps to another
	- #### What is an interpretations?
	- An interpretations is a mapping that says
		-  this constant symbol refers to this object
		- This predicates symbol refers to this relation
		- This function symbol refers to this function
	- #### Interpretation 1
		- Richard -> Richard the linheart
		- John -> King John
	- #### Interpretation 2
		- Richard -> The crown
		- John -> King Johns left leg
- #### Important notes
	- Not all objects need names: The crown and legs exist but arent named by constant
	- Objects can have multiple  names: Both Richard and John could refer to the crown although our knowledge base should rule out such contradictions
	- The model determines the truth
- ![](<../Photos/Pasted image 20251016144342.png>)
- This shows all the possible combinations for a language with 2 symbols and 1 binary relation
- Each circle is a different model and the main point is we cant check all possible models like we did in propositional as we have 2^n in propositional 
- But if first order logic we have objects and relations which mean we have an unbouded number of models


#### 8.2.3 Terms
- Term is a logical expression that refers to an object in the model
- ### Two types of Terms
	- Simple terms (Constants)
		- just a name
	- Functions - Complex terms
		- A function symbol with arguments - leftleg(john)
		- Still refers to a single object but in a more complex way
		- LeftLeg(John) -> King Johns left leg

#### 8.2.4 Atomic Sentences
- An atomic sentence is the simplest kind of sentence - a predicate symbol followed by a list of terms
- For example Brother(Richard,John) richard is the brother of john
- King(John) - stakes that john is a king
- #### More complex examples
	- Married(Father(RIchard), Mother(John)) richards father is married to richardsmother
	- **LeftLeg(John) = LeftLeg(Richard)** states that John's left leg is the same object as Richard's left leg. This would be true only in unusual circumstances, but it shows how you can use complex terms with the equality relation

#### 8.2.5 Complex Sentences
- ![](<../Photos/Pasted image 20251016145636.png>)

#### 8.2.6
#### Quantifiers?
- Quantifiers let you make statements about entire collections of objects instead of naming each one individually we have two universal and existential
- #### Universal Quantification 
	- This means for all so you are saying something applies to every object in the domain
	- ![](<../Photos/Pasted image 20251016150207.png>)
	- This reads as for all x if x is a king then x is a person
	- #### How it works
		- We check the sentence above and then we need to check this for cases where
			- x -> Richard the lionheart
			- x -> King john
			- All the others
			- If we check them all the implication holds and so the universally quantified sentence is true
- Alternativly we could use disjunction and list every case but this becomes impractical for large domains
- #### Existential Quantifiers
	- This means there exists so it lets you make a claim about at least one object in the domain which specifying which one
		- ![](<../Photos/Pasted image 20251016151026.png>)
		- This reads as there exists an x such that x is a corwn and x is on john head
	- #### How they work
		- These are true in a model if at least one of the extended interpretations makes the sentence true not all of them need to be

		- Looking at the cases: Richard is not a crown, so that fails. King John is not a crown, so that fails. Richard's left leg is not a crown. John's left leg is not a crown. But the crown is a crown, and the crown is on John's head. So with x assigned to the crown, both parts are true, making the entire sentence true
	- ## Why Using ∃ with Implications is Weak

		- The text notes that ∃x Crown(x) ⇒ OnHead(x, John) is a weak statement. An implication is automatically true whenever the premise is false. So even if nothing is a crown, the implication would still be satisfied. This is why using ∃ as the main connective with implications usually doesn't capture what you actually want to say.
- #### Nested Quantifiers
	- These allows us to express more complex relationships so examples
	- #### Brothers are siblings
		- ![](<../Photos/Pasted image 20251016151723.png>)
		- For all x and fr all y if x is a brother of y then x is a sibling of y. Both quantifiers are universal so you are making a claim about every pair of objects.
		- Siblinghoof is symmetric 
			- ![](<../Photos/Pasted image 20251016152025.png>)
		- #### DIfferent types of Quantifiers
		- Everyone loves somebody means for every person there is someone that person loves.
			- ![](<../Photos/Pasted image 20251016152155.png>)
		- On the other hand to say there is someone who is loved by everyone 
			- ![](<../Photos/Pasted image 20251016152252.png>)
	- #### The order matters Crucially
		- The order of quantifiers completely changes the meaning. With ∀y ∃x Loves(y,x), each person might love a different person. But with ∃y ∀x Loves(x,y), there is one specific person that absolutely everyone loves. These are very different claims.
	- ## Common Confusion with Variable Names

		Consider ∀x Crown(x) ∨ ∃x Brother(x,Richard). The text warns that this can be confusing because the same variable name x is used in different scopes. The x in the first part is not the same x as in the second part. To avoid confusion, it's better to write ∀x Crown(x) ∨ ∃z Brother(z,Richard) using different variable names.

- #### Connections between for all and there exists
	- These two are connected it is the same thing to say
		- Saying that everyone dislikes parsnips is the same as saying there does not exists someone who likes them
		- ![](<../Photos/Pasted image 20251016152918.png>)
		- ![](<../Photos/Pasted image 20251016153037.png>)
- ### 8.2.7
	- First order logic has a special way to state that two terms refer to the same object. You can use the equality symbol to say that two different names or expressions pick out identical objects 
	- #### Simple equality
		- Father(John) = Henry states that the father of john is the same objecy as Henry
	- #### Stating what is not Equak
		- You can also use negation to state that two terms do not refer to the same object to say that richard has at least two brothers 
		- ![](<../Photos/Pasted image 20251016153818.png>)
		- There exists and x and y such that x is a brother of richard and y is a brother of richard and is x is not the same object as y
- ### 8.2.8 - Database Semantics
	- #### What is database semantics
		- Database semantics is a different way of interpreting first order logic sentences compared to standard first order logic semantics its designed to match how databases work
	- #### The problem with standard Semantics
		- Suppose you write: Brother(John, Richard) ∧ Brother(Geoffrey, Richard)
			- This states that John and Geoffrey are both brothers of Richard. Under standard first-order logic, this sentence would be true in many different models. But it doesn't rule out models where Richard has other brothers besides John and Geoffrey. You could have a model where Richard has ten brothers, and the sentence would still be true
	- #### The database Semantics Assumptions
		- The unique names assumption which means every constant symbol refers to a distinct object so John Geoffrey and Richard are three different people no tow can be the same
		- The closed world assumption as well which means the facts stated in the database are all the facts that exist. If something is not stated or derivable its false. So if you only state that John and Geoffrey are Richards brothers then Richard has exactly those two brothers and not others
		- This is fundamentally different from standard semantics. In standard first-order logic, a sentence like "Richard has exactly two brothers" requires you to write out the logical formula explicitly. But in database semantics, you just list the facts you know, and anything not listed is assumed false.
		- Under database semantics, the sentence Brother(John, Richard) ∧ Brother(Geoffrey, Richard) completely captures the state of Richard's brothers he has exactly John and Geoffrey as brothers
		- Database semantics is more practical for real applications because it avoids the awkwardness of having infinite many possible models.
		- There is no universally correct semantic

## 8.3
- #### Assertions and queries in first-order logic
	- Assertions are sentences added to a knowledge base 
	- Queries are questions you ask about what the knowledge base entails.
	- Together they form the practical basis for using first-order logic
	- #### Adding Assertions to the knowledge base
		- You add sentences to the knowledge base using TELL for example
			- TELL(KB, King(John)) adds the fact that John is a king.

				TELL(KB, Person(Richard)) adds the fact that Richard is a person.

				TELL(KB, ∀x King(x) ⇒ Person(x)) adds a general rule stating that all kings are persons.

		- These assertions build up your knowledge base incrementally
		- ASK(KB, King(John)) asks whether John is a king. This returns true, because you asserted it directly.

			- ASK(KB, Person(John)) asks whether John is a person. This also returns true, because John is a king and you have the rule that all kings are persons, so you can derive that John is a person.
	- #### Quantified Queries
		- ASK(KB, ∃x Person(x)) asks whether there exists at least one person. Given the assertions above, this returns true.
	- #### Finding Specific Answers
		- ASK VARS(KB, Person(x))
			- So this asks which values of x make Person(x) true and the answer would be a stream of answers
	- #### Key difference
		- Asking for ∃x Person(x) is not as useful as ASK VARS because the first will give you true or false and the latter gives you an object

### The kingship Domain in First Order Logic
- Objects in this domain are people. We can assert simple facts using predicates like Male and Female. You can assert Elizabeth is female and Charles is male
- Kinship relationships are represented as binary predicates: parenthood, brotherhood, marriage, and so on
- Each person has exactly one mother and one father because these are functions they map one person to exactly one other person.
- Instead of asserting every possible relationship we do
	- A mother is defined as a female parent
		- ![](<../Photos/Pasted image 20251016170702.png>)
	- Ones husband is ones male spouse
		- ![](<../Photos/Pasted image 20251016170839.png>)
	- Parent and child are inverse relations
		- ![](<../Photos/Pasted image 20251016170912.png>)
- #### Axioms vs Theroems Vs Definitions
	-  Axioms are just facts you simply assert basic truths you derive them
	- Theorems are facts you can prove from axions
	- Definitions are a way of expressing relationships in terms of other predicates
	- However not all axioms are definitions you may have an axiom that sibling relationships are symmetric this does not tell you what a sibling is
- #### Partial definitions
	- Some predicates have no complete definition for example you cannot derive what makes someone a person from simpler predicates. Instead you write partial specifications describing needed properties like a person must have parents but its not complete
- #### Key takeaway
	- Axioms are the starting facts and rules you put into a logical system. Some are just simple facts like Jim is male or Jim is married to laura
	- The problem is that even with these facts the system cannot always figure out things that seem obvious
	- You many think saying Jim is married to laura implies laura is married to jim 
	- But the system cant figure this out on its own you need the symmetric property

- ## 8.3.3 Numbers, Sets and lists
	- Here we show how to define natural numbers and sets using only logical axioms 
	- #### Starting point
		- - 0 is a natural number
		- Every natural number _n_ has a successor _S(n)_ (the next number)
			So: 0, S(0)=1, S(S(0))=2, and so on
	- ![](<../Photos/Pasted image 20251016172512.png>)
	- If m is not equal to n then the sucessors are not equal either
	- #### Defining addition
		- - _m + 0 = m_ (adding zero doesn't change anything)
		- _m + S(n) = S(m + n)_ (adding the next number means "take the successor")
	- ### Once we define addition we can build everything else
		- Multiplication is just repeated addition
		- Exponentiation is repeated from multiplication
		- Point is all of number theory is built from a constant a function a predicate and 4 axioms
	- #### Sets
		- ![](<../Photos/Pasted image 20251016173200.png>)
		- Axiom 1 says we either have the empty set or made by adding something to another set 
		- Axiom 2 says there is no element x such that adding it to something give you empty
		- Axiom 3
			- Sets dont have duplicates so if x is an element of s and we try to add it we get that same s
		- Axiom 4
			- x is a memeber of s if and only if s was made by adding some element y to another set and either
				- x = y so x is that element or x was already there
		- Axiom 5
			- Standard subset def
		- Axiom 6
			- Standard equal def
		- Axiom 7
			- Standard intersection
- #### Lists
	- These differ in that that lists are ordered and have duplicates
	- ![](<../Photos/Pasted image 20251016173911.png>)

### 8.3.4 The wumpus world
- This is an example where an agent explores a cave to find gold while avoiding dangers
- The scenario is an agent navigates a grid of rooms. The agent can perceive things and must reason about what is in nearby rooms
- #### Percepts (what the agent sees) - binary predicate
	- Stench - smells the wumpus monster nearby
	- Breeze - feels a breeze from a pit nearby
	- Glitter -  sees gold
	- None - senses nothing
	- These are all places in a list
	- ![](<../Photos/Pasted image 20251016174609.png>)
	- 
- #### Actions the agent can take
	- - `Turn(Right)`, `Turn(Left)` - rotate
	- `Forward` - move ahead
	- `Shoot` - fire arrow
	- `Grab` - pick up gold
	- `Climb` - exit the cave
- The agent program executes the query
	- ![](<../Photos/Pasted image 20251016174639.png>)
	- The agent asks what is the best action to take and this could return {a/Grab}
- The raw percept data implies certain facts which are here
	- ![](<../Photos/Pasted image 20251016174913.png>)
	- Basically saying if I feel a breeze at square s at time t then that is the case
- Also in propositional logic we would need rules for each copy but we can use rules that work for all times at one
	- ![](<../Photos/Pasted image 20251016175239.png>)
- #### Dealing with locations
	- The agents needs to track where things are not just when and so instead of having predicates for each square like one one for pits in square [1,2] another for square [2,3] we can use one predicate with coords as arguments
		- ![](<../Photos/Pasted image 20251016175533.png>)
- #### Naming
	- We could name each pit but its not needed we can just use the unary predicate Pit for squares containing pits
	- Theres one Wumpus its an unary predicate so if the square has the wumpus returns true
	- Agents location changes over time so we write  At(Agent, s, t) to mean the agent is at sqyare s at time t
	- We fix the wumpus to one location like this ∀t At(Wumpus, [1,3], t)
	- We say that objects can only be at one location at a time
		- ![](<../Photos/Pasted image 20251016180044.png>)
	- The agent can infer things using this property
		- ![](<../Photos/Pasted image 20251016180122.png>)
	- It makes a point that we need one sucessor state axiom for each predicate rather than a different copy for each time step 

### 8.4 Knowledge Engineering in First-Order Logic
- This is the process of building a knowledge base than an AI system can use to reason and solve problems
- #### What is it?
	- It is the process where someone (a knowledge engineer) figures out what knowledge and AI system needs and puts it into formal logical representation.
	- So like interviewing an expert and translating their expertise into rules a computer can use
- #### The knowledge engineering process 7 steps
	- #### Step 1
		- Identify the questions that the knowledge base will support and the kinds of facts that will be available for each specific problem instance so
			- Does the wumpus knowledge base need to be able to choose actions or is it required to only answer questions about the contents of environment
			- Will the sensor facts include the current location?
			- The task will determine what knowledge must be represented in order to connect problem instances to answers
	- #### Step 2
		- Assemble the relevant knowledge: the knowledge engineer may already be an expert in the domain or might need to work with real experts to extract what they know this is called knowledge acquisition. This stage we dont want to represent it formally just understand the scope of the knowledge base
	- #### Step 3
		- Decide on a vocab of predicates functions and constants
			- We decide should concepts be represented as objects or predicates
			- For example should a circuit component be a function or a predicate 
			- Should the wumpus location depend on time
			- Once these choices are made you have a vocab or ontology of naming and organizing things in the domain. This ontology determines what kind of things exist but does not yet determine their specific properties and relationships
	- #### Step 4
		- We encode all General knowledge
		- So we write down all the axioms for all the vocabulary terms
			- For example you may need several axioms to explain what a battery is, what a resistor does, or how voltage relates to current. This will reveal any gaps in the ontology from step 3 
	- #### Step 5
		- Encode problem instance- if the ontology is well thought out this is simple
		- We write simple atomic sentences about instances of concepts
			- FOr example a digital alert system with temperature sensors the specific problem instance might include data like current temperature readings and sensor positions
	- #### Step 6
		- Pose queries and get answers
		- You can now ask questions and the inference procedure operates on the axioms and problem specific facts to derive answers.
		- SO you avoid writing application specific solution algorithms. The general inference rules do the work
	- #### Step 7
		- Test whether the answers to queries are correct.
		- More precisely, the answers will be correct **for the knowledge base as written**, assuming the inference procedure is sound. But they may not be what the user expects
			- Things could go wrong like
				- - Missing axioms (the knowledge base is incomplete)
				- Axioms that are too weak (they don't capture all the necessary constraints)
				- You can easily identify problems by noticing where the chain of reasoning stops unexpectedly
- #### Big example in Textbook which can be referred to when needed
	- #### The electronics circuit domain
		- We want to create a logical system tat can reason about digital circuits
			- ![](<../Photos/Pasted image 20251016183201.png>)
			- This is a one bit full adder so adds two binary digits plus a carry bit
	- #### Step 1
		- What do we want to answer about circuits?
		**Functionality questions:**
			- Does this circuit actually add properly?
			- If all inputs are high (1), what comes out of gate A₂?
		**Structure questions:**
		- What gates are connected to the first input terminal?
		- Does the circuit contain feedback loops?
		**What we're NOT asking:** Questions about timing delays, physical area, power consumption, or cost. Each of those would require additional knowledge
	- #### Step 2
	
		What do we know about digital circuits?
		**Key facts:**
		
		- Circuits are made of **wires** and **gates**
		- Signals flow along wires to gate input terminals
		- Each gate produces a signal on its output terminal
		- There are four gate types: AND, OR, XOR (two inputs each), and NOT (one input)
		- All gates have one output terminal
		- Circuits themselves have input and output terminals
		
		**Important decision:** For reasoning about functionality and connectivity, we don't need to talk about the physical wires themselves, their paths, or where they join together. All that matters are the **connections between terminals**.
		
		**What we're ignoring:** Size, shape, color, cost of components—these don't affect whether the circuit works correctly

#### Step 3 - Concepts into logical terms

**Constants:**

- Gate names: X₁, X₂, A₁, A₂, O₁
- Gate types: AND, OR, XOR, NOT
- Signal values: 1, 0
- Circuit name: C₁

**Predicates:**

- Gate(x) - x is a gate
- Circuit(c) - c is a circuit
- Terminal(t) - t is a terminal
- Arity(c, i, j) - circuit c has i inputs and j outputs
- Connected(t₁, t₂) - terminals t₁ and t₂ are connected

**Functions:**

- Type(g) - returns the type of gate g
- In(n, c) - returns the nth input terminal of c
- Out(n, c) - returns the nth output terminal of c
- Signal(t) - returns the signal value (1 or 0) at terminal t

#### Step 4 - Encode general knowledge of the domain
- ![](<../Photos/Pasted image 20251016183526.png>)

#### Step 5
- ![](<../Photos/Pasted image 20251016183555.png>)

#### Step 6
- ![](<../Photos/Pasted image 20251016183614.png>)

#### Step 7
- ![](<../Photos/Pasted image 20251016183632.png>)

## 9.1 Propositional Vs First Order Inference
- We explain how to convert first order logic into propositional logic to make inference easier
- The main idea is that first order logic has universal quantifers so (for all x) which make inference complicated. One way to simplify is to eliminate these quantifers by converting everything to propositional logic 
- #### The conversion Process: Substitution
	- ![](<../Photos/Pasted image 20251016211445.png>)
		- So for all x such that if x is king and greed then is evil
		- From this we can infer any of these things
			- ![](<../Photos/Pasted image 20251016211604.png>)
			- All we did is substitute a value in
- #### Universal Instantiation
	- This is the formal rule that allows us to do the substitution
	- The rule says: You can infer any sentence obtained by substituting a ground term (a term without variables) for a universally quantified variable
	- Formally this is presented as
		- ![](<../Photos/Pasted image 20251016211756.png>)
		- You can read this as for any variable v and ground term g, you can substitute g for v in a sentence alpha
		- Example would be {x/John} means "substitute John for x"
- #### Existential Instantiation
	- This handles with existential quantifiers
	- The rule is existential instantiation replaces an existentially quantified variable with a new constant symbol called Skolem constant. This symbol must not appear anywhere else in the knowledge base
	- ![](<../Photos/Pasted image 20251016212147.png>)
	- k is the new symbol replacing v
	- ![](<../Photos/Pasted image 20251016212224.png>)
	- Here C1 is the skolem constant which means some object in the knowledge base that satisfies the condition and we will just give that object a name 
	- Notice how the quantifier is gone
	- #### Important point
		- C1 must not already belong to another object
	- #### Main difference between the two
		- Universal Instantiation can be applied many times to the same axiom to produce many different consequences. You can substitute john richard many times
		- While with existential this should only be applied once

### 9.1.1 Reduction to propositional inference
- We then show how to convert any first order knowledge base into propositional
- ![](<../Photos/Pasted image 20251016212902.png>)
- The only objects here are John and Richard. We apply UI to the first sentence using all possible substitutions and get
- ![](<../Photos/Pasted image 20251016213011.png>)
- Then we replace any ground atomic sentences like King(John) with proposition symbols like JohnIsKing
- Apply any of the propsoitional algorithms like truth tables to obtain conclusions like JohnIsEvil or Not(JohnIsKing)
- #### One problem
	- When the knowledge base includes a function symbol the set of possible ground term substitutions is infinite
	- ![](<../Photos/Pasted image 20251016213307.png>)
- #### Famous theorem
	- If a sentence is entailed by the original first-order knowledge base, then there is a proof involving just a **finite subset** of the propositionalized knowledge base.
- #### Completeness Vs Decidability
	- This sketches an approach to first-order inference via propositionalization that is **complete** meaning any entailed sentence can be proved.
- ### TLDR
	- - We can build a program that will eventually confirm when something IS provable
	- But we can never build a program that will tell us definitively when something is NOT provable—it might just be taking a really long time
	-  This is why first-order logic is **semidecidable**: we can confirm truths, but we can't always confirm falsehoods


#### 9.2 Unification and First-Order Inference
- #### The problem with Propositionalization
	- The propositionalization approach generates many unnecessary instantiations of universally quantified sentences
	- Example: We want to use the rule {x/John} to solve the query Evil(x) as follows
		- Given the rule that greedy kings are evil, find some x such that x is a King and x is greedy, and then infer that x is evil.
		- The issue is that we would need to apply many substitutions to the knowledge base (like {x/Richard}, {x/Father(John)}, etc.), but most are useless.
	- ### New way Generalized Modus Ponens
		- This is a single inference rule that lets us reason with first order logic to find the right substitution straight way
		- #### If this is actually useful
			- ![](<../Photos/Pasted image 20251016220056.png>)
			- The key point is it only makes the substitutions required

#### 9.2.1 Unification
- This is the process for finding substitutions that make different logical expressions look identical
- The Unify Algorithm takes two sentences and returns a unifier (a substitution theta) if one exists
- ![](<../Photos/Pasted image 20251016220419.png>)
- The translation is that Unification finds a substitution theta that, when applied to both p and q makes them the same
- #### Some simple examples of this
	- Lets see some examples of how UNIFY should behave with the query "is there anyone who john knows?"
	- We try to unify with Knows(John, x)
		- UNIFY(Knows(John, x), Knows(John, Jane)) = {x/Jane}
		- **Explanation:** To make Knows(John, x) match Knows(John, Jane), we need x = Jane
		- #### Example 2
			- UNIFY(Knows(John, x), Knows(y, Bill)) = {x/Bill, y/John}
			- **Explanation:** To match these:
				- x must be Bill (to match the second argument)
				- y must be John (to match the first argument)
		- ### **Example 3:**

			UNIFY(Knows(John, x), Knows(y, Mother(y))) = {y/John, x/Mother(John)}
			**Explanation:**
			- y must be John (to match the first argument)
			- x must be Mother(John) (to match the second argument after substituting y
		- #### Example 4
			- UNIFY(Knows(John, x), Knows(x, Elizabeth)) = failure

				**Explanation:** This FAILS because x cannot be two different values at once. If we tried:
				- x = John (to match the first argument with the second)
				- x = Elizabeth (to match the second argument with the first)
		- #### To avoid the error in 4
			- We get this error because both sentences use the same variable name x which creates a clash
			- The solution is we should rename x in one of the sentences to avoid name clashes this is called standardizing apart so renaming one of the x to x17
	- #### Clarification about Multiple Unifiers
		- So UNIFY should return a substitution that makes the two arguments look the same but there could be more than one such unifier
		- UNIFY(Knows(John, x), Knows(y, z))
			- 1. {y/John, x/z} - This says "y is John, and x equals whatever z is"
			1. {y/John, x/John, z/John} - This says "everyone is John"
			2. Both of these work and make these expressions identical
			3. However we always want the most general unifier which places the fewest restrictions
	- #### Most General Unifier
		- Basically what we explained above but the MGU is the unifier with the fewest restrictions
	- #### Algorithm for MGU - If its useful here it is
		- ![](<../Photos/Pasted image 20251016222821.png>)


#### 9.2.2 Storage and retrieval
- The TELL, ASK and ASKVARS functions are used to inform and interrogate a knowledge base. The primitive STORE and FETCH functions work underneath:
	- STORE: Stores a sentence into the knowledge base
	- FETCH - Returns all unifiers such that the query q unifies with some sentence in the knowledge base
		- #### Example case you are confused
			- ![](<../Photos/Pasted image 20251016223420.png>)
	- The problem: FInding all facts that unify Knows(John, x) where x is an unbound variable
		- #### Solutions
			- We can keep all facts in one long list and unify each query against every element of the list while this is inefficient it still works
			- #### Method 2
				- ![](<../Photos/Pasted image 20251016223548.png>)
			- #### Method 3: Predicate Indexing
				- A simple scheme called predicate indexing puts all the
				- Knows facts in one bucket and all the Brother facts in another. The buckets can be stored in a hash table for efficient access.
				- This is useful when there are many symbols but only a few clauses for each symbol but when then there are many its not
			- #### Method 4: Subsumption Lattice
				- ![](<../Photos/Pasted image 20251016224040.png>)
			- #### Method 4 explained more
				- ![](<../Photos/Pasted image 20251016224128.png>)
			- Understanding it
				- The child of any node is obtained from its parent by a single substitution
				- The highest common descendent of any two nodes is the result of applying their most general unifer
					- ![](<../Photos/Pasted image 20251016224245.png>)
			- #### Storage Tradeoffs
				- **For a predicate with a small number of arguments:**
					- It's a good tradeoff to create an index for every point in the subsumption lattice
					- This requires a little more work at storage time, but speeds up retrieval time
				- **For a predicate with n arguments:**
					- The lattice contains O(2ⁿ) nodes
					- If function symbols are allowed, the number of nodes is **exponential** in the size of the terms in the sentence to be stored
					- This can lead to a huge number of indices
			- #### Policy Choices
				- ![](<../Photos/Pasted image 20251016224719.png>)

### Resolution
- #### What is it?
	- Resolution is the inference rule that allows you to derive new information by combining two clauses that contradict each other on one literal
	- It works by finding complementary literaly like P and not P and cancelling them out 
	- In first order logic we use Unification to find the substitutution that makes the literals match
		- However we need CNF for this
- #### CNF for first order logic
	- (clauses linked by OR) and (clauses linked by OR)
	- Every sentence in first order logic can be inferentially converted into CNF sentence
- #### An example of needed CNF to make new clauses
	- ![](<../Photos/Pasted image 20251017093428.png>)
- #### The conversion Procedure
	- This procedure for conversion is similar to propositional but the only difference is we need to eliminate existential quantifiers
	- ![](<../Photos/Pasted image 20251017093550.png>)
	- For all x such that, if for all y such that if y is an animal then x loves y then there exists a y who loves x
		- Which reads everyone who loves all animals is loved by someone
	- #### Step 1 Eliminate Implications
		- ![](<../Photos/Pasted image 20251017094104.png>)
	- #### Step 2 Move the not inwards
		- ![](<../Photos/Pasted image 20251017094211.png>)
		- This makes it 
			- ![](<../Photos/Pasted image 20251017094245.png>)
			- The premise of the implication has become an existential quantifer and now reads. Either there is some animal that x does not love or someone loves x
	- #### Step 3 - standardize variables
		- For quantifiers that use the same variable twice change the name of one to avoid confusion later
			- ![](<../Photos/Pasted image 20251017094652.png>)
	- #### Step 4 - Skolemization
		- This is the process of removing existential qunatifers by elimination
			- If you look at my notes existential instantiation is referenced where we translate ∃x P(x) into P(A), where A is a new constant. 
			- However this cannot be done because it does not match the pattern there exists a: only parts of it match this
			- #### Deep dive into this step
				- In simple cases we can get rid of the existential by replacing the existential variable with a constant name
					- ![](<../Photos/Pasted image 20251017095629.png>)
					- Here john is just a made up name for whoever
					- #### Nested quantifiers
						- When we have For all x: there exists y: Loves(x, y)
							- So everyone loves someone if we were to just replace the y with some name like john1
							- We get Everyone loves john1 - **If we try:** For all x: Loves(x, John₁)
							- This is wrong as the original does not say everyone loves the same person
						- #### What is the solution?
							- Skolem functions
								- The someone what x loves DEPENDS on who x is
									- if x = alice maybe y is Bob
									- if x = charlie maybe y is Diana
									- And so the y is different for every x
									- Instead of a constant we use a function that depends on x
									- **Result:** For all x: Loves(x, F(x))
										- Each person can love a different person as Fx will spit out someone different
					- #### Back to the text example
						- Currently we have ![](<../Photos/Pasted image 20251017100111.png>)
						- Which means for every person x either theres some animal y that x does not love OR there is some person z who loves x
						- Now if we just blindly replace 
							- ![](<../Photos/Pasted image 20251017100240.png>)
							- For everyone x either x does not love a particular animal A (I think they forgot to replace the y with A)
							- OR the same specifc person loves x
						- The point is the meaning changes and so we use a skolem function
						- ![](<../Photos/Pasted image 20251017100615.png>)
						- The skolem term should always be a function of all those univerally quantified variables in this case x
				- #### Step 5 - Drop the Universal quantifers
					- ![](<../Photos/Pasted image 20251017100814.png>)
				- #### Step 6 Distribute OR over AND
					- ![](<../Photos/Pasted image 20251017100933.png>)
					- Bear in minf F(x) refers to the potential animal where G(x) refers to someone who might love x
- #### 9.5.2 The resolution inference rule
	- ![](<../Photos/Pasted image 20251017101312.png>)
	- Two clauses which are assumed to be standardized apart so that they share no variables can be resolved if the contain complementary literals
	- #### Breaking down the rule
		- You have two clauses a disjunction of literals
		- Find a literal li in the first clause and a literal mj in the second
		- First order literals are complementary if one unifies with the negation of the other
		- Find the unifier theta that makes li match ¬mj
		- Apply that unifier to both clauses and remove the complementary literals
		- Whats left is the resolvant
	- #### Examples from text
		- ![](<../Photos/Pasted image 20251017101633.png>)
		- These are complementary because one is the negation of the other
		- We need to unify them so u must g(x) and v must be x 
		- Apply θ = {u/G(x), v/x} to both clauses and remove Loves(G(x), x) and ¬Loves(u, v):
		- The result is [Animal(F(x)) OR ¬Kills(G(x), x)]
	- This rule is called binary resolution because it resolves exactly two literals but it does not yield to a complete inference procedure
	- Full resolution resolves a subset of literals in each clause that are unifiable
	- #### Factoring
		- The removal of redundant literals
		- In first order logic factoring reduces two literals to one if they are unifiable and the unifer must be applied to the entire clause
		- The combination of binary resolution and factoring is complete
- #### 9.5.3 Example proofs from Text if its important
	- Here the resolution proof is a methof for proving that a goal clause follows from a knowledge base by deriving a contradiciton
	- The setup is this
		- The knowledge base contains facts about a crime scenario:
		- American(West)
		- Owns(Nono, M₁)
		- Missile(M₁)
		Along with general rules about when someone is hostile or a criminal (shown in CNF clauses at the top).
	- #### Goal
		- The system tries to prove that **¬Criminal(West)** is unsatisfiable so its impossible for WEST not to be a criminal given the facts so proving he is one
		- ![](<../Photos/Pasted image 20251017102747.png>)
		- ![](<../Photos/Pasted image 20251017102846.png>)
		- If its important refer to this
- #### Second example
	- ![](<../Photos/Pasted image 20251017103048.png>)
	- Again if its important we can refer back to this ![](<../Photos/Pasted image 20251017103113.png>)

#### 9.5.4 Completeness of resolution
- We explain why resolution is a complete proof method meaning if something is logically true resolution will always be able to prove it
- #### Core claim
	- Resolution is refutation complete. If a set of sentences is unsatisfiable to (so logically contradictory) resolution will always find that contradiciton and derive an empty clause
	- ![](<../Photos/Pasted image 20251017103548.png>)
	- This proves that resolution is sound and complete for first order logic
		- Sound: If resolution derives something its true
		- COmplete: If something is true resolution can derive it
- #### The rest of this chapter
	- Looking at the learning summaries of this week I have concluded that the rest of this chapter does not add or benefit anything to this week
		- Skipped Godels Incompleteness theorem
		- 9.5.5 - equality
		- 9.5.6 - Resolution strategies
		- Practical uses of resolution theorem provers




