import random
from components import *

def attack(coordinates, board, ships): 
    """
    Checks if ships have been hit and updates the dictionary
    """
    x, y = coordinates

    if board[x][y] is not None: 
        target = board[x][y]
        #board[x][y] represents content of cell on board
        ships[target] -= 1
        board[x][y] = None
        # check if battleship has been sunk
        if ships[target] == 0:
            print("Battleship has sunk!")                                     
        return True
    
    else:
        return False


def cli_coordinates_input():
    """
    requests user to input coordinates and formats into tuple
    """
    while True:
        try:
            x = int(input("Input x coordinate for an attack:"))
            y = int(input("Input y coordinate for an attack:"))
            if 0 <= x < 9 and 0 <= y < 9:
                return (x, y)
            else:
                print("Error. Please input valid coordinates.")
        except ValueError:
            print("Error. Please input valid coordinates.")
        return cli_coordinates_input()

def simple_game_loop():

    print('Welcome! Lets play Battleships!')

    board = initialise_board()
    ships = create_battleships()
    place_battleships_simple(board, ships) 
    
    while any(ships[ship] > 0 for ship in ships):
        print('Input coordinates:\n')
        coordinates = cli_coordinates_input()
        print(coordinates)
        
        #check if attack is sucsessfull
        hit = attack(coordinates, board, ships)
        if hit:
            print('Hit! You hit a battleship')
        else:
            print('Miss! You have not hit a battleship')    
    print("Game over")          

if  __name__ == "__main__":
    simple_game_loop()
    print(board)