# AI Activity 1

## Running the Code Locally
This project uses standard Python libraries. No external packages (like pip installs) are required.

1. Open a terminal in the root directory of this project.
2. To run the automated test suite, execute:
   `python -m unittest test_assignment.py`
3. To view the step-by-step solution for the Water Jug Search problem (Question 2), you can add the following to the bottom of `q2_search.py` and run it:
   ```python
   if __name__ == "__main__":
       problem = WaterJugProblem()
       goal = BREADTH_FIRST_SEARCH(problem)
       print_solution(goal)