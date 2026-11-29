
#### Video 1 Triggers
- What is a trigger?
- How can we create one?
- The events associated with them? - In
- Differenece between new and old oldified
- Calling multiple triggers
- Being able to call a procedure

#### MySQL Triggers
- A tigger is a stored program that is invoked automatically in response to an event
- The events are INSERT, UPDATE and DELTE
- Triggers are run before or AFTER the SQL query is executed
- Triggers provide another way to check the integrity of data
- Triggers can be used to run scheduled tasks
- Triggers are often used for auditing data changes in tables
#### Showing and dropping them
- ![](<../Pasted image 20251028084651.png>)
#### Template for triggers
- ![](<../Pasted image 20251028084725.png>)
- Has to be those 3 commands.
- We can include multiple statements within the begin and end

#### New and Old modifiers
- To distinguish between old data and the new data we have NEW and OLD modifiers
- ![](<../Pasted image 20251028084914.png>)
- When we say old I mean the records values before the change
- When I say NEW I mean the records value after the change
- #### Quick way to remember
	- Is memory is arriving so insert we use new
	- Is memory is leaving OLD exists
	- Update uses both as data is being modified

- #### Create trigger (An auditing example)
	- ![](<../Pasted image 20251028085239.png>)
	- We create a trigger before any UPDATE on the customers table
	- Runs once for each row being updates
	- Inserts a record into the customers audit table
	- Records what the data look like before the change 
	- Set action labels what operation happened so this record was created because someone updated a customer
	- changedat captures the timestamp of when it happened
	- ![](<../Pasted image 20251028085751.png>)
	- An update like this is what causes the trigger to run so the trigger finishes and then the actual UPDATE happens
	- ![](<../Pasted image 20251028091519.png>)
	- We count how many rows are in WorkCenterStatus
	- Then if row count is greater than 0 theres already a totalcapacity
	- so update it by adding to the total
	- Otherwise insert a new record into WorkcenterStats the new capacity
	- What this is doing is maintaining a running total in a separate summary table that tracks the combined cacpacity of all workers
		- This is bettern than doing SUMS all the time its an optimization
- #### After Insert
	- ![](<../Pasted image 20251028092048.png>)
	- This creates reminders for members who did not provide their birth date
	- When someone inserts a new member into the members table after the insert completes the trigger checks if the new birthdate is null and if it is then it will automatically insert a reminder
- #### Before Vs After
	- Before triggers are useful to update or validate record values before theyre saved to the database
		- You can prevent the update if validation fails
		- SIGNAL SQLSTATE 45000 - this will prevent the update
	- After triggers are for actions that depend on the completed operation 
		- Use them when you need system generated values like auto increment IDs or timestamps that only exist after the record is saved
	- 95% of triggers are before triggers
- ### DELETE with BEFORE and AFTER
	- The delete trigger works in the same fashion as the insert and update but you do not have access to the NEW modifier
	- Before is useful here to check the DELETE is valid
	- AFTER is useful for auditing so copying the deleted record to an archive table with the user_id that deleted that record
- #### Multiple Triggers
	- You can call multiple triggers by using the KEYWORDS FOLLOWS or PRECEDES
		- FOLLOWS allows the new trigger to activate after an existing trigger
		- PRECEDES allows the new trigger to activate before an existing trigger
		- Hence you can daisy chain triggers
- #### Example
	- ![](<../Pasted image 20251028093056.png>)
	- So the before_products_update trigger will run first then before_products_update_log_user will run
- #### Procedures
	- Having one trigger call another and so on can get confusing 
	- Its more useful to get the trigger to call a procedure so all the complex logic is in one named testable procedure
	- Example
		- ![](<../Pasted image 20251028093532.png>)
- ### Big example 
	- So he uses the php software and goes on a customer table and we are interested in the credit limit 
	- We want to record the previous credit before anyone updates the credit limit and we also want to record the date when this occured
	- In order to do that he creates another table to record the changes that occurred
		- ![](<../Photos/Pasted image 20251028094036.png>)
		- So he creates his table to store this
	- Next he creates a trigger
	- ![](<../Photos/Pasted image 20251028094637.png>)
	- For some reason he changes the delimeter and the <> is just another way of sayign !=
	- SO he then goes to the table and attempts to make a change to see if it worked
		- ![](<../Photos/Pasted image 20251028094900.png>)
		- Just an error in his updatedDate field it should be updateDate

### Video 2: Stored Procedures Part 1
- What are they
- How can we can call create delete them
- Use IN and OUT to pass arguments and return from procedures
- Updating procedures in MYSQL is not possible so you would have to drop and recreate it but php myadmin does let us
- #### Sample data for this video
	- ![](<../Photos/Pasted image 20251028095626.png>)
	- So what he does first is imports this sample database into the php admin system
	- He gets the mysql console open and then runs
		- ![](<../Photos/Pasted image 20251028095841.png>)
	- Then its imported into the php system so you can view it
	- #### What I should know
		- ![](<../Photos/Pasted image 20251028100011.png>)
		- Its also important to spot why this is wrong if you take a look at the brown field we have three browns but the last names are not ordered
		- When you order BY with multiple fields like we are doing because we have a semi colon after the first instruction so contactLastname ASC; the SQL is terminated
		- We also did not need ASC here as if we put ORDER BY with nothing it will order by ascending by default
		- ![](<../Photos/Pasted image 20251028100612.png>)
		- This is the correct way
	- ### Something to notice
		- ![](<../Photos/Pasted image 20251028100724.png>)
		- We simply do a select from and we can see for example customer 103 has 3 amounts
		- ![](<../Photos/Pasted image 20251028100824.png>)
		- This is something similar that I have done in the past so we apply the sum amounts to each customerNumber
		- ![](<../Photos/Pasted image 20251028100952.png>)
		- In this image we just added a order BY he makes a point that this had become quite complicated compared to the first
		- SQL statements can become very complex by the use of subqueries and so on
		- HENCE it is useful to create procedures for multiple commonly required SQL statements
			- We create the complex queries and then make an easy way to call these queries thats why need stored procedures
	- #### Stored procedures
		- This is a segment of declarative SQL statements stored inside the MYSQL Server
		- Once you create and save the stored procedure you can invoke it by using the CALL statement
		- Stored in the database copied to cache when first called
		- Remains in the cache for duration of that session saving time having to recompile
	- #### Parameters and Flow Control
		- WE can pass arguments
		- It supports flow control
			- ifs fors
		- A stored procedure can call another procedure
	- #### Advantages of Stored Procedures
		- Minimises bandwidth
			- A client does not need to send multiple SQL statements just the name of procedure and any parameters
		- Consistency
			- Multiple applications can use the stored procedure rather than creating varying different SQL statements to achieve the same thing
		- Security
			- A database grant the appropriate privileges so they can access specific stored procedures
	- #### Disadvantages
		- Requires additional resources
		- Its difficult to debug stored procedures
		- Requires a specialised skill set
- Now we discuss the syntax of a stored procedure and then how to implement it


#### Creating a Stored Procedure
- ![](<../Photos/Pasted image 20251028102229.png>)
- We need to change the delimiter so that we can pass the whole stored procedure to the server as a single statement
- We use // here and should avoid using backslash as this is escape in SQL
- Notice when we are done with all of our statements after END we have //

- #### Big example
	- He goes to the routine section 
	- This is what he makes originally 
		- ![](<../Photos/Pasted image 20251028102939.png>)
		- Then this appears in Routines and click execute on it
		- However he gets this particular error
			- ![](<../Photos/Pasted image 20251028103041.png>)
			- So he changes the configuration of his server to allow more room for procedures these are instructions to do this if my configurations are similar to his
				- ![](<../Photos/Pasted image 20251028103218.png>)
				- the config file is named my.cnf
				- He also made an error with naming one of the columns payment it was actually amount
- ### How do you delete a Stored Procedure
	- ![](<../Photos/Pasted image 20251028103502.png>)
	- The answer is C because since when we delete the procedure we are not passing anything to it - this always applies even if it has a parameter in it

- #### Stored Procedure Parameters
	- Parameters make the stored procedure more flexible and useful
	- In mySQL a parameter has one of three modes IN, OUT or INOUT
		- IN (input only)
			- Data flows into the procedure only so the procedure recieves a value but cannot send anything back through this parameter
			- Example
				- Example: CREATE PROCEDURE GetCustomer(IN customerId INT)
				- You pass a customer ID to the procedure, it uses that value internally, but the customerId parameter itself doesn't change or return anything.
		- OUT
			- Data flows OUT of the procedure only. You dont pass a value in or its ignored.
			- The procedure sets this parameters value and returns it to the caller
			- Example
				- Example: CREATE PROCEDURE GetTotalOrders(OUT totalCount INT)
					You don't pass anything in for totalCount. The procedure calculates it and sends the result back through that parameter.
		- INOUT
			- Data flows BOTH ways. You pass a value in, the procedure can modify it, and the modified value comes back out.
			- You pass in the original price, the procedure applies the discount and modifies that same price variable, and the discounted price comes back out through the same parameter.
		- By default IN is assumed
- #### More examples
	- ![](<../Photos/Pasted image 20251028104649.png>)
	- Relatively simple we pass the date in and thats it we dont return or pass any values back
	- #### With PHP
		- ![](<../Photos/Pasted image 20251028104927.png>)
		- We put tot amount in the name field there and then when we run it we pass a value into tot_amount
		- In SQL this would be
			- ![](<../Photos/Pasted image 20251028105043.png>)
	- ### OUT Example
		- ![](<../Photos/Pasted image 20251028105114.png>)
		- So here we want to count how many times a surname appears
		- We get a count of lastname 
		- Put it into total
		- where the lastname is equal to the surname
- #### Video 4
	- In this video he explains how we can create a procedure that uses two select statements. The procedures uses two variables one to get something IN and one to get something OUT
	- End with flow control and cursors
	- ![](<../Photos/Pasted image 20251028110132.png>)
	- ![](<../Photos/Pasted image 20251028110324.png>)
	- So what does this do well first it sums all the amount of each customer that are greater than the inputted total amount 
	- Then the second bit grabs the total of all of them and outputs it

#### IN OUT example
- ![](<../Photos/Pasted image 20251028110534.png>)
- We have set counter which comes in with a value gets modified and goes back out
- then inc which is just an input value for how much to increment by
- We create a session variable call setcounter with it and how much to increment by
- Then we select it and see the change
- We use @ symbol to represent that its a variable 

#### Altering a Stored Procedure
- MySQL does not have any statement that allows you to directly modify the parameters and body of the stored procedure
- To make such changes you must drop and re create the stored procedure using the DROP PROCEDURE and CREATE PROCEDURE statements
- However MYSQL Workbench, or what we use phpAdmin does offer this
#### Variables in MYSQL
- To declare a variable you use the DECLARE keyword
- The name of your varaible
- Then you specify the data type
- Then the default value (if you omit DEFAULT the value will be NULL)
- To assign a value to a variable use the SET keyword
- You can also assigned the result of a query to a variable using SLECT INTO
- Some examples
	- ![](<../Photos/Pasted image 20251028111439.png>)
	- ![](<../Photos/Pasted image 20251028111457.png>)
	- #### Select INTO example
		- ![](<../Photos/Pasted image 20251028111726.png>)
		- Here we make a variable first we do the query and oddly we put INTO before the FROM
		- Then we select for it to show
	- #### SQL Syntax for showing the Stored procedures
		- ![](<../Photos/Pasted image 20251028111954.png>)
		- information_schema is a standard schema that contains metadata about your database
		- It stores info about your database
		- routines stores info about stored procedures and functions
		- #### Other useful things
			- - `information_schema.tables` - Lists all tables
			- `information_schema.columns` - Lists all columns in tables
			- `information_schema.views` - Lists all views
			- `information_schema.parameters` - Lists parameters for procedures/functions
	- #### A point 
		- He makes a copy of the database that we have been working on and making routines
		- When we click on that database and go to the routines section we see that our routines are not there
	- routines for all databases are stored centrally in the same database and the association is created by using routine schema fields

- ### Flow control
	- ![](<../Photos/Pasted image 20251028112644.png>)
- #### Simple example
	- ![](<../Photos/Pasted image 20251028112741.png>)
	- ![](<../Photos/Pasted image 20251028112859.png>)


### MySQL Cursor
- A cursor allows you to iterate through a record set within a stored procedure
- Its read only so you cant update the data in the table
- Its Non-Scrollable which means it works in a linear fashion so you move from the start to the end
- Asensitive pointing to the actual data so by reference and not making a copy first

#### Example
- ![](<../Photos/Pasted image 20251028113304.png>)
- We have emailList which we will use to build a list of emails of up to 4000 charachters
- We have a flag finished to track when we have processed all rows (0 = not finished)
- emailAddress is a temp variable to hold each email as we loop
- Then we declare our cursoe named CurEmail
- This will iterate through all emails in the employees table

#### Need to declare the NOT FOUND HANDLER
![](<../Photos/Pasted image 20251028113837.png>)
- A Handler is special code that runs when a specific condition occurs
- NOT FOUND is trigeered when the cursor has no more rows to fetch
- CONTINUE HANDLER = after handling the condition continue execution so dont stop
-  we set finished to 1 to stop looping
- If not we open the cursor and execute the select query think of it as the cursor being read to fetch rows
- getEmail is the reference for the loop so we can use it later
- We get the current email and put it into the emailAddress variable we have
- After each fetch cursor automatically moves to the next row
- We check if we are done
- We leave using the label we made
- Then we basically append to emailList we concat the current emailaddress with ; to email list
- Then we close
- ![](<../Photos/Pasted image 20251028114456.png>)

![](<../Photos/Pasted image 20251028120541.png>)
We are making a proecdure not trigger so we dont use OLD

![](<../Photos/Pasted image 20251028120631.png>)
My asnwer would try to update the entire table not just the newly inserted row
Since we are modifying the row being inserted we use BEFORE INSERT + SET NEW
![](<../Photos/Pasted image 20251028121127.png>)
In this example We check if birthdate is NULL and then we insert into a different table called reminders when someone inserts into a memebers table so we use AFTER INSERT + INSERT INTO


	