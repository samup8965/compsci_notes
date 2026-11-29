
#### Integrating external services
- ![](<../Photos/Pasted image 20260424212557.png>)
- Project requirements
	- - **Timeline Display:** Automatically showing the timeline/feed of your group's social media account within the application.
    
	- **Social Updates:** Implementing the ability to post status updates about a specific event directly from the "detailed event screen."
- Technical goal: Connecting Spring to Saas
	- The primary technical objective is to learn how to bridge a **Spring Framework** application with external **Software as a Service (SaaS)** providers.

	- **Target Platforms:** Examples include Facebook, Twitter (X), LinkedIn, GitHub, and TripIt.
	    
	- **Generalizability:** While the lab might focus on one "fashionable" platform as an example, the methods taught are intended to be generalizable across all major social media APIs.
- Defining the Saas Paradigm
	- We have a formula for what a Saas connection actually looks like from a developers perspective 
		- Saas = API + Resources + Interface
			- API: The communication protocol/endpoint used to call the service
			- Resources: The actual data retrieved (List of posts, user profile data)
			- Interface: How that retrieved information is eventually displayed to the end user 
		- In this context the client is the spring application that must consume the resources provided by the Saas API the challenge is managing these connections securely and efficiently
- ![](<../Photos/Pasted image 20260425091144.png>)
- Here we use a UI mockup to explain how the social media integration should look and behave within the existing "events" system
	- UI Placement
		- Lives on the main landing page where users typically search for events
		- Component parts are the search functionality
			- Upcoming/Previous events table
			- The social feed dedicated section at the bottom of the screen
	- The feed table must display three specific pieces of meta for each post retrieved from the Saas provider
		- T**ime:** The exact time the post was submitted.
		- **Date:** The date of the post.  
		- **Comment:** The actual text content of the update.
- The comment field is not just plain text but it functions as a hyperlink
	- So clicking the comment link acts as an external redirect
	- This will lead the user out of the spring application and directly to the original SAAS platform (Think its Mastodon) to view the post in a web browser
- ![](<../Photos/Pasted image 20260425092610.png>)
- On the detailed event screen, users must be able to write and share thoughts about a specific event
	- **Text Field:** A field where the user writes their post. It must have a **placeholder** that includes the name of the specific event.
	- **Submit Button:** A button used to "submit and share" the thoughts to social media.
	- Feedback banners
		- - **Success:** A **green banner** appears if the submission goes through correctly.
		- **Failure:** An **alert red banner** appears if the submission does not go according to plan.
	- ![](<../Photos/Pasted image 20260425092803.png>)
	- Once a post is successfully submitted, the social feed on the events list screen must be updated to include the new item
	- They must be ranked by recency so latest post is at the top of the list
	- So we the connection the act of posting and directly changing the display 


- ![](<../Photos/Pasted image 20260425093421.png>)
- Mastodon is the specific SaaS provider to be used for the integration exercise
- Mastodon is a microblogging social network like twitter that has been around since 2016. But it has a different architecture
	- Centralized model (Twitter) -> Illustrates as a single "hub" where everything is controlled by one central node.
	- Federated Model (Mastodon): A "Federation of Nodes" where servers are autonomous and indepdendent. Each server (Node) can have different policies, themes and geographical locations
- Mastodon operates using the ActivityPub W3C standard. The lecturer describes this as a language that allows for interoperability
	- Server-to-Server: It provides communication protocols so that different nodes can establish networks and talk to each other
	- Client to server: It suggests guideines for how client application (Like your spring app) should communicate with the servers within the federation
- There are three ways to obtain resources due to this architecture as opposed to the single global feed model found on platforms like twitter
	-  **Home:** Shows your own posts and the posts of the specific accounts you follow.
	- Local: Shows posts from all accounts within your specific federation (the server to which you are subscribed).
	- Federated: An aggregate of all content being produced across all Mastodon servers in the entire network -> So like the single global feed model
- We have a decentralized system using the ActivityPub Standard which influences the resources ewe can fetch


- ![](<../Photos/Pasted image 20260425094739.png>)
- Here are the goals and principles for integrating external libraries into the Spring MVC framework
- We want to avoid reinventing the wheel hence we use external libraries and APIs rather than writing everything from scratch. Meaning we save time and ensure the use of established tools
- Selection criteria
	- Cost -> Whether there is a fee for using the service
	- Documentation -> Whether documentation exists and its up to date
- The Mastodon for J(Mastodon4J) reality
	- - **Narrow Choice:** Mastodon4J was the only viable library found for Java.
	- **Poor Documentation:** Documentation is essentially "non-existent."
	- **Learning Opportunity:** Using this library serves as an exercise in **API exploration** learning how to make a system work even when the documentation is poor.
- Mapping to MVC Architecture
	- The goal is to identify the functionalities ffered by the library and align them with the project requirements within the MVC Layers
		- Functional Alignment -> Finding the where the libraries features (fetching a feed or posting a status) fit into the application existing structure
		- Generalizability -< While this lab uses the Mastodon4J, the logic of fitting an external library into an MVC architecture applies to any social media provider or external service 
- Integration is a three way conversation
	- Service provider -> The external platform (Mastodon)
	- Service Consumer -> Us, The spring app and Mastodon 4J which is the middle person between our code and the provider
	- The user -> Person interacting with the final interface

- ![](<../Photos/Pasted image 20260425095718.png>)
- Last week Mapbox was more directly involved with the model he "says close" that just means it was called by the model class and was responsible for fetching and storing map data
- This time the API is called by the controller while the Model does not care about Mastodon at all
	- Clear way to think about it
		- - If you're _storing or retrieving data that your app owns_ → that logic tends to live in the Model (like map coordinates, user data etc.)
		- If you're _triggering an action or sending/receiving external events_ → that logic tends to live in the Controller (like "user clicked post, go send this to Mastodon")
- We have the Mastodon Service class which will be a helper class that sits in the middle of the Mastodon4J API and the controller
- #### Core requirements
	- register() -> Handles the authentication process. You must register your token with Mastodon so the system knows who is making the request
	- publish(String) -> The method used to post a new message or update to the social media platform
	- read(): The method used to retrieve timelines. May need to perform filtering or clearing of data
- #### His suggestion
	- Helper class -> Use the Mastodon dervice class as a way to simplify communication so the controller and model do not have to talk directly to the complex external API
- #### Examples of code
	- ![](<../Photos/Pasted image 20260425101009.png>)
	- Example of building the Mastodon Client -> actuallty similar to making a mapbox client
	- ![](<../Photos/Pasted image 20260425101109.png>)
	- This is written in Kotlin
	- Using timelines to get a home feed -> so we use the instance of the MastodonClient 
		- we call the gethome method for retrieving the home feed
		- The return type is MastodonRequestPageable-Status--
			- This is a list of status objects
				- Each `Status` represents a post and contains the metadata (time, date, and content) required for the project's UI.
	- ![](<../Photos/Pasted image 20260425101516.png>)
	- This is what status object looks like
		- We have id uri and url
		- Content -> Text of the post
		- Metadata -> created_at, language and visibility
		- Use dot notation to access these properties -> `status.language`.
		- @SerializedName("created_at") -> tells the library how to map the JSON fields coming from the Mastodon API directly into the java class attributes so need to use the names
	- ![](<../Photos/Pasted image 20260425102151.png>)
	- In order to share thoughts you must use the statuses classes like how we use timelines for reading the dependency is
		- **Constructor:** It takes a `MastodonClient` object as an argument.
		- **Shared Client:** The lecturer highlights that you use the **same** client object for both reading timelines and publishing content.
	- ![](<../Photos/Pasted image 20260425102758.png>)


- #### Issues this week
	- Issue 1 - Project setup and Dependency
		- Adding the Maston4J dependency in the project
		- Setting up the Mastodon Account 
			- Do not use Comp23412 as the username - use something human
		- Once logged go into the account settings and set the default post visibility to quiet public -> prevents your posts appearing in public timelines and avoids account suspension
		- Public meaning ful thinngs
		- Need to follow at least 3 other team accounts that have already published posts this is required because the timeline read features pulls from accounts you follow so without them the timeline will be empty or only show your own posts
		- Need to go to preferences -> development -> new application create a new app and retrieve the access token
			- Share the access token and the instance URL securely
	- Issue 2
		- Create the central Service class that all Mastodon functionality will live in
		- - Create the `MastodonService` helper class
		- Instantiate `MastodonClient` using the instance URL and access token
		- Implement `register()` — handles authentication/token registration
		- This class will be the single point of contact between the Controller and the API
	- Issue 3


- Need to do thus
	- - Post a few meaningful things  haikus, news comments, anything that looks human
	- Follow at least 3 other team accounts that have already posted
	- Refactor getAllevents -> Maybe make a method in the service layer and just call that instead of having duplicated code
	