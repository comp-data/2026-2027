# Model used: Apertus 1.5, from lumo.ai
# The entire content of the file 'testing-prompt.txt' has been provided 
# in one shot, and the result has been stored in this file.

import math

def find_closest(position, point_set):
    """
    Find the point in point_set closest to position using Euclidean distance.

    Args:
        position (tuple[int, int]): The point to measure distances from.
        point_set (set[(int, int)]): The set of candidate points.

    Returns:
        tuple[int, int]: The nearest point to position.
    """
    min_dist = math.inf
    closest = None

    for pt in point_set:
        dx = position[0] - pt[0]
        dy = position[1] - pt[1]
        dist = math.sqrt(dx * dx + dy * dy)

        if dist < min_dist:
            min_dist = dist
            closest = pt

    return closest


def next_point(position, point_objective, available_points):
    """
    Find the closest point among "closer" to point_objective.

    Args:
        position (tuple[int, int]): Reference point (not used here but retained).
        point_objective (tuple[int, int]): Target point.
        available_points (set[(int, int)]): Candidates from which to draw "closer".

    Returns:
        tuple[int, int]: One random point from "closer" nearest to point_objective.
    """
    # Step 1: Determine "closer" — any point adjacent horizontally or vertically in available_points
    closer = set()
    px, py = position
    for x, y in available_points:
        if abs(x - px) <= 1 or abs(y - py) <= 1:
            closer.add((x, y))

    # Compute Euclidean distances
    def euclidean(p):
        x, y = p
        return math.sqrt((x - point_objective[0])**2 + (y - point_objective[1])**2)

    if not closer:
        # Fallback: pick any point if none are adjacent
        min_dist = float('inf')
        nearest = None
        for x, y in available_points:
            d = euclidean((x, y))
            if d < min_dist:
                min_dist = d
                nearest = (x, y)
        return nearest

    # Sort by distance and pick the first (smallest)
    sorted_points = sorted(closer, key=euclidean)
    return sorted_points[0]


def extract_points(lawn, dragon_fire):
    """
    Compute the set difference between lawn's cells and dragon_fire's fire cells.

    Args:
        lawn (dict): Must contain "cells" as a list of dictionaries with keys "x", "y", "type".
        dragon_fire (dict): Must contain "cells_with_fire" as a list of dictionaries
                           with keys "x", "y", "type".

    Returns:
        tuple[set[(int, int)], set[(int, int)]]: (set of all lawn cells, set of diff)
    """
    # Step 1: Collect lawn cells coordinates
    a = {(cell["x"], cell["y"]) for cell in lawn["cells"]}

    # Step 2: Collect fire cells coordinates
    b = {(cell["x"], cell["y"]) for cell in dragon_fire["cells_with_fire"]}

    # Step 3: Compute symmetric difference (a - b)
    c = a.symmetric_difference(b)

    return (a, c)


def get_last_position(lawn, diary):
    """
    Ensure 'last_position' is saved in diary using the start position.

    Args:
        lawn (dict): Should have key "start" mapping to {"x": int, "y": int}.
        diary (dict): Mutable dict passed by reference.

    Returns:
        tuple[int, int]: Last recorded position.
    """
    start = lawn["start"]
    x, y = start["x"], start["y"]

    if "last_position" not in diary:
        diary["last_position"] = (x, y)

    last_p = diary["last_position"]
    return last_p


def do_move(lawn, dragon_fire, diary):
    """
    Orchestrate the movement logic across several functions.

    Args:
        lawn (dict): Lawn layout info.
        dragon_fire (dict): Fire locations.
        diary (dict): Log storage.

    Returns:
        tuple[int, int]: Next move position.
    """
    # Step 1: Fetch last position
    last_p = get_last_position(lawn, diary)

    # Step 2: Extract the two sets of points
    a, c = extract_points(lawn, dragon_fire)

    # Step 3: If last position is in dangerous zone, do nothing
    if last_p in c:
        return None

    # Step 4: Find closest safe point
    r = find_closest(last_p, c)

    # Step 5: Compute next point guided by objective point = r
    next_move = next_point(last_p, r, a)

    # Step 6: Log the new last position
    diary["last_position"] = next_move

    return next_move