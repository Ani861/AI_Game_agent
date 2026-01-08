# utils.py

import random
from state import VALID_MOVES

def bot_choose_move():
    return random.choice(VALID_MOVES)
