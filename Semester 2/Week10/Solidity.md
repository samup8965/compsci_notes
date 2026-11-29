- Solidity us described as a language for writing smart contracts that live on a network
	- - **Network Identity:** Unlike traditional objects that live in a computer's local memory, smart contracts exist on a network and are identified by a **network address**.
    
	- **State and Logic:** Similar to OOP objects, contracts maintain a **state** (data) and have associated **code** (behavior).
	    
	- **Message-Based Interaction:** Objects interact primarily by sending and receiving messages.
	    
	- **Autonomous Execution:** Once deployed, these contracts run autonomously on a distributed network of other people's computers.

- ![](<../Photos/Pasted image 20260505150844.png>)

- #### Message handler Perspective
	- **The Constructor:** This is a specialized, one-time message handler. It can only be called once, when the object is first created typically by the owner of the object.
	- **Functions:** These are handlers that wait for messages from the outside world requesting specific logic to be executed.
	- ![](<../Photos/Pasted image 20260505151454.png>)
- ![](<../Photos/Pasted image 20260505151543.png>)
- A `pragma solidity` line is added to the top of the file to specify which compiler version should be used.
- The `view` keyword is added to `getCount`, which explicitly signals that the function reads the state without modifying it.
- **The Compiler**: Users navigate to the "two arrows" icon to compile the code and ensure there are no errors.
- **The Deployment Menu**: Clicking the "gem" icon opens the deployment interface.
- **Initializing the Contract**: Because the constructor requires an argument (`uint start`), a value (e.g., 10) must be entered into the field next to the orange **Deploy** button.
- 





- ![](<../Photos/Pasted image 20260505151704.png>)
- **Execution**: Clicking **Deploy** triggers the constructor and creates the contract instance on the simulated network.


- ![](<../Photos/Pasted image 20260505152405.png>)
- 1. Identity of Message Senders
	- Unlike a standard procedure call that simply transfers control within a local program, a message in a smart contract is an external request sent by an identifiable entity.
	- **Significance**: Knowing "who" sent the message is vital for security and managing concurrency within the network.
	- **Distinction**: In typical programming, the identity of the caller is often secondary to the execution of the logic, whereas in a contract, it defines permissions and ownership.
- 2. Indivisible Actions
	- The language must represent the concept of an action that cannot be interrupted by other concurrent activities on the network.
		- **Purpose**: This ensures that transactions are processed atomically, meaning the logic either completes fully or fails entirely without being left in a partial state due to network interference.
- Cost of running
	- Because smart contracts run on hardware owned by others, the cost of compute resources must be explicitly handled.
		- **Traditional vs. Blockchain**: In ordinary languages, it is assumed the user already owns or has paid for the hardware. In Solidity, the language must account for payments required to enable autonomous deployment and execution on the network.
- ![](<../Photos/Pasted image 20260505153855.png>)
- In Solidity, specific global variables are used to manage the identity and financial state of these autonomous network agents. While some concepts overlap with traditional Object-Oriented Programming (OOP), others are unique to the decentralized environment.
	- #### This Variable
		- Similar to many OOP languages, Solidity uses a `this` variable to refer to the current contract instance.
		- **Identity and Balance**: Because a contract exists as a network entity with its own account, `this` can be used to check its financial status.
		- - **Checking Balance**: You can access the contract's current funds by using the syntax `address(this).balance`.
		- **Autonomous Agent**: This "pocket money" allows the contract to operate as an autonomous agent that can pay for its own computation or services provided by other contracts.
	- #### msg variable
		- A major departure from traditional programming is the `msg` variable, which contains metadata about the incoming message.
		- **Message vs. Method Call**: In Solidity, a function call is viewed as an incoming message rather than a simple local procedure call.
		- - **Identity via `msg.sender`**: This property specifically identifies the network address of the entity (either a person or another contract) that sent the current message.
    
- **Security and Context**: Capturing the sender's identity is essential for determining who triggered an action and managing concurrency within the network.


- ![](<../Photos/Pasted image 20260505154554.png>)
- ### Implementing Ownership

To restrict who can interact with certain parts of a contract, an `address` variable is used to track the "owner":

- **Initialization**: In the `constructor`, the owner is set using `owner = msg.sender`. This ensures the person or entity deploying the contract is recorded as its owner.
    
- **Identity Checks**: Every time a message handler (function) is triggered, the contract can check `msg.sender` against the stored `owner` address to verify identity.


- 
- ![](<../Photos/Pasted image 20260506104200.png>)
- ### Understanding Revert and Atomicity

A key feature of smart contracts is that functions act as **indivisible (atomic) operations**. This means that if a function fails or is manually stopped, all changes made during that function call are undone.

- **The `revert` Command**: If a condition is not met (e.g., a non-owner tries to call `increment`), the `revert()` command stops execution.
    
- **State Restoration**: Even if the code has already changed a variable—like incrementing a counter—a subsequent `revert` will roll that variable back to its original state before the function was called.
    
- **Example**: In the demonstration, a non-owner calling `increment` resulted in a "red cross" error in Remix. Despite the code attempting to add to the count, a call to `getCount` showed the value remained unchanged because the transaction was reverted.


- ![](<../Photos/Pasted image 20260506104330.png>)
- ### The `require` Keyword

While an `if` statement followed by a `revert` works, Solidity provides a more idiomatic built-in keyword:

- **`require(condition)`**: This checks a boolean condition first. If the condition is false, the transaction is immediately reverted.
    
- **Best Practice**: Placing `require(msg.sender == owner)` at the very beginning of a function is the standard way to handle access control, as it is clearer for other developers to read and understand.

## Paying for Resources
- ![](<../Photos/Pasted image 20260506104737.png>)
- In addition to identity, the `msg` variable explicitly represents the **cost of running** through two distinct properties:
- ### 1. `msg.gas`

This property represents the payment required for the **computation** itself.

- **Purpose**: It covers the cost of processing the message.
    
- **Mechanism**: When a message is sent, a quantity of gas is provided, which is then "used up" as the contract executes the corresponding message handler.
- ### 2. `msg.value`

This property represents a payment for the **service** represented by the message, which exists beyond the basic computational price.

- **Purpose**: It allows the sender to include actual currency to pay for a specific service requested from the contract.


- ![](<../Photos/Pasted image 20260506105034.png>)
- ### Implementing Paid Actions

Instead of restricting access based on identity, you can open a function to anyone provided they pay a specific fee.

- **Currency Units**: Since Solidity is used for the Ethereum blockchain, the most common unit of currency is **Wei**.
    
- **The `require` Condition**: To enforce payment, the contract uses a requirement such as `require(msg.value > 7 wei);`. If a user sends 7 Wei or less, the transaction will fail.
- **The `payable` Keyword**: A critical step is adding the `payable` modifier to the function signature. Without this keyword, the contract cannot receive currency, and the compiler will prevent the use of `msg.value` features.

### Transaction Workflow in Remix

The instructor walks through the lifecycle of this paid transaction:

1. **Deployment**: The contract is deployed with an initial count (e.g., zero).
    
2. **Failed Execution**: Calling `increment` without sending funds results in a failed transaction because the requirement of sending more than 7 Wei was not met.
    
3. **Successful Execution**: By entering a value (e.g., 8 Wei) in the Remix "Value" field before clicking `increment`, the transaction succeeds, and the state of the contract is updated.

![](<../Photos/Pasted image 20260506105317.png>)


- ![](<../Photos/Pasted image 20260506105535.png>)

### The Gas Mechanism

In Solidity, every instruction executed by a smart contract has an associated cost in gas. This is built directly into the language's execution model.

- **Instruction Costs**: Every operation performed by the code automatically consumes a specific amount of gas.
    
- **Gas Limit**: The "Gas Limit" field in Remix (commonly set to **300,000**) defines the maximum amount of computation the sender is willing to pay for in a single transaction.
    
- **Autonomous Protection**: This system prevents contracts from running infinite loops that could crash the network, as the execution will eventually hit the limit and stop.

### The "Waste" Function Experiment

The instructor creates a "silly" example to demonstrate what happens when a contract runs out of resources:

1. **The Code**: A `for` loop is designed to run 300,000 times, performing a simple task like flipping a boolean flag (`flag = !flag`).
    
2. **The Failure**: When triggered with the standard gas limit, the function waits for a long time before returning an "out of gas" error.
    
3. **The Result**: Because message processing is an **atomic operation**, even if the loop had completed 299,000 iterations before failing, the entire transaction would be **reverted**, and no state changes would be saved.
    
4. **Successful Execution**: By reducing the loop count (e.g., to 100), the computation fits within the provided gas budget and the transaction succeeds with a green checkmark.


#### Solidity: Sending messages
- ![](<../Photos/Pasted image 20260506110514.png>)
- ![](<../Photos/Pasted image 20260506110626.png>)
- ![](<../Photos/Pasted image 20260506110651.png>)
- ## Inter-Contract Communication

Sending a message to a remote contract in Solidity follows a syntax similar to method calls in object-oriented programming.

- **Syntax**: To call a function on a remote contract, you use the name of the remote contract instance, followed by a dot, and then the function name (e.g., `other.toggle()`).
- **Defining Remote Types**: Rather than using a generic `address` type, it is better programming style to explicitly declare the variable using the contract's name (e.g., `B other`). This informs the Solidity compiler about the contract's type, avoiding the need for explicit casts.
- **Linking Instances**: The most straightforward way for one contract to find another is by passing the remote contract’s instance (address) into its constructor during deployment.


- - **Deploy B First**: Because Contract A’s constructor requires the address of an instance of B, Contract B must be deployed first.
    
- **Capture Address**: Once B is deployed, its network address is copied using the copy icon in the Remix interface.
    
- **Deploy A**: The address of B is pasted into the constructor argument field for Contract A before hitting deploy.
- - **Setup**: Contract A starts with `flag1 = false` and `flag2 = false`. Contract B starts with `flag3 = true`.
    
- **The `dostuff` Call**:
    
    1. Toggles `flag1` in Contract A (becoming **true**).
        
    2. Calls `other.toggle()` on Contract B, which negates `flag3` (becoming **false**) and returns that value.
        
    3. Checks if the returned value (false) matches the new `flag1` (true). Since they do not match, `flag2` remains unchanged.
        
- **Final Verification**: After execution, the instructor verifies that `flag1` is true, `flag3` is false, and `flag2` remains false, confirming the remote call was successful.


- ![](<../Photos/Pasted image 20260506111137.png>)
- ![](<../Photos/Pasted image 20260506111300.png>)
- When calling a function on a remote contract that requires payment, you must use a specific syntax to attach currency to the message.

- **Syntax Structure**: The value is specified immediately after the function name using the `.value()` modifier, followed by the actual function arguments in parentheses: `remoteContract.functionName.value(amount)(arguments)`.
    
- **Version Creation**: The `.value` syntax essentially creates a special temporary version of the function that includes the value transfer as part of the call.
    
- **Prerequisite**: The recipient function (e.g., `toggle` in Contract B) must be marked with the `payable` keyword to accept the incoming currency.
- A frequent mistake occurs when developers forget the second set of parentheses at the end of a call using `.value`.

- **The Cause**: In the example `bool t = other.toggle.value(7 wei);`, the expression `other.toggle.value(7 wei)` evaluates to a **function type** rather than the result of the function.
    
- **The Error**: This leads to a compiler error stating that a "function type" is not implicitly convertible to the expected return type (such as a `bool`).
    
- **The Fix**: You must include the final parentheses—`other.toggle.value(7 wei)()`—to actually execute the function and retrieve its return value.