import random
from collections import Counter
from state import VALID_MOVES, game_state


def bot_choose_move():
    """Simple frequency-based bot with strategic bomb usage and pattern detection."""

    user_history = game_state.get("user_history", [])
    bot_bomb_used = game_state.get("bot_bomb_used", False)
    round_no = game_state.get("round", 1)
    max_rounds = game_state.get("max_rounds", 3)
    user_score = game_state.get("user_score", 0)
    bot_score = game_state.get("bot_score", 0)

    rps = [m for m in VALID_MOVES if m != "bomb"]

    if not user_history:
        return random.choice(rps)

    # pattern detection (try to predict next move using last-2 sequence)
    predicted_user = None
    if len(user_history) >= 2:
        last_two = tuple(user_history[-2:])
        following = []
        for i in range(len(user_history) - 2):
            if user_history[i] == last_two[0] and user_history[i + 1] == last_two[1]:
                if i + 2 < len(user_history):
                    following.append(user_history[i + 2])
        if following:
            predicted_user = Counter(following).most_common(1)[0][0]

    if not predicted_user:
        counts = Counter(user_history)
        predicted_user = counts.most_common(1)[0][0]

    beat_map = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
    predicted_counter = beat_map.get(predicted_user, random.choice(rps))

    # Decide bomb usage
    rounds_left = max_rounds - (round_no - 1)
    use_bomb = False
    if (not bot_bomb_used):
        if rounds_left == 1 and bot_score < user_score:
            use_bomb = True
        elif bot_score < user_score and random.random() < 0.45:
            use_bomb = True

    if use_bomb:
        return "bomb"

    # choose predicted counter with high prob, but reduce confidence if user's moves look uniform
    counts = Counter(user_history)
    most_common_count = counts.most_common(1)[0][1]
    total = len(user_history)
    confidence = 0.85
    if most_common_count / total < 0.4:
        confidence = 0.65

    if random.random() < confidence:
        return predicted_counter

    alternatives = [m for m in rps if m != predicted_counter]
    return random.choice(alternatives)
