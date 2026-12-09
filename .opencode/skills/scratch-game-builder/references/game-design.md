# Game Design Reference

## Recommended game loop

A small Scratch game should usually contain:

1. **Intro** — title, objective, controls, start prompt.
2. **Initialize** — reset score, lives, timer, positions, and state.
3. **Play** — read input, move sprites, update challenge, detect interactions.
4. **Feedback** — sound, animation, score change, visual response.
5. **End** — win/lose message and restart option.

## Example: catch falling objects

- Player: moves horizontally near the bottom of the stage.
- Falling object: appears at a random x coordinate and falls.
- Score: increases when the player catches the object.
- Miss counter or lives: changes when an object reaches the bottom.
- Timer: ends the round after a chosen duration.
- Restart: resets all variables and broadcasts a start message.

Suggested variables:
- `Skor`
- `Waktu`
- `Nyawa`
- `StatusGame`

Suggested broadcasts:
- `MULAI`
- `SELESAI`
- `MENANG`
- `KALAH`

## Example: maze

- Player movement is controlled by arrow keys or WASD.
- Wall collision prevents movement through walls.
- Reaching the goal triggers a win state.
- Optional timer and collectible items add challenge.

## Design principles for school games

- One clear learning or play objective.
- Short instructions and visible controls.
- Readable text and high-contrast elements.
- Fair difficulty and predictable rules.
- Positive feedback for progress.
- No manipulative monetization, gambling mechanics, or unsafe challenges.
- Prefer original or properly licensed visual/audio assets.
