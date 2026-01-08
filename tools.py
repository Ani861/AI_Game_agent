

try:
    from google.adk.tools import tool
except Exception:
    def tool(func):
        return func

from state import game_state, VALID_MOVES
from rules import decide_winner


@tool
def validate_move(move: str, player: str) -> dict:
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb":
        if player == "user" and game_state["user_bomb_used"]:
            return {"valid": False, "reason": "User already used bomb"}
        if player == "bot" and game_state["bot_bomb_used"]:
            return {"valid": False, "reason": "Bot already used bomb"}

    return {"valid": True, "move": move}


@tool
def resolve_round(user_move: str, bot_move: str) -> dict:
    winner = decide_winner(user_move, bot_move)
    return {"winner": winner}


@tool
def update_game_state(winner: str, user_move: str, bot_move: str) -> dict:
    if user_move == "bomb":
        game_state["user_bomb_used"] = True
    if bot_move == "bomb":
        game_state["bot_bomb_used"] = True

    if winner == "user":
        game_state["user_score"] += 1
    elif winner == "bot":
        game_state["bot_score"] += 1

    game_state["round"] += 1

    if game_state["round"] > game_state["max_rounds"]:
        game_state["game_over"] = True

    return game_state
