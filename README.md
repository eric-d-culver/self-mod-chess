# Self-Modifying Chess

A chess variant where the movement rules of pieces dynamically change based on the positions of pieces on the board.

## Concept

In Self-Modifying Chess, the standard chess rules apply for:
- **Objective**: Capture the opponent's king (checkmate)
- **Capturing**: Pieces capture normally
- **Turns**: Players alternate turns as usual

However, **piece movement is dynamic** and depends on the current board state:

- **For most pieces** (Pawn, Knight, Bishop, Rook, King): The movement abilities of a piece type depend on the positions of **all pieces of that type** on the board, including both your own and your opponent's pieces.

- **For the Queen**: The movement abilities depend on the positions of **all Rooks, Bishops, and Queens** on the board (both colors).

This means that as pieces move and are captured, the movement rules for each piece type will continuously evolve throughout the game, creating a dynamic and strategic gameplay experience where the board itself determines how pieces can move.

## Requirements
This app requires Python and Pygame.  

## Files
This contains the following files:
- modchess.py
- sprites/

## Usage
**modchess.py**
- python modchess.py  
The main game. Not much right now.  

