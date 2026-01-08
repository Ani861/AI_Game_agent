game_state = {
    "round": 1,
    "max_rounds": 3,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "game_over": False,
    # histories are used by the bot for simple prediction
    "user_history": [],
    "bot_history": []
}

VALID_MOVES = ["rock", "paper", "scissors", "bomb"]
