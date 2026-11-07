# Board-Game-Management-System

A Python console application that manages a two-player rotating board game: players, hierarchical teams, scores, a Hall of Fame and game history.

## The game

Two players share an N×N board (N between 3 and 10). On each turn a player chooses one action:

1. **Insert a number.** The number has a decimal point (up to 4 digits on each side) and is written in a chosen base. Every digit must be smaller than the base. The number is placed in an empty cell.
2. **Rotate the board.**

A player wins when a full row, column or diagonal contains numbers with the same value after conversion to base 10. If the board is full and nobody won, the game ends in a tie.

**Scoring:** win +3 points, the loser −1 point (never below 0), tie +1 point for each player.

## Features

* Create, delete and rename players
* Create, delete and rename hierarchical teams (a team can contain players and sub-teams)
* Display players and teams as a tree
* Team score calculated from its players and sub-teams
* Hall of Fame with the top players and teams
* Game history with date, time, winner, loser, rounds and duration
* Input validation (number format, base, board size, cell position)
* Unit tests for board rotation (`unittest`)

## Menus

**Main menu:** New Game, Player Management, Hall of Fame, Game History, Exit.

**Player management:** create / delete player, create / delete group, view players tree, edit player name, edit group name.

## How to run

Requires Python 3.

```
python game_management.py
```

Run the tests:

```
python -m unittest checkcircle
```

## Project structure

| File | Purpose |
|------|---------|
| `game_management.py` | Main menu, player and team management, Hall of Fame, history |
| `boardgameEX2.py` | The board game logic (`boardplay`): moves, rotation, win and tie checks |
| `classstatuse.py` | Base class `Status` (name and score) |
| `classplayer.py` | `Player`, inherits from `Status` |
| `classgroup.py` | `Group`, inherits from `Status`, can contain sub-groups |
| `checkcircle.py` | Unit tests for board rotation |

## Technologies

Python, object-oriented programming (inheritance), recursion for the team tree, `unittest`, `datetime`.

## About

Developed as part of my first-year Software Engineering studies at Ariel University, with a focus on a structured Python application, relationships between objects, and testing.
