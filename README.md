# AI Game Agent — Rock–Paper–Scissors–Plus

## State model

The game uses a simple global `game_state` dictionary to track progress and histories:

```python
game_state = {
    "round": 1,
    "max_rounds": 3,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "game_over": False,
    "user_history": [],
    "bot_history": []
}

VALID_MOVES = ["rock", "paper", "scissors", "bomb"]
```

- `round`, `max_rounds`: control game length.
- `*_score`: track scores.
- `*_bomb_used`: ensure the bomb is single-use per player.
- `user_history` / `bot_history`: record past valid moves for prediction.

##  Agent & Tool Design

- `main.py` drives the game loop and uses the tools.
- `tools.py` contains three tool functions:
  - `validate_move(move, player)` — checks move validity and bomb usage constraints.
  - `resolve_round(user_move, bot_move)` — decides round winner (uses `rules.py`).
  - `update_game_state(winner, user_move, bot_move)` — updates scores, bomb flags, round counter, and appends valid moves to histories.

- `utils.py` implements `bot_choose_move()` with a lightweight strategy:
  - **Pattern detection**: tries to predict the user's next move from the last-2 move sequence (if present).
  - **Frequency analysis**: falls back to the most common user move.
  - **Counter play**: selects the move that beats the predicted user move.
  - **Strategic bomb usage**: uses `bomb` only once; generally in the final round when behind or probabilistically when losing.
  - **Randomness / confidence**: injects controlled randomness and reduces confidence when user moves appear uniform, to avoid predictability.

Design goals: simple, interpretable heuristics; low dependencies; deterministic structure suitable for quick testing.

## ⚖️ Tradeoffs made

- Simplicity over complexity: implemented heuristics (frequency + short-pattern detection) instead of full ML or long-history models to keep code small and explainable.
- Probabilistic decisions: adding randomness helps avoid being trivially exploitable but makes behavior less deterministic/repeatable for testing.
- Bomb heuristics: simple rules (last round when behind / probabilistic when losing) instead of optimizing exact expected values.
- Invalid input handling: currently an invalid user move **wastes the round** (no negative marking) to keep UX forgiving and code simpler.

## 🚀 Improvements with more time

- Implement **negative marking for invalid inputs** (your requested improvement): deduct a point or apply a stronger penalty for invalid moves to discourage abuses.
- Explore **MCTS** or lightweight **reinforcement learning** for stronger play in longer games.
- Tune bomb usage via simulations / expected-value analysis rather than heuristics.
- Add telemetry and reproducible seeds for deterministic evaluation and better debugging.



## ▶️ How to run

```bash
python main.py
```

## Files of interest

- `main.py` — game loop
- `tools.py` — validation, resolution, state updates
- `utils.py` — bot strategy
- `rules.py` — round winner logic
- `state.py` — global `game_state` and `VALID_MOVES`

---

If you want, I can add unit tests that assert the bot's win-rate improves against baseline strategies and implement the negative-marking rule next. 