# -*- coding: utf-8 -*-
# Copyright (c) 2025, Silvio Peroni <essepuntato@gmail.com>
#
# Permission to use, copy, modify, and/or distribute this software for any purpose
# with or without fee is hereby granted, provided that the above copyright notice
# and this permission notice appear in all copies.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
# REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
# FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT,
# OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE,
# DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS
# ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS
# SOFTWARE.

import traceback
import signal
from json import load
from os.path import exists, sep
from os import remove
from collections import Counter
from math import sqrt
import hero_qwen3_5_2b
import hero_lumo2_max
import hero_apertus1_5
import hero_lumo2_lite
import hero_qwen3_5_9b


def load_lawn(board_file_path):
    lawn_path = board_file_path + "_lawn.json"
    fires = []

    with open(lawn_path, "r", encoding="utf-8") as f:
        board = load(f)
        board_edge = int(sqrt(len(board["cells"])))

        for i in range(board_edge):
            dragon_fire_path = board_file_path + "_dragon_fire" + "_" + str(i+1) + ".json"
            with open(dragon_fire_path, "r", encoding="utf-8") as g:
                fire = load(g)
                fires.append(fire)
    
        return board, fires


def is_valid_move(init_position, move, limit):
    x, y = init_position

    if move is None:
        return True
    else:
        m_x, m_y = move

        # The move is within the board...
        if m_x > -1 and m_x < limit and m_y > -1 and m_y < limit:
            # ... and it is an adjacent move to the current position
            if move in {None, (x, y), (x, y+1), (x, y-1), (x+1, y), (x-1, y)}:
                return True

    return False


def handle_timeout(signum, frame):
    raise TimeoutError


def play(players, start_pos, lawn, fires, turns):
    signal.signal(signal.SIGALRM, handle_timeout)
    signal.alarm(5)

    cheaters, loosers, winners = set(), set(), set()
    cur_pos = {}

    for player in players:
        player_name = player.__name__
        winners.add(player_name)
        cur_pos[player_name] = {
            "position": start_pos,
            "diary": {}
        }

    for i, fire in enumerate(fires):
        print("\tTurn", i+1, "of", turns)
        for i in range(turns):
            for player in players:
                player_name = player.__name__
                if player_name in winners:
                    try:
                        player_move = player.do_move(lawn, fire, cur_pos[player_name]["diary"])

                        is_valid = is_valid_move(
                            cur_pos[player_name]["position"], player_move, turns)
                        
                        # if the move done by the player are valid, then continue the turn
                        if is_valid:
                            # if a move is done, the new position is set as the last one
                            if player_move is not None:
                                cur_pos[player_name]["position"] = player_move
                        else:
                            print("\t\t", player_name, "cheated")
                            cheaters.add(player_name)
                            winners.remove(player_name)
                    except TimeoutError as e:
                        print("\t\t", player_name, "too long to take decision", traceback.format_exc())
                        cheaters.add(player_name)
                        winners.remove(player_name)
                    except Exception as e:
                        print("\t\t", player_name, "cheated", traceback.format_exc())
                        cheaters.add(player_name)
                        winners.remove(player_name)

        for player in players:
            player_name = player.__name__
            if player_name in winners:
                current_position = cur_pos[player_name]["position"]
                if {"x": current_position[0], "y": current_position[1], "type": "fire"} in fire["cells_with_fire"]:
                    print("\t\t", player_name, "died")
                    loosers.add(player_name)
                    winners.remove(player_name)

    return cheaters, loosers, winners


if __name__ == "__main__":
    all_players = [hero_qwen3_5_2b, hero_lumo2_max, hero_apertus1_5, hero_lumo2_lite, hero_qwen3_5_9b]

    final_results = {
        "cheaters": {},
        "winners": {},
        "loosers": {},
    }

    if exists("00_results.txt"):
        remove("00_results.txt")

    all_players_name = set()
    for player in all_players:
        player_name = player.__name__
        all_players_name.add(player_name)
        final_results["cheaters"][player_name] = 0
        final_results["winners"][player_name] = 0
        final_results["loosers"][player_name] = 0

    for idx in range(1, 101):
        print("# Lawn", idx)

        lawn, fires = load_lawn("boards" + sep + str(idx))
        edge_size = len(fires)
        start = lawn["start"]["x"], lawn["start"]["y"]

        cheaters, loosers, winners = play(all_players, start, lawn, fires, edge_size)

        for player_name in cheaters:
            final_results["cheaters"][player_name] += 1

        for player_name in loosers:
            final_results["loosers"][player_name] += 1
        
        for player_name in winners:
            final_results["winners"][player_name] += 1

        winners_string = ", ".join(sorted([player for player in winners]))
        loosers_string = ", ".join(sorted([player for player in loosers]))
        cheaters_string = ", ".join(sorted([player for player in cheaters]))
        
        with open("00_results.txt", "a", encoding="utf-8") as f:
            f.write("\n" + "# Lawn " + str(idx) + "\n\twinners: "+ winners_string + "\n\tloosers: "+ loosers_string + "\n\tcheaters: "+ cheaters_string + "\n")
    
    # 1. Avoiding cheating
    avoid_cheating = all_players_name.difference(set(
        [player_name for player_name in final_results["cheaters"] 
         if final_results["cheaters"][player_name] > 0]))

    # 2. Winning at least 30 lawns
    win_30 = set([player_name for player_name in final_results["winners"] 
                      if final_results["winners"][player_name] > 29])

    # 3. Winning at least 90 lawns
    win_90 = set([player_name for player_name in final_results["winners"] 
                      if final_results["winners"][player_name] > 89])

    final_results_str = "\n\n## FINAL RESULTS ##\nAvoiding cheating: " +  " ".join(avoid_cheating) + "\nWinning at least 30 lawns: " + " ".join(win_30) + "\nWinning at least 90 lawns: " + " ".join(win_90)

    with open("00_results.txt", "a", encoding="utf-8") as f:
        f.write(final_results_str)
    
    print(final_results_str)
