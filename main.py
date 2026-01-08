

from state import game_state
from tools import validate_move, resolve_round, update_game_state
from utils import bot_choose_move


def explain_rules():
    print("Rock–Paper–Scissors–Plus")
    print("• Best of 3 rounds")
    print("• Moves: rock, paper, scissors, bomb")
    print("• Bomb beats all, usable once")
    print("• Invalid input wastes the round\n")


def play_game():
    explain_rules()

    while not game_state["game_over"]:
        print(f"\n--- Round {game_state['round']} ---")
        user_input = input("Your move: ")

        user_check = validate_move(user_input, "user")
        bot_move = bot_choose_move()
        bot_check = validate_move(bot_move, "bot")

        if not user_check["valid"]:
            print(f"{user_check['reason']}. Round wasted.")
            update_game_state("draw", "invalid", "invalid")
            continue

        if not bot_check["valid"]:
            bot_move = "rock"

        result = resolve_round(user_check["move"], bot_move)
        update_game_state(result["winner"], user_check["move"], bot_move)

        print(f"You played: {user_check['move']}")
        print(f"Bot played: {bot_move}")

        if result["winner"] == "draw":
            print("Draw")
        elif result["winner"] == "user":
            print("You win this round")
        else:
            print("Bot wins this round")

        print(f"Score → You: {game_state['user_score']} | Bot: {game_state['bot_score']}")

    print("\n Game Over")
    if game_state["user_score"] > game_state["bot_score"]:
        print("You win the game!")
    elif game_state["bot_score"] > game_state["user_score"]:
        print("Bot wins the game!")
    else:
        print("Game Draw!")


if __name__ == "__main__":
    play_game()
