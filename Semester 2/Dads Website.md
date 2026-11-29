- Using react when I ran the commands to set up a react app I realised the structure for an MVC architecture was not there
- That is because react is only the View by design

- #### React app architecture
	- Not sure what architecture react apps use
	- Can vary on project size
- #### Architecture chosen for small project
	- components/
		- This is like the view layer and it is divided
		- Feature folders
			- home/ or login/ these contain the high level components that act as pages or major sections of the site inside as well you can have tests
				- ![](<Photos/Pasted image 20260228115231.png>)
			- - shared/ Atomic or molecule componets small reusable UI pieces like button Card Buttongr oup so on
	- context
		- This foldern handles global state management
		- React context files to share data without prop drilling
	- hooks
		- Custom react hooks that encapsulate complex logic
		- A hook to handle data fetching 
	- services/
		- API layer so like predefined functions to communicate with backend APIs
			- An `api.tsx` file containing a function like `fetchProducts()` which uses `fetch` or `axios` to get data from a server.
- hooks use react features and this is what components call
- A component will never call a service but a hook
- Hook calls a service
- For example
	- The service just retirns a piece of data once a hook uses usestate to hold that data so that when the data rrives, React knows to re-render the screen and show the new information
	- Hooks manages variables like isloading or error 
	- The synchronises the lifecycle so it decides when the service should be called

- How its currently running
	- Browser loads index.html
	- index.html requests main.tsx
	- main.tsx imports react and App.tsx
	- React injects finished UI into <div id = root>
	- index -> main -> App

- What goes in App.tsx
	- The components that I create will be imported in App.tsx the actual logic for them will go in the components folder

- Now I need to know the actual structure fo the page

Cors error
- **The lesson:** When you see a CORS error, always verify your server is actually running and reachable first — a lot of time gets wasted debugging CORS config when the server simply isn't listening where you think it is.
	-In my case it wasnt even running as windows has port 5000 locked and it was responding instead of my server


Selling a billertera fisica - its your wallet which is not in on the internet its physical its not a decentralised exchange - thats the product they are selling

Values? - He needs to send them to 

lezulat - Name of company

learn more section

I need advantages
- Why the card over binance how the technology works more information over it!
