from json import load
from math import sqrt

# Preliminary data used for running the exemplar execution

# 1. Importing the function that provides the moves for the hero
from group import do_move

# 2. Upload the board from the file 'lawn.json'
board = {}
board_edge = 0
with open("lawn.json", "r", encoding= "utf-8") as f:
    board = load(f)
    board_edge = int(sqrt(len(board["cells"])))
    starting_position = board["start"]["x"], board["start"]["y"]

# 3. Upload where the dragon is supposed to fire (file 'dragon_fire.json')
dragon_fire = {}
with open("dragon_fire.json", "r", encoding= "utf-8") as f:
    dragon_fire = load(f)

# 4. Define its diary
diary = {}


# Execution of the turn
# 1. The hero has a specific number of moves (equal to the cells in an edge
#    of the squared board) to do before the fire lands on the ground.
current_position = starting_position
for i in range(board_edge):
    print("# Move", i+1, "of", board_edge)
    current_move = do_move(board, dragon_fire, diary)
    print(f"\tfrom {current_position} to {current_move}")
    if current_move is not None:
        current_position = current_move
    
# 2. The dragon's fire lands on the ground
if {"x": current_position[0], "y": current_position[1], "type": "fire"} in dragon_fire["cells_with_fire"]:
    print("The hero died!")
else:
    print("The hero is alive!")