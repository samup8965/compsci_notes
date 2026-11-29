
- Learning to use the Python contraint module to solve Constraint Satisfaction Problems
- This lab has two parts with different purposes
	- Practice converting English descriptions into CSP format
	- Understand the limitations of CSP solvers
- I need to test with
	- python3 ./constraintsLab.py


- Task 1: The logic Puzzle
	- Four travelers (Claude, Olga, Pablo, Scott) returning from four destinations (Peru, Romania, Taiwan, Yemen) at four different times (2:30, 3:30, 4:30, 5:30).
- Constraints
	- No two travelers depart at the same time
	- No two travelers return from the same destination
- Special constraints or Axioms
	- Olga leaves 2 hours before the Yemen traveler
	- Claude leaves at either 2:30 or 3:30
	- The 2:30 departure is from Peru
	- Yemen departure is before Taiwan departure
	- The four travelers are: Pablo, the Yemen traveler, the 2:30 person, and the 3:30 person (this means Pablo isn't from Yemen and doesn't leave at 2:30 or 3:30; Yemen traveler doesn't leave at 2:30 or 3:30
- What I need to do?
	- Function signature Travellers(axoimList, extrapairs)
		- `axiomList`: A non-empty list of numbers 1-5 indicating which axioms to apply
		- `extraPairs`: A list of tuples like `('olga', '2:30')` or `('olga', 'peru')` that add extra constraints
	- Time variables: `t_claude`, `t_olga`, `t_pablo`, `t_scott`
	- Destination variables: `d_claude`, `d_olga`, `d_pablo`, `d_scott`