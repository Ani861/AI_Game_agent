

def decide_winner(user_move: str, bot_move: str) -> str:
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    win_map = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if win_map[user_move] == bot_move else "bot"
