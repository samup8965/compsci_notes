
Overloaded terms

- An entity is a direct representation in your database and in Spring you mark a class with @Entity to tell the program Every time I create an object of this class I want it to be a row in my database
- A model refers to the entire data layer including entities (the data) and the repositories (tools you use to fetch the data)
- A model can also be referred to a temporary container used to carry data from the controller to the view (HTML PAGE) so it can be displayed

- Best practice
	- Use **Entity** when you are talking about **saving/loading data** to a database.
	- Use **Model** when you are talking about **passing data** to a web page.

- ### Data modelling and Persistence
	- In MVC, the **model** is the core part of the application. It contains the data and the methods that define what the application actually does. Without a model, there is nothing to display (view) or manage (controller)
	- Data persistence (storing data for later use) is essential so the model’s data can be saved and reused
	- #### Example
		- ![](<../Photos/Pasted image 20260216220505.png>)
		- How we model the concept of a Venue 
		- He hides the getters and setters but they would also be here
		- ![](<../Photos/Pasted image 20260216220608.png>)
		- This is the transformed POJO so it can be persisted and it only requires a few things
		- @Entity
			- This tells spring "Treat this java class as a database table"
		- @Table
			- This tells spring the specific name for the database table -> but this is optional
		- He points out that once these tags are added, Spring handles the complex work of converting Java objects into database rows and back again
		- - **@Id:** This marks a specific field (like the ID number) as the **Primary Key**, which uniquely identifies each row.
    
		- **@GeneratedValue:** When used with `@Id`, this tells Spring to automatically assign a new number to every new venue you save, so you don't have to manage the numbering yourself
		- Database abstraction
			- By using these Spring annotations, the developer doesn't need to write SQL or even know if they are using MySQL, PostgreSQL, or another database.
	- #### Data Relationships
		- ![](<../Photos/Pasted image 20260216221157.png>)
		- One to Many -> A venue can host many events
		- ManyToOne -> An event has one Venue
			- From the Venues perspective it can have 100 events all at the same venue
			- Dont think of it as they cant all possibly happen at the same time but look at it has many rows in the events table can have the same venue
		- One to One -> A venue has a manager
			- Eventhough we dont define a manager we could define it as a business rule
- #### Data Access Architecture
	- ![](<../Photos/Pasted image 20260216221831.png>)
	- He starts off with this representation but we dont want to talk to our DB using SQL we want to do it in Java so we need that abstraction layer that Spring provides
	- ![](<../Photos/Pasted image 20260216221953.png>)
	- So now we have this repository layer that allows us to get what we want using Java and not SQL
	- What if we want to process the data before sending it to the view? Like calculating the total ticket sales for a venue or something?
		- Databases only have so many operations
		- Could we put the data processing code in the controller?
			- The controller is the trafffic cop - so has routing requests
			- Repository -> This should be the librarian so finding the books
			- There is another layer where this data processing lives called the service layer
		- ![](<../Photos/Pasted image 20260216222523.png>)
		- The model is not just one thing but a combination of two distinct layers working together
			- The service layer -> has the business logic and it takes the data from the repository and processes it before handing it off to the controller
			- The Repository layer -> This layer has just one job which is talking to the database
			- In this architecture, the model is the combination of both !!
			- 
		- Interfaces and Object Orientation
			- Spring relies heavily on interfaces to maintain its object orientated structure
			- VenueService Interface: By using an interface for the service developers can control which parts of the repository are exposed to the controller
			- This infrastructure
				- Entity → Repository → Service → Controller
				- Is repeated for every type of data in your app If you have venue you build it if you have event you do it again
			- ![](<../Photos/Pasted image 20260216223240.png>)
			- Venue Repo and Venue Service are typically interfaces and the workhorse code is the Impl boxes
			- @Autowired is used by the controller to plug in the Service
			- The Service uses @Autowired to plug into the Repository
			- This allows Spring to find the correct implementation and initilaise it for you so you dont need to write new VenueRepository()
	- #### Defining Repositories
		- ![](<../Photos/Pasted image 20260216223531.png>)
		- ![](<../Photos/Pasted image 20260216223639.png>)
		- We define a public interface that Extends CrudRepo
		- We give two types the entity type which is Venue -> We are storing Venue Objects
		- ID type -> Matches the type we used for the primary key
		- Simply defining the interface is enough and Spring will generate the actual implementation code for you
		- By extending crud we get some methods
			- - **`count()`**: Returns the total number of venues in the database.
    
			- **`findOne(long id)` and `findAll()`**: Used to retrieve a specific venue by its ID or get the entire list.
			    
			- **`save(Venue venue)`**: Used to create a new venue or update an existing one.
			    
			- **`delete(long id)`**: Removes a venue from the database
	- #### More functionalities
		- ![](<../Photos/Pasted image 20260216224017.png>)
		- We expand beyoind the CRUD operations by simply naming methods strategically
		- You can define additional methods in your interface to perform specific searches without writing actual code or SQL spring parses the method names and converts them into full database queries
			- **Naming Conventions:** Spring looks for specific "tokens" in your method names, such as **find**, **all**, **By**, and **OrderBy**
			- **Type Matching:** The parameter types you pass into these methods and the data types they return will automatically match the types defined in your original POJO
			- Examples
				- **`findAllByName(String name)`**: This method will return every venue that has an exact match for the name you provide
				- **`findAllByNameContaining(String word)`**: This is often more useful, as it finds all venues where the name contains a specific sequence of letters
				- **Field-Specific Queries**: You can combine tokens and fields to create complex searches, like ordering results by a specific attribute (e.g., `findAllByOrderByCapacityDesc`)
	- #### Querying Data via a Service interface
		- ![](<../Photos/Pasted image 20260216224353.png>)
		- Why is the service layer important?
			- **Separation of Concerns (Repository)**: The Repository layer has one specific job: getting and storing data in the database.
			- **Data Manipulation and Refinement**: You may need to perform additional processing or manipulation of data that queries alone cannot achieve.
			- **Method Exposure Control**: You might not want the Controller to have direct access to every method available in the Repository. The Service layer allows you to selectively expose only the functionality the rest of the application needs.
		- Example of why it can be useful
			- ![](<../Photos/Pasted image 20260216224859.png>)
- #### Me going through the lab myself
- #### Testing with curl
	- This is simply using curl and hitting the url
		- curl http://localhost:8080/events
		- Now this will default to HTML if I run with JSON it gives me a lot of waffle which indicates the handler has not been set up to deal with JSON yet
	- However from the site we can see that many events can have the same venue
	- Events -> Venue is Many -> One
- Data persistence
	- Currently the app loads its data from two static JSON files events.json and venues.json rather than a real database like a quick placeholder based on the SDL which is standard directory layout this is in src/main/resources
	- We walk through getting rid of these JSON files and use a proper database
- How the databases work
	- **For testing** (`TestPersistence` class)  uses an **in-memory H2 database**, meaning the database lives purely in RAM. Every time your tests run it starts fresh and when they finish it's wiped. Nothing is saved to disk. This is ideal for tests because you always start with a clean slate.

	- **For normal development** (`Persistence` class)  uses a **file-backed H2 database**, meaning the database is saved to an actual file on your computer. So if you restart the app your data is still there, unlike the in-memory one.
- Task 1 for events
	- @GeneratedValue(strategy = GenerationType.IDENTITY
		- Could be used to automaitcally do the id for us
- Task2 for events
	- 1. Create an EventRepository interface in the dao package and wire it into the class that implements the EventService interface.
		- Go to the class that implements EventService which is EventServiceImpl and injecting EventRepository into it remember
			- Repo -> Service
			- Now it can use the Repo
		- So now it can talk to the database essentially
- Task3
	- It's saying now that you've wired in `eventRepository`, you can replace the placeholder code in those two methods with actual database calls.
	- So make an eventRepository object and go through each method and use it 
- Task4
	- The slight difficulty with this is knowing what save returns and takes a parameter but since its a method from our eventRepository which we wired in. Our eventRepository extends CrudRepository and that tells us all the signatures we need 
- At this point when we run the application we will see nothing in the events because now it uses the database and the database is empty so we need to add some data into it

### Key shortcut
Ctril Shift R to find stuff


#### Exercise 2
- When an event is stored it remembers a Venue as a plain number like an ID so like venue = 3 with no further information
- Whenever you want to display a list of events with their venue names, the application has to fetch _all_ venues, then loop through them comparing ID numbers to find which one matches  every single time the page loads. This is inefficient and slow.
- This matching/lookup logic happens in the view and views should just show data 
- Its also quite fragile and it assumes numbering is done consistently
- We need to make a relationship between them

Part1
- Make Venue an actual Venue in event and model the relationship using annotations
Part2
- In event controller there is no need to finall venues because now event directly holds a venue so you can remove it
Part3
- Now we need to update the view so it no longer uses the array
Part4
- For this bit when it says magic of spring it means we can give a smart name to our method and spring will figure out the query we want from it 
- What we do in the event repository we make the magic query and then in the event service implementation we can change the findAll query to just use our magic one so now when we write findall the sorting is done for us !