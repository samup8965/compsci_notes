- ![](<../Photos/Pasted image 20260326202931.png>)
- #### Core rationale
	- We look at the motivation for using external resources in software engineering and it centers on these key points
		- - **Best Practice & Efficiency:** Reusing existing resources is considered a best practice because it avoids "reinventing the wheel."
    
		- **Time Savings:** Utilizing third-party APIs allows developers to save time and delegate maintenance to the provider, which is seen as a significant advantage.
		    
		- **Transition from Requirements:** The need for external resources arises when moving from requirements to specific development needs (or "Epic development needs"). Developers must decide whether to build a functionality themselves or explore existing options.
	- #### Key challenges
		- Understanding Capabilities: Identifying and understanding exactly what an external API can do is critical, but it is often difficult and can feel overwhelming
		- Search problem
			- Finding the right functionality within documentation or third-party libraries is characterized as a search problem
	- #### Implementation in Eventlite
		- with regards to eventlite the motivation is focused on
			- - **Finding Functionalities:** Locating the correct external features to meet the system's needs.
    
			- **Architectural Integration:** Determining how to fit these third-party resources into the existing **MVC (Model-View-Controller) architecture**.
			    
			- **Component Mapping:** Deciding where the external resources should reside within the three main components of the architecture.
- ![](<../Photos/Pasted image 20260326203600.png>)
- Finding the right API is primarily a search problem. To navigate this, you must define precisely what functionality you are looking for. When faced with multiple providers or choices, you must evaluate  them based on specific criteria
	- #### Documentation Criteria
		- - **Availability:** Is there documentation provided at all?
    
		- **Examples:** Does it include examples that can be translated to your specific problem?
		    
		- **Currency:** Are the examples **up-to-date**? APIs update quickly, and documentation often lags behind. Using obsolete documentation for a new API version is a common cause of failure.
	- #### Community and Support
		- - **Community Support:** Is there an active community (e.g., Stack Overflow or dedicated forums) where you can ask questions and receive quick responses?
    
		- **Responsiveness:** How active and helpful is the support network surrounding the API?
	- #### Quotas and Constraints
		- - **Usage Limits:** You must account for limited numbers of queries or calls to external servers.
    
		- **Service Quantification:** In the context of mapping services, quotas might be based on the number of maps rendered or bandwidth consumed.
		    
		- **Costs:** Exceeding quotas often results in additional fees. Many services offer a "free version" with a reduced number of resources.
	- #### Evaluation Scenarios
		- ![](<../Photos/Pasted image 20260326204041.png>)
- ![](<../Photos/Pasted image 20260326204103.png>)
- #### Core requirement for this week
	- We want to display the location of events on a map given the street name of the venue
	- In the eventlite system venues are populated with street names and postcodes. To display these events, the system must perform two distinct technical steps
		- #### 1. Geocoding
			- This is the process of getting a **geographic location from an address**.

			- **Input:** A street name or postcode (e.g., "Oxford Road").
			    
			- **Action:** You send this address to an external service.
			    
			- **Output:** The service returns geographical coordinates, specifically **latitude and longitude**.
		- ##### 2. Display on a Map
			- Once the coordinates are obtained, they are used for visual rendering:

			- **Function:** Plot markers on specific locations.
			    
			- **Process:** The latitude and longitude information is passed to the view or the system component in charge of rendering the map.
			    
			- **Result:** Markers are plotted on the map, and additional information can be added to those plots.
		- #### Workflow summary
			- Address Extraction: Take the venue address from the system
			- External Call: Give this address to an external API service
			- Coordinate Retrieval: Receive the longitude and latitude
			- Rendering: Pass these coordinates to the map rendering system to display the markers
- ![](<../Photos/Pasted image 20260326204728.png>)
- Here we show how the google maps API is presented as a big eco system where identifying the right functionality is a significant search problem
- ##### Google maps API ecosystem
	- Its divided into three primary cateogories each containing multiple specific APIs
		- #### Web Service API
			- Just shown in the picture
		- Mobile APs
			- Tailored for specific mobile operating systems
		- Web
			- FOcused for rendering maps within the broweser
			- **JavaScript API:** Specifically mentioned as the one used for the "view" in previous iterations of the course.
- ![](<../Photos/Pasted image 20260326205127.png>)
- The Mapbox API is a simpler ecosystem with fewer choices compared to previous options and to meet the current requirements, two specific components have been identified
- #### Key components
	- Search (Geocoding API)
		- Purpose: This is the specific API needed to convert a physical address into longitude and latitude
		- Role: It provides the data required by the system to know exactly where an event is located
	- Maps (Mapbox GL JS)
		- - **Purpose:** This is the **JavaScript library** used for the application's **View**.
    
		- **Role:** It provides the functionalities needed to render the map and display the information visually to the user.
	- Since we identified these two specific parts the developer avoids the complexity of the navigation and routing features which are not required

- ![](<../Photos/Pasted image 20260326205517.png>)
- Now we see how the Mapbox API is integrated into the MVS (Model-View-Controller) architecture in Spring boot
- The journey is a bit like
	- **External Library $\rightarrow$ Model $\rightarrow$ Controller $\rightarrow$ View.**
	- #### The model
		- This is where the initial interaction with the external API occurs
			- Storage: The model already contains the venues address and postcode
			- Api Call: A call is made to the geocoding API from the entities 
			- Population: You must retrieve the latitude and longitude from the API and use them to populate the model
			- Extension: You will need to extend your entities to include latitude and longitude attributes, complete with getters and setters
	- #### The controller
		- Minimal does what it usually does so like adding events which are linked to venues that now contain the new cooridnates to the model and to be passed to the View
	- #### The view (Mapbox JS)
		- The view is the final destination in the data journey
			- Extraction -> The view extracts the longitude and latitiude directly from the events objects
			- Interaction: It interfaces with the Mapbox JS library to render the visual map based on those coordinates
- ![](<../Photos/Pasted image 20260326210436.png>)
- Programming By example is introduced as the art of transferring identified third-party code into your own codebase
- #### Concept
	- It is the practice of reusing existing code by identifying best practices and integrating them into your own project
		- **Role of Online Communities:** This practice is very widespread thanks to communities like **Stack Overflow**, where programmers often copy and paste code to solve immediate problems.
		- **Analogy and Templates:** It involves finding analogies between the example code and your specific problem, treating the example as a **template**.
		- **Gap Analysis:** You must identify the "gaps" in the example code and add your own specific pieces of code to extend it so that it works for your system.
	- #### Two polarized Strategies
		- ![](<../Photos/Pasted image 20260326210803.png>)

- ![](<../Photos/Pasted image 20260326210834.png>)
- Here is a snipper that acts as a template for retrieving cooridinates from an address. The goal is to identify which parts of this foreign code must be replaced with your own specific data
- #### Key components
	- By reading the template, we can identify two primary arguments that must be passed to the `MapboxGeocoding` object:

		- **.accessToken():** A specific token required for authentication with the Mapbox service.
		    
		- **.query():** The actual address string (e.g., street name and postcode) that you want to geocode.
- #### Example of Integration process
	- 1. **Placement:** You would theoretically paste this logic into your **entities** within the Model layer.
    
	1. **Anticipated Failure:** The transcript notes that the code "will fail obviously" upon a blind copy-paste. This is because it is a generic example that hasn't been integrated into your specific system yet.
	    
	2. **Understanding the "Why":** Instead of understanding every single line, the goal is to have a **rough idea** of how it works.
	    
	3. **Gap Filling:** You must identify the "gaps" -> specifically where to pass your own system's variables (like the venue address) into the methods identified above.
1. ![](<../Photos/Pasted image 20260326211248.png>)
	1. Dont use this example but the same principle applies for the code we looked at above


- #### Lab this week
	- ![](<../Photos/Pasted image 20260326211406.png>)

## Not required to Test the API Functionality

#### Bit more on lab requirements for this week
- #### Model Requirements
	- Your primary task on the backend is to update the **Venue** entity to handle geographical data.

	- **Attributes:** Add `longitude` and `latitude` as private attributes to the `Venue` class.
	    
	- **Encapsulation:** You **must** provide appropriate Setters and Getters. This allows Spring magic to extract these attributes automatically for the View.
	    
	- **API Integration:** Use the **Geocoding API** to retrieve coordinates when given a venue address.
- #### View Requirements
	- The View involves plotting events on a map using JavaScript and CSS.

	- **Single Event View:** Plot a single event on its specific page.
	    
	- **Multiple Events View:** Plot all upcoming events on the list page.
	    
	- **Debugging:** Use the **JavaScript console** (Right-click $\rightarrow$ Inspect) to debug the View.
	    
	- **Styling:** You may need to adjust **CSS elements** to ensure the maps are visible.
- #### Couple of extra notes - On testing
	- To earn full marks, the data must follow the correct architectural path: **Model $\rightarrow$ Controller $\rightarrow$ View.**

	- **The "Data Journey":** Do not simply hardcode JavaScript into the View. The coordinates must originate in the Model and pass through the Controller.
	    
	- **Testing (3 Marks):** You cannot easily test JavaScript in the View. Therefore, you must write tests for the **Entities in the Model**.
	    
	    - Test if received coordinates match expected values.
	        
	    - Test edge cases: What happens if the address is incomplete or non-existent?
	        
	- **Grading:** There are **9 marks** total (6 for requirements, 3 for tests). If you skip the Model/Controller data journey, you cannot write these tests and will lose the 3 marks.

- #### Looking at the lab Requirements
	- Adminstrative setup
		- - **Single Key Policy:** Only **one** group member should create the account and share the access token with the entire team.
    
		- **Account Type:** Must be a **Business Account** under "The University of Manchester" with the university's billing address.
		    
		- **Usage Limits:** The quota is **100,000 requests**.
		    
		    - **Caution:** Monitor the Mapbox dashboard to track usage; once the limit is reached, the service requires payment.
		        
		- **Integration:** The same access token is used for both the Java (Server) and JavaScript (View) components.
- #### Server Side: Data & Geocoding (Model)
	- The goal here is to transform the physical addresses into coordinate data that the system can store
		- Dependency management
			- Update `pom.xml` with two specific dependencies: `gson` and `mapbox-sdk-services` (version 5.0.0).
		- Entity Updates
			- **New Fields:** Add `longitude` and `latitude` to the `Venue` entity.
			- **Address Accuracy:** Always include the **postcode** in geocoding requests to prevent ambiguity
		- Geocoding Process (Java API)
			- - **Asynchronous Handling:** Requests are enqueued and processed asynchronously.
			    
			- **Threading:** You are explicitly instructed to include `Thread.sleep(1000L);` (one second) after calling the retrieval method to allow the response to return.
			    
			- **Library Imports:** Be extremely careful with automated imports. Ensure `Call`, `Callback`, and `Response` are imported from the **`retrofit2`** package, not other libraries.
- #### Client Side
	- This section covers how the data is displayed to the user using Mapbox GLS
		- Core obejctives
			- **Single Event View:** Display a map showing one specific event (past or future) for seekers and organizers.
			- **Multiple Events View:** Display a map showing **all** upcoming events simultaneously.
- #### Technical Integration
	- **Thymeleaf & JS:** You must use Thymeleaf to pass your Java Entity data (the events and their coordinates) into inline JavaScript.
	- **Data Source:** The `EventsController.java` should pass either a single event object or an array of events to the View.
	- Map features
		- - Implement **Default Markers** for locations.
    
		- Implement **Pop-ups** on those markers to provide event details.
- #### Quality Assurance
	- - Implement **Default Markers** for locations.
	- Implement **Pop-ups** on those markers to provide event details.
	- - **Browser Developer Tools:** Use the Javascript Console (F12 or Inspect) in Chrome/Firefox to debug map rendering or data injection issues.
	- **Acceptance Tests:** Refer to the attached acceptance tests for specific success criteria for the "Single Event" and "All Events" requirements.
- ## Going through acceptance tests
	- 
