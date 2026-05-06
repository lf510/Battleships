import random
import json

def initialise_board(size=10):
    """
    Initialise an empty board with None values
    Size has default value 10
    """
    board = []
    for i in range(size):
        row=[]
        for j in range(size):
            row.append(None)
        board.append(row)

    return board 



def create_battleships(filename="battleships.txt"):
    """
    Returns dictionary of ships from reading the 'battleships.txt' file
    Each line represents a type of battleship with the name and size sperated by a colon
    """
    ships = {}
    with open(filename, "r") as file:
        for line in file:
            name, size = line.strip().split(":")
            ships[name] = int(size)
    return ships

def place_battleships(board, ships, algorithm = "simple"):
    """
    Update the empty board with the diffrent types of battleships
    """
    if algorithm == "simple":
        return place_battleships_simple(board, ships)
    elif algorithm == "random":
        return place_battleships_random(board, ships)
    elif algorithm == "custom":
        return place_battleships_custom(board, ships)
    

def place_battleships_simple(board, ships):
    """
    Simple implementation of algorithm argument
    """
    size = len(board)
    row = 0
    # Places each ship horizontally on new rows starting from (0, 0)
    for ship in ships:
        # repeats for every ship in dictionary
        for i in range(ships[ship]):
            board[row][i] = ship
        row += 1
    print(board)
    return board


def place_battleships_random(board, ships):
    """
    Random implementation of algorithm argument
    """
    size = len(board)
    for ship, coordinates in ships.items():

        orientation = 'horizontal' if random.randint(0, 1) == 0 else 'vertical'
        # Place the battleships in random positions and orientations
        if orientation == 'horizontal':
            x = random.randint(0, size - 1)
            y = random.randint(0, size - ships[ship])
        elif orientation == 'vertical':
            x = random.randint(0, size - 1)
            y = random.randint(0, size - ships[ship])
        for i in range(ships[ship]):
            if orientation == 'horizontal':
                board[x][y + i] = ship
            elif orientation == 'vertical':
                board[x - i][y] = ship
    return board

def place_battleships_custom(board, ships, filename = "placement.json"):
    """
    custom implementation of algorithm argument
    """
    size = len(board)
    with open(filename, "r") as file:
        placement_config = json.load(file)
        # load ship placement data
    for ship, coordinates in placement_config.items():
        x, y, orientation = coordinates
        for i in range(ships[ship]):
            print(i)
            if orientation == "h":
                board[int(x)][int(y) + i] = ship
            elif orientation == "v":
                board[int(x) + i][int(y)] = ship
    return board

if __name__ == "__main__":
    board = initialise_board(10)
    ships = create_battleships('battleships.txt')
    print(board)
    place_battleships_simple(board, ships)

