import random
import json
from components import *
from game_engine import *

players = {}

def generate_attack(board_size): # This generates a random attack from the AI opponent
    x = random.randint(0, board_size - 1)  #this generates an x coordinate (integer) within the valid integers (remember that lists start from 0, and would go up to the board size minus 1- so its within the size of the game board)
    y = random.randint(0, board_size - 1)  # maybe try board_size rather than size becasue could mean ship size
    return x, y

def ai_opponent_game_loop():
    
    print("Welcome, Let's play multiplayer Battleships!")

    user_name = "user"
    user_board = initialise_board()
    user_battleships = create_battleships()
    place_battleships(user_board, user_battleships, "custom")
    players["user"] = {"board": user_board, "ships": user_battleships}

    AI_name = "AI_opponent"
    AI_board = initialise_board()
    AI_battleships = create_battleships()
    place_battleships(AI_board, AI_battleships, "random")
    players["AI_opponent"] = {"board": AI_board, "ships": AI_battleships}

    while True:

        print("User's board:")
        print(user_board)

        print("Input coordinates:\n")
        user_coordinates = cli_coordinates_input()
        user_attack_result = attack(user_coordinates, players["AI_opponent"]["board"], players["AI_opponent"]["ships"])
        if user_attack_result:
            print(f"User has hit: {user_attack_result}")

        print("Opponent's board:")
        print(AI_board)

        AI_coordinates = generate_attack(len(user_board))
        AI_attack_result = attack(AI_coordinates, players["user"]["board"], players["user"]["ships"])
        if AI_attack_result:
            print(f"AI_opponent has hit: {AI_attack_result}")
        
        
        print(players["user"]["ships"])

        
        if all(ship == 0 for ship in players["user"]["ships"]):
            print("Game over! All your battleships were sunk, you lost!")
            break
        elif all(ship == 0 for ship in players["AI_opponent"]["ships"]):
            print("Congratulations! You sunk all the opponent's battleships.")
            break



if __name__ == "__main__":
    ai_opponent_game_loop()
    print(board)