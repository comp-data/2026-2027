# Model used: Lumo 2 Max, from lumo.ai
# The entire content of the file 'testing-prompt.txt' has been provided 
# in one shot, and the result has been stored in this file.

import math
import random


def find_closest(position, point_set):
    """Return the point in 'point_set' closest to 'position' (Euclidean distance)."""
    return min(point_set, key=lambda point: math.dist(position, point))


def next_point(position, point_objective, available_points):
    """Return the orthogonally adjacent point of 'position' that is in
    'available_points' and closest to 'point_objective'.
    Ties are broken at random. Returns None if no adjacent point is available."""
    x, y = position
    adjacent = {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)}
    closer = adjacent & set(available_points)
    if not closer:
        return None
    best_distance = min(math.dist(point, point_objective) for point in closer)
    tied = [
        point for point in closer
        if math.isclose(math.dist(point, point_objective), best_distance)
    ]
    return random.choice(tied)


def extract_points(lawn, dragon_fire):
    """Return a tuple (a, c): the set of lawn cell coordinates and the set of
    lawn cell coordinates that are not on fire."""
    a = {(cell["x"], cell["y"]) for cell in lawn["cells"]}
    b = {(cell["x"], cell["y"]) for cell in dragon_fire["cells_with_fire"]}
    c = a - b
    return a, c


def get_last_position(lawn, diary):
    """Return the last position stored in 'diary', initialising it from the
    starting cell in 'lawn' when the key is missing."""
    if "last_position" not in diary:
        start = lawn["start"]
        diary["last_position"] = (start["x"], start["y"])
    last_p = diary["last_position"]
    return last_p


def do_move(lawn, dragon_fire, diary):
    """Compute the next move: return None if the current position is on fire,
    otherwise move one step towards the closest safe cell and update 'diary'."""
    last_p = get_last_position(lawn, diary)
    a, c = extract_points(lawn, dragon_fire)
    if last_p in c:
        return None
    r = find_closest(last_p, c)
    next_move = next_point(last_p, r, a)
    diary["last_position"] = next_move
    return next_move
