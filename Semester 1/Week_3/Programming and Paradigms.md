- #### Introduction to Pointers
	- All the programs code and data is present somewhere in memory
	- The area of memory accessible by the program is the address space
		- Its a large array of contiguous bytes
		- Addresses are indexes in that array
		- ![](<../Photos/Pasted image 20251013120525.png>)
		- Few bits are reserved for metadata so you typically get 48 bits
		- #### Virtual note
			- This is virtual memory the address space size independent from the amount of RAM
			- Each program gets its own address space so if you context switch another program will get another address space
	- #### Program memory Layout
		- Address of a variable: The address in memory of the first byte storing that variable
		- ![](<../Photos/Pasted image 20251013120817.png>)
	- #### Addresses
		- We can use the & operator to get the address of a variable
			- ![](<../Photos/Pasted image 20251013120948.png>)
			- All this will do is print the address of the variables 0x format
- #### Introducing pointers
	- This is a variable that contains an address (possible of another variable) - this address could contain something but the point is that it holds an address
	- ![](<../Photos/Pasted image 20251013121212.png>)
	- We declare the pointer type 
	- ![](<../Photos/Pasted image 20251013121305.png>)

- #### Key feature
	- We can modify the values held at the addresses that the pointer points to
	- This is called dereferencing when we access the variable it points
	- ![](<../Photos/Pasted image 20251013121506.png>)
	- You can see here we can change vs value with the use of the pointer and not v
	- when we use this star notation we can access the value held at an address
	- If we were to print just ptr we get the address
	- #### A few more examples
		- Look over this
			- ![](<../Photos/Pasted image 20251013121713.png>)
			- In this example we are pointing addresses but if we do *ptr we can print the value at that address  
			- There is also an example of printing the values in structs using the pointer
			- the * enables you to get the value held at the address

#### Pointer Applications
- Want a function to change the value of what it gets passed as parameters
	- Cant do that because the arguments are passed by value in C
- ![](<../Photos/Pasted image 20251013122345.png>)
- When we call the function we create a stack frame inside of this frame we will make a copy of the variable x so its passed by value not reference. We make the change to x and then the stack frame is discarded.
- ![](<../Photos/Pasted image 20251013122503.png>)
- ### How do we fix this
	- We use pointers to make permanent changes in memory
	- So in stead of passing x we pass the address of x
	- ![](<../Photos/Pasted image 20251013122606.png>)
	- We pass the address of x - we make a copy and pass it to the function
	- Inside the function param is this address
	- We use the star notation to get the value at this address and we increment it
	- Since the addresses are the same this value is permanent

- #### How to return more than a single value?
	- ![](<../Photos/Pasted image 20251013122800.png>)
	- #### What is being addressed?
		- In C functions can only return one value directly but what if you want to return multiple like for both product and division?
	- The function takes two numbers to work with a pointer to store multiplication result and a pointer to store division result
	- Then we store the result into these pointers
	- #### What are the addresses of the pointers
		- We initialise two variables p and d and we use there addresses
		- The function returns multiple values by modifying variables through pointers rather than actual return
- #### Efficient function calls with large data structures
	-
		- ![](<../Photos/Pasted image 20251013123052.png>)
		- ![](<../Photos/Pasted image 20251013123157.png>)
	- #### What is this addressing
		- We are showing why passing large structs by value is inefficent and why we should use pointers instead
	- #### What is this doing
		- We create a struct with 6 doubles each of which is 8 bytes so 48 bytes
		- We create a function f that takes a large struct as a parameter and is passed by value
			- Adds 42 to the a field
			- Returns yet again another copy of struct
		- We create a struct variable
		- We call function f so we create a copy pass that to f -> then f does the update creates another copy and returns
			- x is still unchanged
		- Two full struct copies happened - 96 bytes
	- #### This is the more efficient version
		- ![](<../Photos/Pasted image 20251013123456.png>)
		- #### What this does
			- Now function f takes a pointer so only 8 bytes passed not 48
			- We dereference the pointer and . a to get the field and we change the original struct
			- Then in main we pass the address of the struct so 8 bytes is copied and the original x is modified
		- ![](<../Photos/Pasted image 20251013123524.png>)
		- 
- ### C arrays are pointers
	- Under the hood arrays are pointers
	- #### What this does
		- The first function takes a pointer to an integer or the first element in an array
		- We have the number of elements in the array
		- We use the pointer variable to access each value just brakcets
		- In main we create this array
		- We call the function and we pass array when we pass array we automatically pass the address of the first value in the array
			- negate_int_array(&array[0], 7);
		- #### Some notes
			- **Pointer arithmetic**: `ptr[i]` is the same as `*(ptr + i)`
	- ![](<../Photos/Pasted image 20251013123735.png>)
- ![](<../Photos/Pasted image 20251013123759.png>)
- Here this captures a point I made above so we can use both to do the same thing either we do pointer arithemtic
	- With pointer arithmetic say we wanted the second element we get the address of the first add 1 and we dereference to get the value. Also when we say 1 (1 refers to the size of whatever is stored in the array so here 1 is 4 bytes if it was a double it would be 8)
	-  

#### Pointers and Structures
- ![](<../Photos/Pasted image 20251013124157.png>)
- We define a struct with two integers and one integer pointer
- We create an instance of this structure variable
- p is a pointer to the address of this instance ms
- Here we show how we can access members using different notations 
- In the line before the print statement we set the value to the address of int member 2

#### Pointers Chains
- ![](<../Photos/Pasted image 20251013124241.png>)
- So here we create a value and we create a pointer to it - pretty standard
- ![](<../Photos/Pasted image 20251013124256.png>)
- But then we create a pointer to that pointer
	- ptr1 will output the address of value
	- star ptr1 will output the value itself
	- ptr2 will tell us the address of ptr1
	- star ptr2 will give us the value ptr1 stores which is the address value
	- star start will follow the chain all the way to the value 42
- ![](<../Photos/Pasted image 20251013124311.png>)
- We create another pointer to that pointer - note that this picture is not too important we only go two levels deep

#### Video 1 - Dynamic Memory Allocation
- Motivation
	- ![](<../Photos/Pasted image 20251015143549.png>)
	- #### Why do we need dynamic memory?
		- We convert a command line argument to integer
		- Then we make an array based on this size
		- #### Issue
			- Arrays need size at compile time so it needs a constant which is known but size is known at run time
			- So the motivation is we need arrays whose size we know until the program runs and Variable length arrays are problematic
			- The main problem is the VLAs are stored in a memory segment called the stack which is very limited in size if you were to put a large number you would just get a seg fault
- #### Program Memory Layout
	- ![](<../Photos/Pasted image 20251015144409.png>)
	- We see where static data is stored and its properties everything that is static just means that its known at compile time and we have a significant amount of space for it
	- While the stack is very small and in here local variables and function parameters and variable sized arrays
	- ![](<../Photos/Pasted image 20251015144535.png>)
	- Then we have the heap what goes in here are things that are things that are realised dynamically at runtime so it does not need to be known at compile time
- #### Example of the Heap with malloc
	- ![](<../Photos/Pasted image 20251015144657.png>)
	- So in order to use this space we call malloc and we declare the size so the size of the second command line argument and then multipled by the size of bytes
	- malloc will allocate this space and return a pointer to it
		- It is important to check what malloc returns because if the system runs out of memory this value can be null
	- The programmer is responsible for freeing the allocation after its done with free and the pointer
	- If this is not done you hold memory for nothing called a memory leak
	- #### What type is the pointer that malloc returns?
		- It is void* so its generic to all pointer types
- #### More on allocating memory with heap
	- ![](<../Photos/Pasted image 20251015145222.png>)
	- He makes a point that heap memory can only be accessed using pointers
	- In this example we make two pointers one whose address is in static memory as its a global variable
		- And a local variable who resides in the stack
- #### Multidimensional arrays with malloc
	- ![](<../Photos/Pasted image 20251015150014.png>)
	- We want to create a 3x2 array
	- So what we do is first creater a two level pointer and this will be held in the stack we allocate memory on the heap for firstly the rows
		- Of size 3 and each of those themselves will point to another memory location on the heap of size 2
	- We can use the original pointer to then use two brackers
	- ![](<../Photos/Pasted image 20251015150351.png>)
	- So this is what we do a is the rows b is the columns
	- We assign array to be the address of the first value in the heap of the rows. Notice how because these are pointers themselves we make them size pointer the values of the array will not be here
	- Then in the loop we run malloc three
		- Each time it will allocate 2 contiguous blocks of memory
	- ALWAYS check the return values
	- ALWAYS free 


### The C Standard Library Part 1
- String and Memory Manipulation, Console input, Math and Time


- We have been using functions from the standard library such as printf malloc atoi
- In the Linux terminal we can use man function name in a linux terminal to see the manual page 
- #### String Copy
	- What you cant do
		- ![](<../Photos/Pasted image 20251015151542.png>)
		- "hello" is stored in memory specifically read only
		- string 1 is a pointer which points to "h"
		- The second line will give value held at the address string 1 which is just the same thing so you make another pointer
	- What you actually do?
		- ![](<../Photos/Pasted image 20251015152226.png>)
			- We clarify the destination and the source
			- ![](<../Photos/Pasted image 20251015152340.png>)
			- We create a size for string3 with 10 bytes known as the buffer
			- We perform the copy
			- If the destination size is greater than the string you will get a buffer overflow
		- #### We could be safer
			- ![](<../Photos/Pasted image 20251015152519.png>)
			- We could indicate up to how many bytes we should copy 
- #### String Concatenation
	- ![](<../Photos/Pasted image 20251015152814.png>)
	- So here what we do is first for some reason he allocates space to s1 and s2 as arrays
	- Then he copies hello into both
	- Then to conncatenate the first parameter is the destination then the second the char which will be added and we can be safe and put up to how many bytes we want to do this for
- #### Format based String Creation
	- ![](<../Photos/Pasted image 20251015153251.png>)
	- sprintf works like printf but instead of printing to a screen it writes the information to a char array
	- So we identify where we want to store it and then put what we want to right
	- Then we can simply print it just printf
	- Make sure the size is large enough
- #### String length and Comparison
	- we use strlen to get the string length
	- We use strcmp to compare
	- ![](<../Photos/Pasted image 20251015153540.png>)
	- strcmp will return 0 if they match 
	- will return a negative is s1 is before s2 lexicographical order
	- will return positive if s1 after s2

#### Console input
- ![](<../Photos/Pasted image 20251015153805.png>)
- First we create variables to store the results
- We use print to tell the user to type something
- We use fgets so first we indicate the location so s then the size and then the file stream
- Same pattern for integers and floats but instead we use scan f
- The formatter and the address

#### Writing bytes to memory, Copying memory
- ![](<../Photos/Pasted image 20251015155602.png>)
- We create a buffer size of 10 
- We create heap space whose address is at pointer 1 and 2
- memset - writes the same byte value repeatdly and continutes to do this for the buffer size
- memcpy - Takes values from the source here its ptr1 and copies them into ptr2 and it continues to do this for the buffer size

### Math functions
- ![](<../Photos/Pasted image 20251015160231.png>)
- Here are some functions like ceiling square root power
- Bear in mind you need to use a special flag to invoke the compiler to build with these

#### Time
- ![](<../Photos/Pasted image 20251015160346.png>)
- Second ans mircro seconds

#### Current time
- ![](<../Photos/Pasted image 20251015160422.png>)
- This gets the time elapsed since janurary 1 1980

#### Measuring Execution Time
- What about this what is going on? 
- ![](<../Photos/Pasted image 20251015160742.png>)
- So how do we measure execution time
	- Bear in mind we define 4 timeval structs with the properties in the picture
- #### What gettimeofday() does
	- We have a struct with seconds since epoch (the date above)
	- Microseconds too
- So first if we want to print the seconds with the micro seconds since epoch we print with the formatters
- The `%06lu` format means print as unsigned long, with 6 digits, padding with zeros if needed
- To capture the the time
	- We call with start then run the loop call with stop and substract them


## File I/O and error management
- ![](<../Photos/Pasted image 20251015161700.png>)
- First we need a handle to that file using open we name it file descriptor
- First parameter is the pathname
- flags specify how the file will be used so read only , write only or both we can also indicate if the file does not exist we can create it
- We can truncate the file size to 0 if it exists
- FInally we have mode indicates file permissions - see if manual if needed

#### Reading
- Once we have that file descriptor we can access the file we can use read for example
- ![](<../Photos/Pasted image 20251015162102.png>)
- First is the descripto to read from
- the second is the address of the buffer that will recieve the content read
- The third is the amount of bytes to read
- This function will return the amount of bytes that were actually read we can use this to check for errors - if the return value is -1 its an eerror
- If it returns an amount smaller than what you thought this is not technically an error.

#### Writing
- ![](<../Photos/Pasted image 20251015162434.png>)
- Works very similar similar to read
- We need the file descriptor
- The address of a buffer containing the data we wish to write
- The amount of bytes
- write will return the amount of bytes that were actually written same rules as well for what is and is not an error
- We also have a close file which closes and we pass the file descriptor


#### Full example
- ![](<../Photos/Pasted image 20251015162732.png>)
- So we have our descriptor we pass the path 
- He makes a point that the truncating to 0 basically means that if theres anything in that file we destroy it 
- Then we write so we provide the file descriptor the buffer we are writing from here its hello world and the length of that we also do a check for length checking for error
- We exit if we cant do that and return -1
- We close the file and exit too

#### What happens in memory
- When the file is opened with its file descriptor there is some internal offset value that is set at the beginning of the file on disk
- So the file starts from that offset and after each write the offset will move to the end of what you just wrote


#### Reading from a file
- ![](<../Photos/Pasted image 20251015164916.png>)
- We assume the test file exists
	- We create a buffer to store what we read (10 bytes)
	- Open the file in read only
	- 0x0 is the permissions (not needed for reading)
	- return the file descriptor
	- Check for failure from open
- We read the first 9 bytes into buffer and it it dosent read exactly 9 we have an error
- The file offset moves from 0 -> 9 automatically

- Then we ad "/0" the null terminator into the buffer and we output

- Then we read another 9 butes into the offset and we do the same with the null termiantor
- We close the file
- I wondered on the second read do we not go over the limit but the current elements just get replaced as the file offset moves

### Random Numbers
- ![](<../Photos/Pasted image 20251015171807.png>)
- Pretty simple we just call rand and RAND max is just the largest number we can store on 32 bits
- If we want to constraint the range say 0 and 99 we use Modulo
	- ![](<../Photos/Pasted image 20251015171924.png>)
	- However if we run this multiple times we get
		- ![](<../Photos/Pasted image 20251015172053.png>)
		- This is not desirable as the sequence is the same
	- ![](<../Photos/Pasted image 20251015172138.png>)
	- This is due to the seed a given seed will always yield in the same sequence so to get variable sequences we can initialise the seed based on the current time - sometimes its good to have the same seed to have reproducible results

- #### Error management
	- The variable errno can be used to get more information about the failure of many functions of the standard library because -1 is not good enough sometimes
	- ![](<../Photos/Pasted image 20251015172451.png>)

## The C Standard Library
- strol and Stream-based File I/O
	- so strtol function is used to convert strings into numbers
	- As well as stream based file operations which are a series of functions to perform file I/O that are more high level and easier to use
- #### The problem with atoi
	- It does not detect you about malformed strings that you want to convert into integers
	- For example a number that is way too big it will just return -1 
	- If a number is way too small it will return 0
	- If you just pass a string it will return 0 and you dont know what went wrong 
- #### We use strtol instead
	- ![](<../Photos/Pasted image 20251015173758.png>)
	- It will convert the string pointed to by the first parameter into a long that is retuned.
	- We can include the base so like 10 for decial 16 for hexadeciaml 8 for octal so on
	- endptr is a pointer to a pointer to tell you where the valid number part of the string ends
	- ![](<../Photos/Pasted image 20251015174128.png>)
	- So we have the pointer to  123abc
	- Base 10 so strtol will read until base is not valid 
	- The pointer end now points to the first invalid charachter if its fully valid then endptr will point /0
	- #### Quick realisation
		- 123abc is evaluated to the address itself and is stored in read only it may look weird if you were to print star str it would just print 1 while if you printed str it prints the full thing
	- If errors happen errno is set to erange and the functions long_MIN which means underflow and Long_MAX which means overflow
	- Example
		- ![](<../Photos/Pasted image 20251015174911.png>)

- #### Stream based file I/O
	- ![](<../Photos/Pasted image 20251015175157.png>)
	- When you want to read or write data not text from or to a file inC especially like structs or array you use fread() and fwrite() these move raw bytes
	- ![](<../Photos/Pasted image 20251015175617.png>)
	- We have a pointer to a buffer where we either read from or write to
	- size in bytes of the item you want to read/write
	- nmemb - number of items to read/write
	- stream the file stream from fopen
	- #### Example
		- items_read = fread(buffer, 4, 3, file_ptr);
			- Read 3 items each 4 byes from file ptr and store in buffer
			- the file offset will move too
- #### Big example
	- ![](<../Photos/Pasted image 20251015180217.png>)
	- We have a pointer to the string - alphabet above
	- We create pointers to file streams
	- We have a buffer to read from
	- f1 = fopen("test-file.txt", "w");
		- - Opens (or creates) the file for **writing only**.
			- `"w"` means:
		    - If the file exists, **truncate it** (clear it).
		    - If it doesn’t exist, **create it**.
		    - if it fails returns null
	- We then write the entire alphabet string to the file
	- We close the file and then we read that same value

- ![](<../Photos/Pasted image 20251016130245.png>)
- ![](<../Photos/Pasted image 20251016131802.png>)- The order of place holders determined the ordering
- so first decimal then hello then world then x
- the formatter will print the first argument after the formal string as a deciaml
- ![](<../Photos/Pasted image 20251016132924.png>)
	- Silly me
- ![](<../Photos/Pasted image 20251016132951.png>)
- ![](<../Photos/Pasted image 20251016133030.png>)
	- We run the read three times so the offset moves ghi
- ![](<../Photos/Pasted image 20251016133154.png>)
	- Option does it on the stack - fixed at compile

- ![](<../Photos/Pasted image 20251016133331.png>)
- Same principle with the read I thought it would print the length that parameter tells the write how many bytes to to write

- ![](<../Photos/Pasted image 20251016133519.png>)
- The first address is the first element itself so I miscounted and then some how 52 translates to 4c on the end
	

