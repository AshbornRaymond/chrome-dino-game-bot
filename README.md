# Chrome Dino Game Bot 🦖

A Python + Selenium automation project that plays the Chrome dinosaur game automatically.

## What It Does

This bot opens the Chrome dino game in a browser and plays it automatically by detecting obstacles and jumping at the right time. It uses Selenium WebDriver to control the browser and JavaScript to read game state.

## Setup

1. **Install Python** (3.x or higher)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Make sure Chrome browser is installed**

## How to Run

```bash
python dino_game.py
```

The script will:
- Open Chrome and load the game
- Start playing automatically
- Play 10 games and then stop
- Press `Ctrl+C` to stop early

## How It Works

### Detection Logic
- Uses JavaScript to query the game's internal state (`Runner.instance_`)
- Gets obstacle positions, dino position, and current game speed
- Calculates distance between dino and obstacles
- Triggers spacebar press when obstacle is within jump distance

### Jump Distance Calculation
The bot adjusts jump timing based on game speed:
- Speed ≤ 6: Jump at 170 pixels
- Speed ≤ 8: Jump at 190 pixels
- Speed ≤ 10: Jump at 215 pixels
- Speed ≤ 12: Jump at 250 pixels
- Speed > 12: Jump at 290 pixels

Higher speeds require earlier jumps because obstacles approach faster.

### Code Flow
```
1. Load game (chromedino.com)
2. Start game (press spacebar)
3. Loop:
   - Check if crashed → restart
   - Get obstacles from game
   - Calculate distance to first obstacle
   - If distance < jump_threshold → press spacebar
   - Sleep 0.002s (check 500 times/second)
```

## What Works Well ✅

- Successfully opens and starts the game
- Detects obstacles accurately using JavaScript
- Adapts jump timing to game speed
- Auto-restarts after crashes
- Simple, readable code (~50 lines)
- Runs consistently without crashes

## Limitations & Why It's Not Perfect ❌

### 1. **Reaction Time Delays**
- Python → Browser communication has inherent latency
- `time.sleep(0.002)` means checks happen every 2ms, but actual execution is slower
- At high speeds (>12), obstacles move faster than the bot can react

### 2. **Jump Timing Issues**
- Current jump distances are estimates, not physics-accurate
- Doesn't account for:
  - Jump arc height and duration precisely
  - Obstacle width variations
  - Multiple obstacles clustered together

### 3. **No Duck Mechanism**
- The game has flying birds (pterodactyls) that require ducking
- Bot only jumps, never ducks
- Code checks `yPos != 50` to ignore flying birds, but this isn't always reliable

### 4. **Speed Scaling Limitations**
- Jump distance formula `170 + (speed_tier * 20)` is linear
- Game speed increases exponentially at higher scores
- Bot dies more frequently after ~1000 points when speed gets very high

### 5. **Single Obstacle Focus**
- Only looks at the first obstacle in array
- Doesn't plan for the next 2-3 obstacles
- Can't handle rapid consecutive obstacles well

## Why It Dies (Technical Reasons)

1. **Communication overhead**: Python sends keys to browser → browser processes → game updates. This chain takes ~10-20ms minimum.

2. **Non-deterministic timing**: Browser event loop isn't guaranteed to process inputs immediately.

3. **Threshold tuning**: The jump distances (170-290) work for moderate speeds but fail at extremes.

4. **No predictive logic**: Only reacts to current obstacle, doesn't anticipate patterns.

## What Would Make It Perfect

To achieve endless gameplay, you'd need:

1. **Pure JavaScript implementation** running directly in the game (no Python lag)
2. **Physics-based collision prediction** using game's actual collision boxes
3. **Multi-obstacle planning** to handle consecutive obstacles
4. **Duck implementation** for flying birds
5. **Adaptive learning** to tune jump distances based on success/failure

## File Structure

```
selenium_project/
├── dino_game.py          # Main bot script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── dino_game.html       # Local HTML game (alternative)
```

## Technologies Used

- **Python 3.x** - Core language
- **Selenium WebDriver** - Browser automation
- **JavaScript** - Game state inspection
- **Chrome/Chromium** - Browser engine

## Credits

Game hosted at: https://chromedino.com/
Original Chrome T-Rex game by Google
