# A Token's Journey

**From Prompt to Possibility**

An offline, educational Tkinter adventure that follows a token through six simplified stages of a transformer-based language model.

## Requirements

- Python 3.14 or another Python 3 release with Tkinter
- Standard library only
- No virtual environment, external API, model download, internet connection, or external assets

## Launch

From this directory:

```powershell
python main.py
```

## How to Play

Start the game, solve each stage's challenge, and follow the gold token across the journey map. Correct answers on the first attempt earn 100 points; a correct retry earns 50 points. Incorrect answers do not award points and can be retried.

Hints are hidden by default. Select **Show hint** when you want optional guidance; select **Hide hint** to collapse it again.

You can click a completed stage to review it. The current stage opens the active challenge. Locked stages cannot be skipped.

## The Six Stages

1. **The Prompt Gate** - prompts and tokenization
2. **The Embedding Chamber** - token embeddings and positional information
3. **The Attention Labyrinth** - self-attention and contextual relationships
4. **The Transformation Forge** - transformer blocks and representation updates
5. **The Probability Crossroads** - next-token probabilities and sampling
6. **The Final Response** - autoregressive response generation

## Neural-Network Map

The map is a graphical conceptual overview with six node clusters connected by lines. It is not a literal diagram of a transformer. The gold marker represents the player, green indicates completed stages, cyan indicates the current stage, and muted gray-blue indicates locked stages.

## Architecture

- `main.py` launches Tkinter
- `game.py` manages stage progression and challenge completion
- `player.py` stores score, attempts, and completed stages
- `levels.py` combines educational stages with challenges
- `challenges.py` implements multiple-choice, matching, and ordering challenges
- `ai_concepts.py` separates educational content from UI behavior
- `ui.py` implements screens, controls, map drawing, review, and animation

## Known Limitations

- Challenges use illustrative and fictional examples rather than a real tokenizer or model.
- Probabilities do not come from inference.
- The map summarizes conceptual milestones rather than exact transformer topology.
- There is no save system or external service integration.

## Future Enhancements

- Additional challenges per stage
- Difficulty settings
- Keyboard navigation and accessibility improvements
- Optional local animation and sound controls
