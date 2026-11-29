- ![](<../Photos/Pasted image 20260506200748.png>)
- Cloud computing is defined as the on demand availability of computer system resources. It represents a shift from owning and maintaining physical hardware to accessing tools and services via the internet
- Its core components 
	- The cloud provides a variety of resources and services, including:
		- Infrastructure: Servers and networking
		- Data Management: Data storage and databases
		- Applications: Entire software applications
- Key Features
	- **Resource Availability:** Computing power is ready when needed, eliminating concerns regarding hardware limitations.
	- **Wide Range of Services:** Offers everything from basic infrastructure (like virtual machines) to fully managed software solutions.
	- **Internet Accessibility:** Resources are delivered online, enabling remote work, real-time collaboration, and global connectivity.
	-  **Flexibility & Scalability:** Users can scale computing power up or down based on current needs.
- Economic and Operational Impact
	- **Pay-per-use Model:** Users only pay for the specific resources they consume.
	- **Analogy:** It is compared to a **car leasing service**->you reach your destination without the costs and responsibilities associated with physical ownership.
	- **Efficiency:** Allows organizations to reduce costs and adapt quickly to changing requirements.

- ![](<../Photos/Pasted image 20260506201754.png>)
- Some examples of cloud computing
	- **Google Drive:** An example of **cloud storage and collaboration**. It eliminates the need for physical hardware like USB or external drives by allowing users to store files online, access them from any device, and collaborate on documents in real time.
	- **Netflix:** Uses the cloud to stream a massive library of content to millions of global users. It relies on the cloud to handle **spikes in viewership** (e.g., new season releases) and ensure smooth delivery.
	- **Dropbox:** Focused on the ability to **store, sync, and share** files effortlessly across multiple devices, providing a quick and reliable way to back up documents or send large files.
	- - **Spotify:** Utilizes the cloud to power the storage and delivery of a massive music and podcast library, allowing for **on-demand access** from any location.
- What do they all share in common?
	- Accessibility -> The ability to reach data and services from any location with an internet connection
	- Scalability -> The capacity for systems to handle millions of simultaneous users and vast amounts of data
	- Convenience -> The ease of storing, sharing, and accessing information whenever it is needed
- Cloud computing is the underlying power for essential digital tools, providing practical and powerful infrastructure that often operates unnoticed by the user


- ![](<../Photos/Pasted image 20260506202320.png>)
- The development of computing is described as a progression toward removing limitations, moving from rigid hardware dependency to flexible service-based models
- Mainframes era
	- Computing power was centralized in large, powerful machines.
	- Users accessed power via dumb terminals -> (screens/keyboards with no local processing)
	- Drawbacks -> Rigid, costly, and difficult to scale.
- Client-Server Model (Distributed era)
	- Responsibilities were split: client machines (PCs) made requests, and centralized servers responded.
	- **Impact:** Provided more local control and better performance.
	- **Drawbacks:** Required significant on-site infrastructure and maintenance.
- Virtualization
	- Allows multiple virtual machines to run on a single physical server 
	- The impact of this is it improved effciency by splitting one physical into several independent environments. This laid the foundation for the cloud
- The Cloud Era:
	- This builds on virtualization but delivers resources as services over the internet
	- Resources are no longer owned or managed by the user; they are accessed and paid for based on usage.
- This evolution was fueled by two main requirements
	- 1. Scale: As data volumes exploded and applications became complex, organizations needed systems that could scale rapidly, whether for a startup or global enterprise
	- **Flexibility:** Businesses required the ability to move quickly, launch products, and adopt new tools without the delays and costs of building physical infrastructure.

- ![](<../Photos/Pasted image 20260506203733.png>)
- Cloud computing is categorized into three primary service models. These models represent a spectrum of control, flexibility and responsability, ranging from managing the basic building blocks to simply using finished software
- #### IaaS: Infrastructure as a Service
	- This is the most fundamental layer of the clud
		- What you rent: Basic IT building blocks such as servers, virtual machines, storage networks and operating systems.
		- User responsibility: Managing operating systems, applications and data
		- Provider Responsibility: Physical infrastructure and virtualization
		- Key advantage: Offers the most control and flexibility
		- **Examples:** Amazon EC2, Microsoft Azure Virtual Machines, Google Compute Engine.
- #### PaaS: Platform as a Service
	- What you get: A complete environment including tools databases and operating systems
	- User Responsibility: Building applications and managing data
	- Provider responsibility: Infrastructure and the software platform (server setup and maintenance)
	- Key advantage: Allows developers to focus on coding without worrying about underlying hardware
	- Examples: **Examples:** Google App Engine, Heroku, Microsoft Azure App Service.
- #### SaaS: Software as a Service
	- The most familiar model, where the entire application is managed by the provider.
	- **What you use:** Software delivered over the internet via a browser or mobile app.
	- **User Responsibility:** Logging in and using the software.
	- **Provider Responsibility:** Everything, including servers, storage, and updates.
	- **Key Advantage:** **Easiest to use**, though it provides the least amount of control.
	- **Examples:** Salesforce, Google Workspace, Microsoft 365.
- Choosing a model depends on how much control you need versus how much management you want to outsource to the provider


- ![](<../Photos/Pasted image 20260506204810.png>)
- Cloud computing is considered transformative because it shifts how organizations handle growth spending and operations
	- **Scalability:**
		- Allows businesses to scale resources **up or down** based on demand.
		- Eliminates the need to over-invest in hardware to prepare for "peak loads."
		- Ensures the system adapts to both sudden surges and quiet periods.
	- Cost Savings
		- **CapEx (Capital Expenditure):** Traditional IT requires large upfront investments in hardware and infrastructure.
		- **OpEx (Operational Expenditure):** Cloud flips this to a model where you pay only for used resources.
		- Impact: Reduces initial costs and ongoing maintenance, making spending more budget friendly and predictable
	- Reliability and Uptime:
		-  Providers build resilient systems using **redundant infrastructure**, backup systems, and disaster recovery.
		- Offers high availability and minimal downtime that exceeds what most businesses could build independently.
	- Global Accessibility
		- Services are accessible from anywhere with an internet connection.
		- **Practical Benefits:** Supports remote work, enables real-time collaboration, and allows businesses to expand globally without physical infrastructure in every location.

-  ![](<../Photos/Pasted image 20260506205431.png>)
- Virtualization and Hypervisors
	- Function: Acts as the foundation by allowing multiple VMs to run on a single physical server
	- Mechanism: Abstraction of hardware enables better resource use and dynamic allocation
	- VMware, KVM
- Core Resources (The powerhouse)
	- Compute: Refers to virtual servers or serverless functions that process workloads and tasks
	- Storage: The location where data resides. Includes Object Storage (e.g Amazon S3) for vast unstructured data and Block Storage (Azure Disk Storage) for performance sensitive applications
	- Networking: Includes virtual networks, load balancers, and firewalls to ensure secure and smooth communication.
- Key Architectural Concepts
	- Multi-tenancy:
		- Definition: Multiple users or organizations share the same physical infrastructure
		- **Security:** Despite sharing hardware, logical isolation and virtualization ensure each tenant's data and applications remain separate and secure.
	- Modern Development Techniques
		- **Containers (e.g., Docker):** Package applications into a lightweight, portable format for consistent deployment across different environments.
		- **Microservices:** Breaks applications down into small, independent components.
		- **Impact:** These techniques make systems more agile, easier to maintain, and highly scalable
- ![](<../Photos/Pasted image 20260506211029.png>)
- #### AWS
	- - **Status:** Recognized as a pioneer in cloud computing.
    
	- **Strengths:** Offers the most mature and comprehensive set of offerings. It is known for its **sheer breadth of services** and a massive, diverse global infrastructure.
	    
	- **Services:** Covers everything from compute and storage to machine learning and analytics.
- #### Microsoft Azure
	- **Strengths:** **Enterprise integration**. It offers seamless compatibility with existing tools like Office 365, Active Directory, and Windows Server.
	- It target is that its highly preferred by businesses already using the Microsoft ecosystem
- #### Google Cloud Platform
	- **Strengths:** Specialized in **data analytics, machine learning, and containerization** (e.g., Kubernetes).
	- **Target:** Often the preferred choice for data science and artificial intelligence (AI) projects.
- There are others specialiazed services to meet specific oraganizational requirements
	- - **IBM Cloud**
	- **Oracle Cloud**
	- **Regional Providers:** Smaller providers that cater to specific geographic or niche needs.
- ![](<../Photos/Pasted image 20260506212237.png>)
- While cloud computing offers significant benefits, it introduces specific risks that organizations must manage proactively through strategic planning and a clear understanding of responsibility.
	- ###### **1. Security and Privacy**
		- **Concerns:** Data breaches, unauthorized access, and system vulnerabilities.
		    
		- **Shared Responsibility Model:** A critical concept where the **provider** secures the infrastructure, but the **customer** is responsible for securing their own data and applications.
	- ##### Downtime and Reliability
		- - **Outages:** Even top-tier providers experience service outages.
    
		- **Impact:** Disrupts business operations, damages customer trust, and causes financial loss, particularly for services requiring **24/7 availability**.
	- ##### Vendor Lock-in
		- **Definition:** The difficulty and high cost of moving data and applications to a different provider once migrated.
		- **Impact:** Limits an organization's future flexibility and makes transitions challenging.
	- ![](<../Photos/Pasted image 20260506212629.png>)
	- To minimize pitfalls organizations must address these risks with a clear understanding of where the providers responsibility ends and the customers begins


- ![](<../Photos/Pasted image 20260506212716.png>)
- ### **. Serverless Computing**
	- **Mechanism:** Removes infrastructure management from the developer's responsibility. There is no need to manually manage or scale servers.
	    
	- **Process:** Developers write and deploy code, and the cloud provider automatically handles the underlying resources.
	    
	- **Impact:** Highly efficient and cost-effective; aligns with the industry shift toward **microservices** and **agile development**.
- #### Edge computing
	- Bringing computation closer to where data is generated (at the edge of the network) rather than relying on a central data center
	- Drivers
		- **Drivers:** The rise of IoT, autonomous vehicles, and smart cities where **latency** is a critical factor.
	- Impact: Improves response times and reduces bandwidth demands for real time applications that can afford delay of a round trip to central server
- ##### AI and Machine learning
	- - **Integration:** Providers are embedding AI/ML tools directly into their platforms.
	    
	- **Democratization:** Businesses can access advanced analytics, natural language processing, and predictive modeling without requiring specialized teams of data scientists.
	    
	- **Impact:** Accelerates innovation across all industries by making complex tools accessible.
- ##### Quantum Computing as a Service
	- - **Status:** Still in the early stages but visible on the horizon.
    
	- **Capability:** Potential to solve complex problems that traditional computers cannot handle.
	    
	- **Access:** Major providers are already offering cloud-based access to quantum systems for researchers and businesses to explore future computational possibilities.