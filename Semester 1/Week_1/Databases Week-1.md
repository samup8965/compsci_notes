- ### Introduction to Data Management and Databases
	- #### What is a Database?
		- A structured collection of meaningful data
	- #### What is Data?
		- Meaningful Information
	- Abstract overview we have a DBMS system which just means Database Management system
		- ![](<../Photos/Pasted image 20250930145309.png>)
	- DBMS - Software for creating and maintaining a DB
	- Broader Overview
		- ![](<../Photos/Pasted image 20250930145446.png>)
		- Database System is the DBMS software with the data itself

#### SQL vs NoSQL
- So SQL comes from sequel which is Structured English Query Language
- This is the standard computer language for relational database management and data manipulation
- Most relational databases support SQL
- Some implementations
	- MySQL
	- PostgresQL
	- Oracle Database
	- Microsoft SQL server

- NoSQL is Not only Structured Query Language
	- Does not follow all of the rules of a relationsal database
	- Typically very large databases which are prone to performance issues
	- Seen as modern

#### Types of DB language
- Three different kinds of DB languages
	- DDL - Data Definition Language
	- DML - Data Manipulation Language
	- (D)QL - Data Query Language
- #### More on DDL
	- ![](<../Photos/Pasted image 20250930145935.png>)
- #### More on DML
	- ![](<../Photos/Pasted image 20250930150018.png>)
- #### More on DQL
	- ![](<../Photos/Pasted image 20250930150043.png>)
- All of these are forms of SQL it is the broad category

## Database Management Systems (DBMS)
- What is one?
	- We can use a diagram to describe it
	- ![](<../Photos/Pasted image 20250930150242.png>)
	- On the left we have a database and on the right we have a user
	- The DBMS is how we communicate with the database
	- The DBMS is defined for its ease of use and in the course we will use MySQL workbench

- Another view of it
	- ![](<../Photos/Pasted image 20250930150505.png>)
- ### Definition of DBMS
	- It is a software package designed to define manipulate retrieve and manage data in a database
- #### Why do we need a DBMS?
	- We are asking why can we not just access the database itself?
		- Computers can quickly answer lots of questions faster than ourselves 
		- Some questions we want to know can be quite complicated
		- Humans are easily overwhelmed with information
		- Automation is the key to efficiency
		- A DBMS in general is better than manual processes
- ### From a Software Engineering view why?
	- We could create our own DBMS however
		- It is hard and costly to engineer
		- Not cost effective to develop each piece of software from scratch
		- Not cost effective to develop each piece of software in a bespoke way

#### Typical DBMS Functionality
- Define
	- We can define a particular DB in terms of data types structures and constraints
- Construct or Load
	- We can construct or load the intial database contents on a secondary storage medium
- Manipulating
	- We can manipulate the database retrieveal, modification and accessing data
- Processing and Sharing
	- By a set of concurrent users and application programs

- Can summarise these as CRUD

#### Why DBMS and not use Files
- ![](<../Photos/Pasted image 20250930151757.png>)
- Explains scenarios when this can be tedious and not efficient
- ![](<../Photos/Pasted image 20250930151846.png>)
- This is more efficient but of course what about the security concerns?
	- This is why Database security is important and we can restrict access depending on the user

- #### Levels of abstraction in DBMS
	- ![](<../Photos/Pasted image 20250930152016.png>)
	- How data is stored?
		- Like hashing B+ trees are used
	- Logical Level
		- The information and data stored in the form of tables
		- Stores the relationship among data entries
		- No information on what a user views
	- View level
		- The user interacts with the system with the help of a GUI
		- Not aware of how or what data is stored
		- View in the form of Rows and Columns

#### Database Security
- Not covered too in depth as it will be covered in other modules
- So what is it?
	- Tools designed to establish and preserve database: integrity, Availability and Confidentiality
- #### There are 3 main commonly accepted Security goals in Databases and need to protect from the loss of them
	- Loss of integrity - Information should be protected from improper modifications
	- Loss of Availability - Loosing the ability to access the database
		- Someone could lock you out of your own database
	- Loss of Confidentiality - Protecting the database from unauthorised disclosure
		- Restricting people who should not see some data

### Why is it important
- An organisations reputation financial status legal compliance and general functionality

#### Common types of Threats
- Insider threats - People in the company who worked their and stole data or disclosed data
- Backup Attacks - So when databases are being updated they can be vunerable to attack
- Inserting Malware into a Database
- SQL / NoSQL Injection attacks - Very common

#### How do we prevent it?
- ![](<../Photos/Pasted image 20250930153655.png>)