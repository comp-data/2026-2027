# Model used: Lumo 2 Lite, from lumo.ai
# The entire content of the file 'testing-prompt.txt' has been provided 
# in one shot, and the result has been stored in this file.

import random
from math import sqrt


def find_closest(position, point_set):
    """Return the point in 'point_set' closest (Euclidean distance) to 'position'."""
    return min(point_set, key=lambda p: sqrt((p[0] - position[0]) ** 2 + (p[1] - position[1]) ** 2))


def next_point(position, point_objective, available_points):
    """Return the adjacent point (vertical/horizontal only) among 'available_points'
    with minimal Euclidean distance to 'point_objective'; ties broken at random."""
    closer = {
        (position[0] + dx, position[1] + dy)
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))
        if (position[0] + dx, position[1] + dy) in available_points
    }
    min_distance = min(sqrt((p[0] - point_objective[0]) ** 2 + (p[1] - point_objective[1]) ** 2) for p in closer)
    candidates = [
        p for p in closer
        if sqrt((p[0] - point_objective[0]) ** 2 + (p[1] - point_objective[1]) ** 2) == min_distance
    ]
    return random.choice(candidates)


def extract_points(lawn, dragon_fire):
    """Return a tuple (a, c): 'a' is the set of lawn cell coordinates,
    'c' is 'a' minus the set of cells with fire."""
    a = {(cell["x"], cell["y"]) for cell in lawn["cells"]}
    b = {(cell["x"], cell["y"]) for cell in dragon_fire["cells_with_fire"]}
    c = a - b
    return (a, c)


def get_last_position(lawn, diary):
    """Ensure 'diary' has a 'last_position' key (defaulting to the start cell
    coordinates from 'lawn') and return it."""
    if "last_position" not in diary:
        start = lawn["start"]
        diary["last_position"] = (start["x"], start["y"])
    last_p = diary["last_position"]
    return last_p


def do_move(lawn, dragon_fire, diary):
    """Compute the next move for the dragon, updating 'diary' and returning it."""
    last_p = get_last_position(lawn, diary)
    a, c = extract_points(lawn, dragon_fire)
    if last_p in c:
        return None
    r = find_closest(last_p, c)
    next_move = next_point(last_p, r, a)
    diary["last_position"] = next_move
    return next_move
