- #### Sequential vs Multi Processing, Concurrent, Parallel And Distributed Computing
	- ![](<../Photos/Pasted image 20260226151919.png>)
	- **Sequential vs. Multiprocessing:** * Observe the unique properties of both.
		- Learn to distinguish between them.
		- Understand the specific advantages of one over the other.
	- **Key Concepts to be Defined:**
		- **Concurrent Computing:** Overlapping tasks.
		- **Parallel Computing:** Simultaneous execution.
		- **Distributed Computing:** Computing across multiple networked machines.
	- **Hardware & Exploitation:**
		- Examine different **machine architectures**.
		- Understand how these architectures enable the "exploitation" (efficient use) of the computing types listed above.
	- ![](<../Photos/Pasted image 20260226152029.png>)
	- A machine provides computing and storage resources
		- **Computing Resources:** Represented by the **CPU**.
		- **Storage Resources:** The available space in the **Primary Memory**.
	- Role of OS
		- The OS acts as the manager. It decides:
		- How much **CPU power** a process gets.
		- How much **storage space** a process is allowed to use.
		- The functions used to **read and write** data to and from memory.
	- **Data and Memory**
		- **Access:** Programs write and access data objects in the memory.
		- **Addresses:** Every data object has a specific "address" that determines its location in memory.

	- ![](<../Photos/Pasted image 20260226152431.png>)
	- **Definition:** A process is an **active instance** of a computer program that is currently executing.
	- **The OS as a Manager:** Because computing and storage resources are **scarce** (limited), the Operating System (OS) must manage them efficiently.
	- #### How the OS manages a Process
		- **Identification:** The OS gives every new process a **Unique Identifier** (often called a PID) to keep track of it.
		- **Computing Control:** The OS dictates when and how much of the CPU's power a process can use.
		- **Storage Control (Address Space):** The OS assigns each process its own **exclusive address space** in memory.
			- _Why this matters:_ By giving a process its own "private" area, the OS ensures that one process doesn't accidentally (or maliciously) overwrite the data of another.
		- Nature of execution
			-  **Sequence of Steps:** Because of the exclusive address space, we can view a process as a **sequence of individual actions** or steps performed in a specific order.
	- ![](<../Photos/Pasted image 20260226152747.png>)
	- In this specific example, a function named `foobar` is being executed as a process.
	- The `foobar` function performs manipulations on two specific locations within its own address space: the locations associated with the variables `x` and `y`.
	- It is assumed that the expected outputs from the execution of `foobar` are `x = 2` and `y = 3`
	- The Operating System (OS) is responsible for ensuring that no other process can interfere with these variables, granting exclusive access to variables `x` and `y` only to the `foobar` process at a given time.
	- The order of execution for the statements within the `foobar` function is fixed as shown in the figure, meaning that variable `y` is initialized only after variable `x` has been initialized.
	- ![](<../Photos/Pasted image 20260226153048.png>)
	- While executing steps one-after-the-other works for simple tasks, it becomes inefficient under certain conditions:
		- **Complex Statements:** If a task is more than just a simple sum, a linear sequence may be too slow.
		- **Time-Consuming Function Calls:** In the updated `foobar` example, `x` and `y` are initialized by functions `foo` and `bar`. If these functions take a long time to finish, the entire process stalls.
		- **Peripheral Bottlenecks:** A processor might have to wait idle if a function is busy using a slow local peripheral (like a printer or disk drive).
		- **Dependency Issues:** The system must decide if it is truly necessary for the process to wait for `x` to finish before starting `y`, especially if they are independent.
	- #### Transition to Concurrency
		- Can we run independent statements concurrently?
		- This is especially important when:
			- **Multiple Sources are Involved:** For example, if one function retrieves data from Amazon and another from Google, waiting for them sequentially is a waste of resources.
			- **External Dependencies:** Other processes in the system may be "blocked," waiting for `foobar` to finish so they can use the final values of `x` and `y`.
	- ![](<../Photos/Pasted image 20260226153443.png>)
	- The speaker identifies three specific scenarios where the standard one-after-the-other approach fails:
		- ### **1. High Computational Demand**
			- If functions `foo` and `bar` require massive amounts of CPU power, a single machine might struggle to keep up.
			- **The Solution:** Split them into different processes to run **concurrently** (overlapping) or, even better, in **parallel** (simultaneously on different processors).
		- ### **2. Proprietary or Remote Services**

			- In some cases, the code for `foo` or `bar` isn't even on your computer. They might be "proprietary services" hosted on remote servers (like an API or a cloud service).
			- **The Constraint:** You cannot have a local copy of the code.
			- **The Solution:** You are forced into **parallel/distributed execution** across different machines because the work _must_ happen elsewhere.
		- ### **3. Resource Availability**

			If a local machine doesn't have the specific hardware or data needed for a function, it has no choice but to offload that task. 
	- Sequential isolated processing is simple but bounded and limiting
	- ![](<../Photos/Pasted image 20260226154152.png>)
	- By running multiple steps of a single process simultaneously, the total time to finish a job is slashed.
		- - **Sequential:** Step A (5s) + Step B (5s) = 10 seconds.
		- **Non-Sequential:** Step A and B run together = 5 seconds.
	- ## **2. Efficient Resource Utilization (Context Switching)**

		The Operating System can switch between processes to ensure the CPU never sits idle.

	- If **Process P** is "blocked" (waiting for a slow disk or a user to type something), the OS swaps it out and lets **Process P′** (P-prime) use the CPU.
    
	- This means more processes are completed in a shorter window of time.
	- ## **. Increased Responsiveness (User Experience)**

	- This is the most visible benefit for a user. Non-sequential processing allows a machine to handle background tasks without "freezing" the interface.

	- **Multi-tasking Examples:**
	    - Printing a massive document while you continue to type in a separate window.
	        
	    - Downloading a large file while you browse other websites.
	        
	    - A web browser loading a page's images in the background while still allowing you to click links.
	- Non-sequential processing doesn't just make the computer "faster" at math; it makes the computer **smarter** at juggling tasks so that the user is never stuck waiting for one slow operation to finish.

- ### Video 2
	- ![](<../Photos/Pasted image 20260226170131.png>)
	- In this part of the lecture, the speaker is defining **Multiprocessing** and explaining how it functions across different types of hardware. 
	- The key takeaway is that you don't necessarily need multiple physical "chips" to achieve multiprocessing; modern design allows it within a single unit.

		## **Defining Multiprocessing**
		
		- **Core Concept:** Using multiple processing units to handle tasks.
		    
		- **The Goal:** To allow different processes to run, each residing in its own **exclusive address space** to ensure they don't interfere with one another
	- #### Hardware implementation
		- ### **1. Single-Processor Machines (The "Multicore" Approach)**
			Even if a computer has only one physical CPU chip, it can perform multiprocessing if that chip is **multicore**.
			
			- **How it works:** A single processor contains multiple "cores" (mini-processors).
			    
			- **The Result:** The Operating System can assign Process A to Core 1 and Process B to Core 2. This allows for **true simultaneous execution** on a single piece of hardware.
		- 2. Multiprocessor Machines
			- These are machines that contain two or more separate physical CPU chips.

			- **The Result:** Like the multicore setup, this allows multiple processes to run at the exact same time, but across different physical components.
		- 3. The role of the Operating System
			- Regardless of the hardware, the **OS remains the conductor**. It:

			- Controls how these multiple processors/cores share system resources.
			    
			- Ensures each process stays within its assigned memory (address space).

- ![](<../Photos/Pasted image 20260226171230.png>)
- ## **Defining Multitasking**

- While people often use the terms interchangeably, the speaker argues they represent different concepts.
- **The Core Concept:** Multitasking is about having more than one process **underway** at the same time, but not necessarily executing at the exact same instant.
- **The Mechanism (Time-Slicing):** The Operating System manages this by giving each process a small "slice" of CPU time.
- **The "Illusion" of Simultaneity:** By switching between processes very quickly (using a **Scheduling Policy**), the OS makes it appear as if everything is happening at once.
- #### DIfference
	- **Concurrent**(Multitasking) Processes are "active" at the same time and overlapping, but they take turns on the CPU.
	- **Simultaneous**(Multiprocessing) Processes are actually running at the exact same physical second because there are multiple cores/processors available.

1. ![](<../Photos/Pasted image 20260226171615.png>)
- **Apparent vs. Real:** In multitasking, processes are not necessarily running at the exact same time; the concurrency is only "apparent".
- **The Role of the Hardware:** Real concurrency is only possible if the machine has multiple physical computing resources (like multiple cores) for the OS to use.
- #### User perception
	- **Fair Share:** If every process gets a "fair share" of the CPU often enough, it seems to the user that everything is happening simultaneously.
	- **Handling Idle Time:** Efficiency is gained by switching tasks during "wait states".
		- If Process P is waiting for a slow printer (output device), the OS doesn't let the CPU sit idle. It schedules **Process P′** to use the CPU in the meantime.
		- To the user, it looks like the computer is successfully printing for P and running P′ at the same time.
- #### Multi-processing by forking
	- ![](<../Photos/Pasted image 20260226172033.png>)
	- **Definition of Forking:** A specific function of the Operating System that generates a copy of a process.
	- **The "Parent" and "Child":**
		- **Parent:** The original process that makes the OS call.
		- **Child:** The new copy generated by the fork.
		- Both processes become active **concurrently** (overlapping in time).
	- **Memory & Address Space:**
		- The child process is given a duplicate of the parent’s address space.
		    
		- **Isolation:** These spaces are distinct; if one process modifies a variable, the change is **not visible** to the other.
	- **Execution Flow:**
		- The child begins executing immediately after the OS call is made.
		- The parent has the option to either **continue** its own work or **wait** for the child to finish.
		- **Coordination:** The parent is ultimately responsible for finding out how and when the child completes its execution.
- ![](<../Photos/Pasted image 20260226172626.png>)
- **The Workflow:** When a server receives a request from a client, it "forks" a child process to handle that specific request.
- - **The Benefit:** The parent (the main server) is immediately free to listen for the next request, while the child handles the heavy lifting in the background.
- #### The cost of forking
	- **The Problem:** Forking is "expensive" because copying an entire address space requires a lot of memory and CPU cycles.
	- **The Reality:** Modern Operating Systems use smart strategies (like **Copy-on-Write**) to make the actual cost much more affordable.
		- ![](<../Photos/Pasted image 20260226172918.png>)
- ![](<../Photos/Pasted image 20260226172944.png>)
- ## **Threading vs. Forking**

	- While forking provides safety through isolation, it becomes a hurdle when processes need to work together on the same data. This is where **threading** (often called "lightweight processes") becomes the better approach.
	- ### **The Key Difference: Shared Address Space**
		- **No Copying:** Unlike forking, the parent process's address space is **not** duplicated.
		    
		- **Shared Memory:** The "child" threads live inside the same memory space as the parent.
		    
		- **Visibility:** Because they share the same space, if one thread changes a variable, that change is **immediately visible** to all other threads.
		- ![](<../Photos/Pasted image 20260226173249.png>)
- #### Concurrent computing
	- ![](<../Photos/Pasted image 20260226173337.png>)
	- - **Hardware:** Typically involves a **single multicore processor**.
    
	- **The OS Role:** The Operating System manages multiple applications that are active at the same time.
	    
	- **Handling High Loads:** If there are more active applications than available cores, the OS uses **time-slicing** (giving each process a tiny window of time).
	    
	- **Seamless Experience:** If the scheduling is effective, the user never notices the "swap" between active and idle processes.
	- #### Performance limits
		- The speaker notes a crucial reality of performance: simply adding more cores doesn't always make things faster.
		    
		- **The "Parallel Fraction":** Improvements are limited by how much of the software is actually _capable_ of being broken down to run simultaneously on multiple cores. If a program is mostly sequential, extra cores won't help.
	- ###  The Role of Threads**
		In concurrent computing, the "processes" being managed are often **threads**.

		- **Shared Environment:** The OS schedules these threads to run on the same processor.
    
		- **Memory Model:** They typically share a **single address space**, making communication between them fast but requiring careful management.
- #### Parallel Computing
	- ![](<../Photos/Pasted image 20260226173757.png>)
	- **The Core Difference:** While concurrency is about "overlapping" tasks, parallelism is where tasks are **really executed simultaneously**.
	- **Hardware Requirement:** This requires multiple processors connected via an **interconnect** (the physical "highway" that lets processors talk to each other).
	- - **Distinct Processes:** Unlike simple multitasking, a parallel system can run many completely separate processes at the exact same time across different physical processors.
	- **M-Processor Scaling:** If you have a process with $N$ threads and a machine with $M$ processors, the OS can distribute those threads so that each one runs on its own dedicated processor and not necessarily sharing a sing address space
	- #### Memory flexilbity
		- - **Shared Address Space:** Threads may share one memory space (common in multicore systems).
    
		- **Separate Address Space:** Distinct processes may each have their own isolated memory, even while running in parallel.
	- #### Concurrency vs Parallelism
		- ![](<../Photos/Pasted image 20260226174130.png>)
- ## Distributed Computing
	- ![](<../Photos/Pasted image 20260226174204.png>)
	- **The Hardware:** Multiple independent machines, each of which might contain their own multicore processors.
	- **The Nature of the Machines:** These machines are:

		- **Autonomous:** They operate independently.
		    
		- **Heterogeneous:** They aren't necessarily the same (different hardware, different OS).
		    
		- **Spatially Separated:** They are physically in different locations, connected only via a **network**.
	- Because these machines are physically separate, they **cannot share a single address space**.

	- **The Mechanism:** Unlike threads (which use shared memory) or forks (which use local memory), distributed processes must communicate via **Message Passing**.
	    
	- **The Constraint:** This means data must be packaged, sent over a network, and received/unpacked by the other machine.
	- #### Managing Complexity: The middleware
		- The complexity of managing network delays, machine failures, and different hardware is so high that programmers don't write code directly for the Operating System.

		- **The Solution:** Applications are written against a **Middleware API**.
		    
		- **The Role:** The Middleware acts as a "buffer" or a translation layer that handles the messy details of the network so the programmer doesn't have to.

- #### Lecture Stuff
	- ![](<../Photos/Pasted image 20260226175059.png>)
	- a -> true A prcoess is a running instance of a program you could have several instances running
	- b -> True
	- c-> false
	- d - False
	- ![](<../Photos/Pasted image 20260226175538.png>)
	- a -> True -> if it wasnt exclusive then the sequential reading would not be there anymore
	- b -> false
	- c-> false
	- d-> true
	- ![](<../Photos/Pasted image 20260226180139.png>)
	- a -> true
	- b -> true
	- c ->true ( didnt understand what apparent meant it means illusion so this is false as if you ave multiple you do have concurrency)
	- d -> true
	- e - False
	- ![](<../Photos/Pasted image 20260226180830.png>)
	- true
	- true
	- true
	- ture
