# Atomic Chess

This code allows the user to play the chess variant: Atomic Chess

## Rules of Atomic Chess:
Pieces move the same way as in regular chess.
When a piece makes a capture, the captured piece "explodes". When this happens, any pieces that are placed in any of the 8 immediate surrounding squares gets "blown up" and removed from the game. 
Pawns are the only pieces immune to the explosion, and are not removed from the board.
Win the game by capturing the enemy king, or by capturing a piece close enough to the king to make it "blow up".

## How to run program:

### 1. Through terminal
Place ChessVar.py file in your desired directory
Open a terminal
(Optional but recommended) Create a virtual environment for the program.
  Enter the command "python venv -m .venv" into your terminal to create the virtual environment
  Activate the venv by entering the command "source .venv/bin/activate" if you are using macOS or Linux, or ".\.venv\Scripts\Activate.ps1" for Windows Powershell.
Run the command "python ChessVar.py" and enjoy the game

### 2. Through Software Editing Program
If you are using a program like VS Code, Pycharm, etc. open the file in the editor and run the program without debugging.
