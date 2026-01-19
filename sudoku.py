initial_board = [[0, 8, 0, 0, 0, 0, 0, 3, 0],
                 [2, 0, 0, 6, 0, 7, 0, 0, 1],
                 [0, 0, 0, 0, 0, 0, 0, 0, 0],
                 [0, 6, 0, 2, 0, 1, 0, 7, 0],
                 [5, 0, 0, 0, 0, 0, 0, 0, 3],
                 [9, 0, 0, 7, 0, 5, 0, 0, 8],
                 [4, 0, 1, 3, 0, 9, 7, 0, 6],
                 [0, 2, 0, 0, 0, 0, 0, 1, 0],
                 [8, 0, 3, 1, 0, 6, 5, 0, 9]]

def print_sudoku(list):
  for i in range(9):
    if i % 3 == 0 and i != 0:
      print("\n")
      print("- - - - - - - - - - - - - - -", end="")
    print('\n')
    for j in range(9):
      if j % 3 == 0 and j != 0:
        print("|", end=" ")
      print(list[i][j], end="  ")
  print("\n")
      
print_sudoku(initial_board)

decisions = [(i,j) for i in range(9) for j in range(9) if initial_board[i][j] == 0]
choices = lambda _ : 9
state = {(i,j) : initial_board[i][j] for i in range(9) for j in range(9)}

def check(state):
  # Check rows
  for r in range(9):
    seen = set()
    for c in range(9):
      if state[(r,c)] != 0 and state[(r,c)] in seen :
         return False
      seen.add(state[(r,c)])
      
  # Check colons
  for c in range(9):
    seen = set()
    for r in range(9):
      if state[(r,c)] != 0 and state[(r,c)] in seen :
         return False
      seen.add(state[(r,c)])
      
  # Check 3x3 blocs
  for kh in range(3):
    for kv in range(3):
      seen = set()
      for r in range(3*kh, 3*kh + 3):
        for c in range(3*kv, 3*kv + 3):
          if state[(r,c)] != 0 and state[(r,c)] in seen :
            return False
          seen.add(state[(r,c)])
          
  return True

def solve(state):
  for decision in decisions:
    if state[decision] == 0:
      for choice in range(1, choices(decision) + 1):
        state[decision] = choice
        if check(state) and solve(state):
          return True
        state[decision] = 0
      return False
  return True

solve(state)

solved_board = [l.copy() for l in initial_board]

for i,j in state:
  solved_board[i][j] = state[(i,j)]
  
print_sudoku(solved_board)
    
      
