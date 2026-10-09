from collections import deque

class Node:
    def __init__(self, state, parent=None, action=None):
        self.STATE = state
        self.PARENT = parent
        self.ACTION = action

class WaterJugProblem:
    def __init__(self):
        self.INITIAL = (0, 0, 0)
        self.capacities = (12, 8, 3)

    def IS_GOAL(self, state):
        return 1 in state

    def ACTIONS(self, state):
        actions = []
        for i in range(3):
            # Fill
            if state[i] < self.capacities[i]:
                actions.append(("FILL", i))
            # Empty
            if state[i] > 0:
                actions.append(("EMPTY", i))
            # Pour
            for j in range(3):
                if i != j and state[i] > 0 and state[j] < self.capacities[j]:
                    actions.append(("POUR", i, j))
        return actions

    def RESULT(self, state, action):
        state_list = list(state)
        act_type = action[0]
        
        if act_type == "FILL":
            idx = action[1]
            state_list[idx] = self.capacities[idx]
            
        elif act_type == "EMPTY":
            idx = action[1]
            state_list[idx] = 0
            
        elif act_type == "POUR":
            src, dest = action[1], action[2]
            amount = min(state_list[src], self.capacities[dest] - state_list[dest])
            state_list[src] -= amount
            state_list[dest] += amount
            
        return tuple(state_list)

# Implementation of Figure 3.9 from AIMA
def BREADTH_FIRST_SEARCH(problem):
    node = Node(problem.INITIAL)
    if problem.IS_GOAL(node.STATE):
        return node
    
    frontier = deque([node]) # FIFO queue
    reached = {problem.INITIAL}
    
    while frontier:
        node = frontier.popleft() # POP(frontier)
        for action in problem.ACTIONS(node.STATE):
            child_state = problem.RESULT(node.STATE, action)
            child = Node(child_state, node, action)
            
            if problem.IS_GOAL(child.STATE):
                return child
            
            if child.STATE not in reached:
                reached.add(child.STATE)
                frontier.append(child) # ADD child to frontier
                
    return "failure"

def print_solution(node):
    path = []
    while node.PARENT is not None:
        path.append((node.ACTION, node.STATE))
        node = node.PARENT
    path.reverse()
    
    names = {0: "12gal", 1: "8gal", 2: "3gal"}
    print("Initial State: (0, 0, 0)")
    for action, state in path:
        if action[0] == "FILL":
            print(f"Fill {names[action[1]]} -> {state}")
        elif action[0] == "EMPTY":
            print(f"Empty {names[action[1]]} -> {state}")
        else:
            print(f"Pour from {names[action[1]]} to {names[action[2]]} -> {state}")


#view the step-by-step solution for the Water Jug Search problem
if __name__ == "__main__":
       problem = WaterJugProblem()
       goal = BREADTH_FIRST_SEARCH(problem)
       print_solution(goal)