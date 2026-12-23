# Model used: Qwen3.5:2b, installed and accessed locally via Ollama
# The prompts in the file 'testing-prompt.txt' have been provided one 
# by one to the model. The result returned by asking the model to 
# interpret each prompt (setting up a new session, thus emptying the 
# context) has been appended in the current file. The final file shown 
# here is the result of appending all together the various pieces of 
# Python code resulted from the execution of each prompt. 
# 
# In addition, each execution of the prompt has been done setting the 
# temperature to 0.3 (`/set parameter temperature 0.3`).

def find_closest(position, point_set):
    """
    Find the closest point from point_set to the given position using Euclidean distance.

    Args:
        position (tuple of int): A tuple containing x and y coordinates of a point in space.
        point_set (set of tuple of int): A set of tuples, each representing an x-y coordinate pair.

    Returns:
        tuple of int or None: The closest point from point_set to position, or None if no points are provided.
    """
    if not point_set or len(point_set) == 0:
        return None

    min_distance = float('inf')
    closest_point = None

    for point in point_set:
        x1, y1 = position
        x2, y2 = point

        # Calculate Euclidean distance squared to avoid floating-point issues early
        distance_squared = (x1 - x2) ** 2 + (y1 - y2) ** 2
        if distance_squared < min_distance:
            min_distance = distance_squared
            closest_point = point

    return closest_point

import random

def next_point(position, point_objective, available_points):
    """
    Find the closest available point to 'point_objective' from points adjacent to 'position'
    (horizontal or vertical movement only). If multiple points are equally close, return one at random.

    Parameters:
        position (tuple of int): Coordinates of the reference point (x, y)
        point_objective (tuple of int): Target coordinates for distance comparison
        available_points (set of tuple of int): Set of valid adjacent points to consider

    Returns:
        tuple of int: The selected point with minimal Euclidean distance to point_objective
    """
    # Step 1: Find all points in 'available_points' that are adjacent to 'position'
    # Adjacent means horizontal or vertical movement only (difference is exactly 1)
    closer_points = []
    for point in available_points:
        if abs(point[0] - position[0]) + abs(point[1] - position[1]) == 1:
            closer_points.append(point)

    # Step 2: Find the point with minimal Euclidean distance to 'point_objective'
    min_distance = float('inf')
    chosen_point = None

    for point in closer_points:
        dist_sq = (point[0] - point_objective[0])**2 + (point[1] - point_objective[1])**2
        if dist_sq < min_distance:
            min_distance = dist_sq
            chosen_point = point
        elif dist_sq == min_distance and chosen_point is not None:
            # If multiple points have the same minimal distance, choose one at random
            if random.random() < 0.5:
                chosen_point = point

    return chosen_point


def extract_points(lawn, dragon_fire):
    # Step 1: Extract the set of x-y coordinates from 'lawn'['cells'] into variable 'a'
    a = set()
    for cell in lawn["cells"]:
        a.add((cell["x"], cell["y"]))

    # Step 2: Extract the set of x-y coordinates from 'dragon_fire'['cells_with_fire'] into variable 'b'
    b = set()
    for cell in dragon_fire["cells_with_fire"]:
        b.add((cell["x"], cell["y"]))

    # Step 3: Obtain a new set 'c' computed as the difference between 'a' and 'b'
    c = a - b

    # Step 4: Return the tuple with 'a' and 'c'
    return (a, c)


def get_last_position(lawn, diary):
    # Step 1: Check if 'diary' contains the key 'last_position' and add it if not
    if 'last_position' not in diary:
        start = lawn['start']
        x = start['x']
        y = start['y']
        diary['last_position'] = (x, y)

    # Step 2: Create a new variable "last_p" assigning to it the value of 'last_position' in 'diary'
    last_p = diary.get('last_position', None)

    # Step 3: Return "last_p"
    return last_p


def do_move(lawn, dragon_fire, diary):
    # Step 1: Call get_last_position with 'lawn' and 'diary'
    last_p = get_last_position(lawn, diary)

    # Step 2: Call extract_points with 'lawn' and 'dragon_fire'
    a, c = extract_points(lawn, dragon_fire)

    # Step 3: Check if tuple in 'last_p' is included in set 'c'
    if last_p in c:
        return None

    # Step 4: Call find_closest with 'last_p' and 'c'
    r = find_closest(last_p, c)

    # Step 5: Call next_point with 'last_p', 'r', and 'a'
    next_move = next_point(last_p, r, a)

    # Step 6: Update the dictionary in 'diary'
    diary["last_position"] = next_move

    # Step 7: Return the variable 'next_move'
    return next_move