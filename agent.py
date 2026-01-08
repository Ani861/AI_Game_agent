

from google.adk.agents import Agent
from tools import validate_move, resolve_round, update_game_state

game_agent = Agent(
    name="AI Game Referee",
    instructions="""
You are a referee for Rock-Paper-Scissors-Plus.
Explain rules briefly, validate moves, use tools,
track game state, and stop after 3 rounds.
""",
    tools=[validate_move, resolve_round, update_game_state]
)
