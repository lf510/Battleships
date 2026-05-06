# ECM1400 Battleships Game

## Overview: 
This project builds a Python application to simulate the game of Battleships on a 10 x 10 grid square. 
This project allows the user to play against an AI opponent on a digital platform, 
using Flask (a web framework in Python).

## Installation: 
To run the project you must have:
Python 3.12.1 
Flask
Pytest 

To install Flask use (for windows):
``` py -m pip install flask ```
To install pytest use (for windows):
``` py -m pip install pytest ```

## Usage:
To run the web server:
``` py main.py ```
To place the battleship go to http://127.0.0.1:5000/placement . After this, you are redirected 
to the root game page http://127.0.0.1:5000 to play battleships. 

## Testing :
For testing components:
``` pytest test_components.py ```
For testing functionality:
``` pytest test_functionality.py ```
For helper functions:
``` pytest test_helper_functions.py ```

## Configuration:
This project is split into four modules: 
components.py
game_engine.py
mp_game_engine.py
and main.py

 The components.py module contains suitable functions required for the simple_game_loop and ai_oppopenet_game_loop. Furthermore, the game_engine.py module contains the simple_game_loop whereby using the simple optional algorithm for placing battleships a game can be played in the consol. Furthermore, the mp_game_engine module allows a multiplayer game of Battleships to be played becasue it contians the ai_opponent_game_loop which uses functions from components.py. Furthermore, the main.py module allows the integration of functions using Flask web interface to allow the user to play against an AI opponent on a digital platform, using Flask (a web framework in Python).

## Self Assesment

This project was able to create a game of battleships within both the python consol and the web interface, so i was content with the result of the project. The functions are supported by docstrings and comments throughout the project to allow the code to be followed clearly. Furthermore, i was able to adapt the place_battleships functions to include three optional algorithms (simple, random, and custom) depending on who the player is and wether its a simple game or a multiplayer game. However, i believe i could of improved with some unique developments of the game beyond requirements. 

## License:
This project is liscenced under the MIT Liscence. (see liscence.txt)

## Author
Candidate Number: 730040968