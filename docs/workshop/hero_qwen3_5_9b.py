# Model used: Qwen3.5:9b, installed and accessed locally via Ollama
# The entire content of the file 'testing-prompt.txt' has been provided 
# in one shot, and the result has been stored in this file.
# 
# In addition, the execution of the prompts in the file has been done 
# setting the temperature to 0.3 (`/set parameter temperature 0.3`).

import random
# Prompt 1
def find_closest(position, point_set):
    # Calculate squared Euclidean distance for comparison or actual distance
    min_dist = float('inf')
    closest_point = None

    current_pos = (position[0], position[1])

    for point in point_set:
        p_x, p_y = point[0], point[1]
        pos_x, pos_y = current_pos

        dist_sq = (p_x - pos_x)**2 + (p_y - pos_y)**2

        # Check if closer or same distance
        if dist_sq < min_dist:
            min_dist = dist_sq
            closest_point = point

    return closest_point

# Prompt 2
import random

def next_point(position, point_objective, available_points):
    # Step 1: Find adjacent points in vertical and horizontal axes (Manhattan distance 1)
    # Adjacent means x is same and y diff is +/-1 OR y is same and x diff is +/-1
    potential_neighbors = set()

    current_x, current_y = position

    neighbors_to_check = [
        (current_x, current_y + 1),
        (current_x, current_y - 1),
        (current_x + 1, current_y),
        (current_x - 1, current_y)
    ]

    closer = []
    for neighbor in neighbors_to_check:
        if neighbor in available_points:
            closer.append(neighbor)

    # Step 2: Return point in 'closer' with minimal Euclidean distance to 'point_objective'
    if not closer:
        return None

    best_point = None
    min_obj_dist = float('inf')

    for candidate in closer:
        cand_x, cand_y = candidate[0], candidate[1]
        obj_x, obj_y = point_objective[0], point_objective[1]

        dist_sq = (cand_x - obj_x)**2 + (cand_y - obj_y)**2

        if dist_sq < min_obj_dist:
            min_obj_dist = dist_sq
            best_point = candidate

    # Handle tie-breaking: choose one at random
    if len(closer) == 1 and len([p for p in closer if p == best_point]) > 1:
         # Logic check: usually just pick the chosen one if tie breaking is purely on set membership if multiple satisfy min.
         # But to strictly follow "choose one at random" among compliant ones:
         # If multiple points have the same minimal distance, choose one randomly.
         pass

    # Refine Step 2 Tie Breaking Logic:
    # Find all candidates with minimal dist_sq found above.
    # Actually simpler: iterate again or track min and collect list.

    min_dist_found = float('inf')
    for candidate in closer:
        cand_x, cand_y = candidate[0], candidate[1]
        obj_x, obj_y = point_objective[0], point_objective[1]
        dist_sq = (cand_x - obj_x)**2 + (cand_y - obj_y)**2

        if dist_sq < min_dist_found:
            min_dist_found = dist_sq

    # Collect candidates with minimal distance
    tied_candidates = [p for p in closer if ((p[0]-point_objective[0])**2 + (p[1]-point_objective[1])**2) <=
min_dist_found]
    # Wait, strictly equal check needed.

    best_min_dist = float('inf')
    compliant_list = []
    for candidate in closer:
        cand_x, cand_y = candidate[0], candidate[1]
        obj_x, obj_y = point_objective[0], point_objective[1]
        dist_sq = (cand_x - obj_x)**2 + (cand_y - obj_y)**2

        if dist_sq < best_min_dist:
            best_min_dist = dist_sq
            compliant_list = [candidate]
        elif dist_sq == best_min_dist:
            compliant_list.append(candidate)

    # If multiple, choose one at random
    if len(compliant_list) > 1:
        chosen_point = random.choice(compliant_list)
    else:
        chosen_point = compliant_list[0]

    return chosen_point

# Prompt 3
def extract_points(lawn, dragon_fire):
    # Step 1 & 2: Extract x-y coordinates from dictionaries
    # lawn["cells"] is list of dicts, dragon_fire["cells_with_fire"] is list of dicts

    # Assuming keys exist based on prompt description
    a = set()
    for cell in lawn.get("cells", []):
        a.add((cell["x"], cell["y"]))

    b = set()
    for cell in dragon_fire.get("cells_with_fire", []):
        b.add((cell["x"], cell["y"]))

    # Step 3: Set difference c = a - b
    c = a - b

    # Step 4: Return tuple with "a" and "c"
    return (a, c)

# Prompt 4
def get_last_position(lawn, diary):
    # Step 1: Check if 'diary' contains 'last_position'
    if "last_position" not in diary:
        start_cell = lawn["start"]
        last_pos_val = (start_cell["x"], start_cell["y"])
        diary["last_position"] = last_pos_val

    # Step 2: Create variable "last_p"
    last_p = diary["last_position"]

    # Step 3: Return "last_p"
    return last_p

# Prompt 5
def do_move(lawn, dragon_fire, diary):
    # Step 1: Call get_last_position
    last_p = get_last_position(lawn, diary)

    # Step 2: Call extract_points
    a, c = extract_points(lawn, dragon_fire)

    # Step 3: If 'c' includes 'last_p', return None
    if last_p in c:
        return None

    # Step 4: Call find_closest
    r = find_closest(last_p, c)

    # Step 5: Call next_point
    # next_point inputs: position, point_objective, available_points
    # mapped to: last_p, r, a
    next_move = next_point(last_p, r, a)

    # Step 6: Update dictionary in input parameter 'diary'
    diary["last_position"] = next_move

    # Step 7: Return the variable 'next_move'
    return next_move
