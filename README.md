# The Game of Hog

<div align="center">
  <img src="hog-demo.gif" alt="Hog Game Demo" width="800">
</div>

A Python-based dice game simulator with multiple strategic gameplay mechanics and an interactive GUI.

## 🎲 Overview

Hog is a two-player dice game where players race to be the first to reach 100 points. This implementation features a complete game simulator, AI strategies, and both text-based and graphical user interfaces.

## 🎮 Game Rules

### Core Mechanics
- **Goal**: First player to reach 100 points wins
- **Turn Structure**: Players alternate rolling 1-10 dice per turn
- **Scoring**: Sum of all dice rolled becomes the turn score

### Special Rules

**Sow Sad**: Rolling any 1s results in only 1 point for that turn, regardless of other dice values.

**Boar Brawl**: Rolling 0 dice scores 3 × |tens digit of opponent's score - ones digit of player's score|, minimum 1 point.

**Sus Fuss**: Scores with exactly 3 or 4 factors automatically increase to the next prime number.

## 🚀 Features

- **Game Simulator**: Complete implementation of all game rules and mechanics
- **Multiple AI Strategies**: 
  - Fixed roll strategies
  - Adaptive Boar Brawl strategy
  - Sus Fuss optimization strategy
  - Custom strategy framework
- **Interactive GUI**: Web-based graphical interface for gameplay
- **Text UI**: Terminal-based interface for quick games
- **Strategy Analysis**: Built-in tools to test and compare strategy performance

## 💻 Installation

```bash
# Clone the repository
git clone https://github.com/abrahamwestleyguan/Hog.git
cd Hog

# No additional dependencies required - uses Python standard library
```

## 🎯 Usage

### Play with GUI
```bash
python3 hog_gui.py
```

### Play in Terminal
```bash
# Play against computer
python3 hog_ui.py -n 1

# Two-player mode
python3 hog_ui.py -n 2
```

### Run Strategy Experiments
```bash
python3 hog.py -r
```

### Interactive Mode
```bash
python3 -i hog.py
```

## 📁 Project Structure

```
Hog/
├── hog.py              # Core game logic and strategies
├── dice.py             # Dice simulation utilities
├── hog_gui.py          # Graphical user interface
├── hog_ui.py           # Text-based user interface
├── ucb.py              # Utility functions
├── default_graphics.py # Graphics assets
└── gui_files/          # Web GUI resources
```

## 🧠 Key Implementations

### Game Simulation
- `roll_dice()`: Simulates dice rolling with Sow Sad rule
- `boar_brawl()`: Calculates score for rolling 0 dice
- `sus_update()`: Applies Sus Fuss rule to scores
- `play()`: Main game loop orchestrating turns and victory conditions

### AI Strategies
- `always_roll(n)`: Fixed dice rolling strategy
- `boar_strategy()`: Optimizes for Boar Brawl opportunities
- `sus_strategy()`: Combines Boar Brawl and Sus Fuss optimization
- `final_strategy()`: Custom optimal strategy

### Analysis Tools
- `make_averaged()`: Higher-order function for statistical analysis
- `max_scoring_num_rolls()`: Determines optimal dice count
- `average_win_rate()`: Evaluates strategy performance

## 🔧 Technical Highlights

- **Higher-Order Functions**: Extensive use of functional programming patterns
- **Strategy Pattern**: Pluggable AI strategies for flexible gameplay
- **Pure vs Non-Pure Functions**: Careful handling of deterministic and random behavior
- **Control Flow**: Complex game state management with multiple rule interactions

## 📊 Strategy Performance

The included strategy analysis tools allow you to:
- Compare win rates between different strategies
- Find optimal dice rolling numbers through simulation
- Develop and test custom strategies

## 🎓 Skills Demonstrated

- Python programming with functional paradigm
- Algorithm design and optimization
- Game theory and probability
- Software architecture and modularity
- Testing and experimentation frameworks

## 📝 License

This project is licensed under the terms included in the LICENSE file.

## 👤 Author

Abraham Wesley Guan

---

*This project was developed as part of CS 61A at UC Berkeley, demonstrating proficiency in Python programming, higher-order functions, and game simulation.*

