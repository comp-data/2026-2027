# Workshop - Computational Management of Data 26/27

## Useful documents

**Slides:** [PDF](https://comp-data.github.io/2026-2027/workshop/workshop2627-slides.pdf)

**Main Python file:** [run.py](https://comp-data.github.io/2026-2027/workshop/run.py)

**Group file:** [group.py](https://comp-data.github.io/2026-2027/workshop/group.py)

**Exemplars:** the [lawn (lawn.json)](https://comp-data.github.io/2026-2027/workshop/lawn.json), the [cells where the dragon's fire crashes (dragon_fire.json)](https://comp-data.github.io/2026-2027/workshop/dragon_fire.json), and the [prompt file (group-prompts.txt)](https://comp-data.github.io/2026-2027/workshop/group-prompts.txt).

## Plot

**What happened in the previous episodes:** Myntrakor, also known as “Who Must Not Be Thought” or “the Eminence Behind the Pencil”, created the Tower Labyrinth: a complex system of 100 square mazes of different sizes, stacked one upon the other, built to safeguard the Book of Indefinite Pages — a single portable volume containing all the books ever written. 
Myntrakor hired Urg, a despicable man, as guardian of the Tower. Urg devised a mechanism that makes the walls shift whenever someone tries to reach the exit, preventing thieves from entering the Tower, stealing the Book, and escaping all the mazes alive. The Interplanetary Guild of Thieves — humans with very bad habits, after all — nonetheless built a special cannon that can be teleported into a maze and destroy its walls, guaranteeing the intruders a safe way out. 
During their escape, the thieves kidnapped the troll Mok, one of Myntrakor's finest collaborators, who was sentenced to survive 100 arenas fighting humans; barred from entering, Myntrakor now feeds him telepathic guidance on the arenas' layout and his enemies' positions to help him flee.

Mok survived the 100 arenas, but that was not the only challenge awaiting him… Once out of the arenas, he found himself facing a vast land of 100 lawns. 
It is ruled by Firie the Dragon, the pet of the Interplanetary Guild of Thieves and one of the greatest players of Cracked Chess, the patrons' favourite game at the World's End Inn. Firie loves his lands and hates everything that breathes — and Mok breathes a lot. All living beings are, thus, erased from existence by an honest and appropriate dragon breathing fire. Will Myntrakor, aided by his assistant Qwen, the immaterial, hallucination-prone chatterbox, manage to save Mok once again?


## Rules

1. Each lawn is a square filled with an arbitrary number of grass cells (5x5, 10x10, etc.)
1. The number of turns for each lawn depends on its dimension (a 5x5 lawn will have 5 turns, a 10x10 lawn will have 10 turns, etc.)
1. The dragon will breathe fire in each turn
1. Mok is initially positioned only initially, at the beginning of the first turn, in a precise cell of the lawn and he has to move in a cell where the fire will not crash
1. At the beginning of each turn, Mok will be alerted by Myntrakor (via Qwen) about the cells where the dragon’s fire will crash, and it has a number of moves (5 in a 5x5 lawn, 10 in a 10x10 lawn, etc.) to reach a safe cell before the fire crashes on the lawn
1. Each move should be in one of the four possible directions (top, bottom, left, right)
1. Mok dies if, after the dragon’s fire crashes on the ground, he is placed in a cell with fire
1. Mok cannot cheat – he cheats if he moves either outside the lawn or in a cell that is not adjacent with his current position, or has a brain crash (i.e. Python raise an error)


## Function to implement
```python
def do_move(lawn, dragon_fire, diary)
```

It takes in input:
* `lawn`, a dictionary that contains a pair with key “cells” and value a list of cells (having type “grass”) defining the lawn, and another pair with key “start” and value a cell identifying the starting position;
* `dragon_fire`, a dictionary that contains a pair with key "cells_with_fire" and value a list of cells (having type “fire”)  where dragon’s fire is expected to crash;
* `diary`, a dictionary – it is empty at the beginning, while it can be enriched at every run of the function with additional information, that will be preserved for all the activities done in that lawn.

It returns a tuple, representing a X/Y coordinate, of the step Mok does starting from the position it has before the running of the function – e.g. `(3,3)`.

Example of a lawn:
```python
{                                               # The lawn
    "cells": [                                  # The cells of the lawn
        {"x": 0, "y": 0, "type": "grass"},      # The cell (0, 0) of the lawn
        {"x": 1, "y": 0, "type": "grass"},      # The cell (1, 0) of the lawn
        {"x": 2, "y": 0, "type": "grass"},      # The cell (2, 0) of the lawn
        … 
    ],
    "start": {"x": 3, "y": 4, "type": "grass"}. # The starting cell where Mok is positioned
}
```

Example of a dragon’s fire:
```python
{    # The cells where the fire will crash, which are a subset of those in lawn
     "cells_with_fire": [                     # It includes only the cells with fire
          {"x": 0, "y": 0, "type": "fire"},   # The cell (0, 0) of the lawn with fire
          {"x": 1, "y": 0, "type": "fire"},   # The cell (1, 0) of the lawn with fire
          {"x": 3, "y": 0, "type": "fire"},   # The cell (3, 0) of the lawn with fire
          {"x": 4, "y": 0, "type": "fire"},   # The cell (4, 0) of the lawn with fire
          {"x": 5, "y": 0, "type": "fire"},   # The cell (5, 0) of the lawn with fire
          {"x": 6, "y": 0, "type": "fire"},   # The cell (6, 0) of the lawn with fire
          …
    ]
}
```

To run the implementation of `do_move` returned by `Qwen3.5:2b` you can cut and paste the code it has developed in the file `group.py` and then you can run 

```
python run.py
```

## Prepare your results
You do not have to implement the function directly but, rather, you must instruct `Qwen3.5:2b` to do that for you, by using one or more (more is better) natural language prompts to provide to the LLM. It is mandatory to use that model since, as a matter of reproducibility, I should be able to run locally, on my computer, all the prompts you created for producing the code, and then I will use that code to check if the code provided by Qwen3.5:2b works correctly.

The function `do_move` must be implemented, but you can ask `Qwen3.5:2b` also to create additional ancillary functions that can be called directly by do_move, to organise the overall code in smaller problems to address – e.g. by asking `Qwen3.5:2b` to develop a different function in each prompt provided.

At the end, each group must send an email to the professor where are specified:
* The name of the group
* The members of the group
* The TXT file containing the prompts to be provided to `Qwen3.5:2b`, following the structure of the [exemplar file](https://comp-data.github.io/2026-2027/workshop/group-prompts.txt) provided on the website.

The points for the workshop will be assigned as follows:
* 1 point will be assigned to all groups that provided a series of prompts enabling `Qwen3.5:2b` to develop a function that allowed Mok to avoid cheating;
* 1 point will be assigned to all groups that provided a series of prompts enabling `Qwen3.5:2b` to develop a function that allowed Mok to survive in at least 30 different lawns;
* 1 point will be assigned to all groups that provided a series of prompts enabling `Qwen3.5:2b` to develop a function that allowed Mok to survive in at least 90 different lawns.

The full run script, which you can use to test the implementation of the function `do_move` provided by `Qwen3.5:2b` as a result of your prompts, will be made available before Christmas 2026, while the final results of each group will be published on 19 January 2027.

## Final testing environment
In case one group want to test the code produced by its prompt, there is a specific script that will be used for the overall evaluation (i.e. [`00_free_the_dragon.py`](https://comp-data.github.io/2026-2027/workshop/00_free_the_dragon.py)), which also includes 100 lawns and related dragon's fire positions. To run it, it is necessary:

* to clone the current directory dedicated to the workshop;
* to copy the file containing the group code in the same directory of `00_free_the_dragon.py`;
* to import the group file as usual (i.e. `import <group_file_name_without_extension>`);
* to insert the name of the imported file in the list `all_players`;
* to run the code with `python 00_free_the_dragon.py`.

There are already five distinct implementations provided by five different models using the same [prompt prepared for testing](https://comp-data.github.io/2026-2027/workshop/testing-prompt.txt) purposes:
* `Qwen3.5:2b`, installed and accessed locally via Ollama;
* `Qwen3.5:9b`, installed and accessed locally via Ollama;
* `Apertus 1.5`, from https://lumo.ai;
* `Lumo 2 Lite`, from https://lumo.ai;
* `Lumo 2 Max`, from https://lumo.ai.

The only one providing a code that did not instruct Mok on how to properly survive was `Apertus 1.5`.