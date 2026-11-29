- ![](<../Photos/Pasted image 20251102130129.png>)

You can either make your procedure in SQL that way you practice the delimiter stuff but one thing to note is that once you make it. It will be stored in the procedures tab so you do not need to make it on every call
Another thing I got this type of error for the first question
- ![](<../Photos/Pasted image 20251102133313.png>)
- The types do not match so you need to change it in the routines section. 
- The solution for the first is quite simple so I have not mentioned it

For the last one just bear in mind if you decide to declare the variable inside the function which is fine you need to select again to return
![](<../Photos/Pasted image 20251102135015.png>)


- ![](<../Photos/Pasted image 20251102135148.png>)
- #### 4
	- Originally I thought this meant return a list of customers who come under low medium high but in reality it just returns low medium or high for some customer id and you need to categorise them
	- ![](<../Photos/Pasted image 20251102140753.png>)
	- Couple of things with this one we use a order count local variable to first get the count of a customer
	- Then we proceed with the if statements
	- Notice how we use SET to assign values to varaibles 
	- Also notice the semi colons after the declaration
		- After each block of code really and inside the if statements so whenever a block finishes
- #### 5
	- Here we can use the update keyword to permanently update a table
	- Use the key word update and the use set of the field you want
	- The condition that has to be met so that the update is completed
	- We can also use row_count to return which rows were affected
	- ![](<../Photos/Pasted image 20251102142634.png>)
- #### 6
	- We need to take a product id and grab the corresponding list price -> put that in a variable
	- Calculate a new price by adding a markup which means increase to the current price
	- Once we have that calculated new price we return it by update the table to that new price
	- Returning that new price
	-
	- Quick one on decimals 
		- ![](<../Photos/Pasted image 20251102143533.png>)
		- ![](<../Photos/Pasted image 20251102144743.png>)
		- I grab the list price corresponding put into price
		- Then change price
		- then make the update
		- To return the value
			- ![](<../Photos/Pasted image 20251102144850.png>)
			- I pass the value with an assigned value 
			- Then select it
- ![](<../Photos/Pasted image 20251102150839.png>)
- #### 7
	- We need to go through all products in the database
	- Check if each products stock is below its reorder level
	- Generate a report showing only products that need restocking
	- #### Why is this hard
		- We need to process multiple rows at a time so we need to loop through each product
		- we need somewhere to collect the products that need restocking
		- We need to know when to stop so detect when we have checked all products
- ![](<../Photos/Pasted image 20251102151634.png>)
- We have a flag to track if we have processed all products
	- Then the others just hold data from each row as we process
- ![](<../Photos/Pasted image 20251102151711.png>)
- We use Cursor as a pointer to go through query results row by row so this selects all active products but does not process them yet
- ![](<../Photos/Pasted image 20251102151813.png>)
- When the cursor runs out of rows it will set done to true
- ![](<../Photos/Pasted image 20251102151858.png>)
- We create a temporary table to store products that need restocking
- ![](<../Photos/Pasted image 20251102152031.png>)
- Activate the cursor
- ![](<../Photos/Pasted image 20251102152104.png>)
- Here we start the loop and put the cursor values into our varaibles
- Check if we are donw
- Check if the current level is less than the reorder
- ![](<../Photos/Pasted image 20251102152226.png>)
- Clean up

#### 8
- We want to create a new order in the database
- Validate that the employee and customer exist before creating the order
- If any thing goes wrong undo everything so do not leave partial/broken data
- Return either the new order ID or an error message

- #### Key challenges
	- Data integrity -> ensuring the database stays consistent even if something fails
	- Error handling -> catch and handle problems gracefully
	- Validation -> checking prerequisites before making changes

- #### Some new concepts
	- ![](<../Photos/Pasted image 20251102160924.png>)
	- A transaction is like editing a document 
		- You make changes so edits
		- If everything looks good you commit
		- If something goes wrong you rollback which means you cancel and all changes disappear
	- ![](<../Photos/Pasted image 20251102161108.png>)
	- - If **ANY** SQL error happens anywhere in the procedure, this code runs automatically
	- It's like a `try-catch` block in programming
	- `EXIT` means after handling the error, the procedure stops (exits)
	- `SQLEXCEPTION` catches any SQL error (syntax errors, constraint violations, etc.)
- #### The solution
	- ![](<../Photos/Pasted image 20251102161604.png>)
	- ![](<../Photos/Pasted image 20251102161649.png>)

#### 9
- We want to create a procedure that can sort products by any column the user specifies 
- The column name and sort direction are provided as parameters
- The SQL query is built dynamically at runtime (not harcoded)


- #### Dynamic SQL
	- ![](<../Photos/Pasted image 20251102162026.png>)
	- We can then add to this by simply concatenating another string which is an execution to the sql
	- ![](<../Photos/Pasted image 20251102162145.png>)
- #### Prepare
	- This takes SQL string and compiles it into an executable statement
	- It checks if the SQl syntax is valid so like a compiler
- #### EXECUTE
	- Runs the compiled statement 
- #### DEALLOCATE PREPARE
	- Frees up the memory used by the prepared statement
	- Like closing a file after you are done with it
- ![](<../Photos/Pasted image 20251102162407.png>)