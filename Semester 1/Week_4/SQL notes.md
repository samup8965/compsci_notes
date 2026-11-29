
Wildcard % means any number of characters
Sam% means starts with sam

__ means exactly one charachter so S_m accepts Sam Sim so on

To check if something actually exists you do IS NOT NULL

to return something in a sorted fashion you use ORDER BY at the end 

If you want to control the ascending or descending property so ORDER BY column name ASC/DESC

#### What is aggregation
- It means combining multiple rows of data into a single result usually by an aggregate function like
	- Count
	- SUM
	- AVG
	- MIN
	- MAX
- The grouping lets you apply those aggregate functions per category rather than the whole table
- So it will apply the aggregate function to each group
- You can also add filters before grouping so a where statement before you group
	- ![](<../Pasted image 20251027145155.png>)
- After grouping you can do where you only show the results that meet a certain criteria
- ### More depth in Group BY
	- Suppose we have
	- ![](<../Photos/Pasted image 20251028115242.png>)
	- When we do group by what this will do is create piles of rows with that property
	- So here
	- ![](<../Photos/Pasted image 20251028115310.png>)
	- We will make piles of rows with the same group in this case its department notice how they all have the same department
	- Then it collapses each group into one row and calculates aggregates
	- ![](<../Photos/Pasted image 20251028115410.png>)
	- You cannot select indivdual row details like name because each group has multiple names
- ![](<../Pasted image 20251027145230.png>)
- #### Example
	- Show which customers have placed more than 2 orders, with a count of their orders sorted by count
	- ![](<../Pasted image 20251027150020.png>)
- #### Multiplying
	- Take two columns like select unit_price * quantity AS revenue for example
		- ![](<../Pasted image 20251027150855.png>)
- #### Another aggregation example
	- Show which product categories have an average price above 10 dollars with the average price sorted highest first
		- ![](<../Pasted image 20251027151546.png>)
- #### Joins
	- List the attributes you want but also specify the table 
	- Then from the table you are originally at
	- The type of join you with the table
	- On the two field that connect
	- ![](<../Pasted image 20251027153249.png>)
	- ![](<../Pasted image 20251027153928.png>)
	- In this example here I could have done o.id and o.order_date  and then in the from section done FROM orders o
	- Same for customers
	- ![](<../Pasted image 20251027160026.png>)
	- #### Example 12
		- ![](<../Pasted image 20251027161815.png>)
		- I use just first name to identify the customer
		- Then I count the order_id 
		- Then I do left join as I need all the customers even those who do not have an order hence customer is on the left and order on the right
- ![](<../Pasted image 20251027162251.png>)
	- ![](<../Pasted image 20251027164739.png>)
	- In group by I group multiple rows into one by merging the id and the name
	- ![](<../Pasted image 20251027171546.png>)
	- For question 14
		- I need to get the employee first and last names the product name and order quantity
		- The only way to link employee to connect is through employee -> order -> order_details
		- So I start with orders link emoloyee
		- Then I link orders with order details
		- Then I link order details with product
		- I can check the year with order data and e.job_title
		- Order by and done trick is which tables to navigate to link them together




#### Subqueries Week 4 tasks
- ![](<../Photos/Pasted image 20251029122931.png>)

##### 15
- ![](<../Photos/Pasted image 20251029124610.png>)
- Pretty self explanatory

#### 16
- My version 
	- ![](<../Photos/Pasted image 20251029130252.png>)
- ANother answer
	- ![](<../Photos/Pasted image 20251029130329.png>)
- #### Some differences to note
	- In my version the subquery runs once and returns a list of all customer IDs
	-  my subquery does not know or care about the outer query it just produces the list then mainquery checks is this id in that list
	- #### EXISTS
		- The database goes through each customer one at a time individually it is correlated subquery
		- exisits is better because it stops as soon as it find one match  imagine if we had a list of millions

#### 17
- ![](<../Photos/Pasted image 20251029132900.png>)
- Attempt one the issue is I go line by line I dont calculate the total for the order
- ![](<../Photos/Pasted image 20251029134001.png>)
- First of all you almost treat these subqueries as join in away because in the inner queries we reference different tables
- First we just return the id and the date from the orders table
- Then we calculate the sum so total order for each order id now we only return if
	- Now notice how we have a select query within the from this confused me but this is known as a derived table -> the key here is that this runs first 
	- #### Why do we need a derived table
		- Well we need a table where we have all the totals specified so that we run AVG on it
		- so we create this table using GROUP BY and return it to the select
		- Note derived tables need there alias otherwise they do not work
#### 18
- ![](<../Photos/Pasted image 20251029141059.png>)
- Above I show an incorrect solution because i didnt read purchase 
- This is one way to note originally I did 
	- ![](<../Photos/Pasted image 20251029141434.png>)
	- A subquery cannot return multiple columns I need to either use exists or in or some comparison I need conditions however conceptually the idea makes sense and if you look at the one above its almost similar
	- Here is the real correct answer taking into accountthe purchase order route
		- ![](<../Photos/Pasted image 20251029142556.png>)
	- ### NOTE
		- In the lab model answer he gives you
			- ![](<../Photos/Pasted image 20251029142634.png>)
			- These both give the same result 
- #### 19
	- I needed to reason about this one before actually doing it
	- The key insight is that the same product can have different prices in different orders
	- Suppose in a bulk buy we have a discount so thats how that works
	- #### Logic breakdown
		- For each product I need to calucate its average selling price across all orders
		- Then I can compare each order to this average selling price
		- then return the orders
	- Lost on this one need to ask someone for help
	- The question needs to be when looking at the unit price of a product across different orders they seem to be the same regardless of it being in order 30 or 31 but the question implies that theyre differet
	- The where clause in this statement confuses me we product_id = od.product_id what is the technical here as product_id is not reffering to a table

- UNION example
	- ![](<../Photos/Pasted image 20251029151740.png>)
	- You’ll get all customers and employees in a single list, and `UNION` removes any **exact duplicates** across both (e.g., if the same person appears in both tables with identical info).
	- ![](<../Photos/Pasted image 20251029152206.png>)
	