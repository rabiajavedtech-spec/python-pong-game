#  Pong Game — Python 🏓

A classic **Pong game recreated with Python and Turtle!** 

This project is part of my **100 Days of Python** journey and was a great opportunity to practice **Object-Oriented Programming (OOP)** by turning separate classes and pieces of logic into a complete playable game.

## 🎮 About the Game

Pong is a classic two-player game where each player controls a paddle and tries to prevent the ball from passing their side of the screen.

In my version:

*  **Left Player** controls the blue paddle
*  **Right Player** controls the red paddle
*  The ball bounces off the walls and paddles
*  A player earns a point when their opponent misses the ball

## ✨ Game Features

*  Two-player keyboard controls
*  Smooth paddle movement
*  Automatic ball movement
*  Ball bouncing and direction changes
*  Paddle collision detection
*  Wall collision detection
*  Automatic score tracking
*  Custom Pong-inspired design
*  Classic center divider
*  Object-Oriented project structure

## 🕹️ Controls

| Player   | Move Up | Move Down |
| -------- | ------- | --------- |
| 🔵 Left  | `W`     | `S`       |
| 🔴 Right | `↑`     | `↓`       |

## 🧠 What I Learned

Building this game helped me strengthen my understanding of:

* Object-Oriented Programming
* Classes and objects
* Inheritance
* Methods and attributes
* Working with multiple objects
* Keyboard event handling
* Collision detection
* Game loops and animation
* Debugging and problem-solving
* Organizing Python projects across multiple files

One of the biggest lessons was understanding that **a paddle collision is not a score** — the ball must actually pass the paddle before the opponent earns a point.

## 📂 Project Structure

```text
python-pong-game/
│
├── main.py
├── paddle.py
├── ball.py
├── scoreboard.py
└── README.md
```

### `main.py`

Controls the game loop, keyboard inputs, collisions, and overall game logic.

### `paddle.py`

Contains the `Paddle` class and handles paddle creation and movement.

### `ball.py`

Contains the `Ball` class and handles ball movement, bouncing, and resetting.

### `scoreboard.py`

Contains the `Scoreboard` class and manages player scores.

## 🛠️ Built With

* **Python**
* **Turtle**
* **Object-Oriented Programming**

## 📚 Part of My Python Journey

This project is part of my **100 Days of Python** learning journey, where I'm building projects to turn the concepts I learn into practical applications.



