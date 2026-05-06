from components import *
from game_engine import *
from game_engine import attack as game_engine_attack
from mp_game_engine import *

from flask import Flask , render_template, jsonify, request

app = Flask(__name__)

user_board = []
user_battleships = create_battleships()
AI_board = []
AI_battleships = create_battleships()

@app.route('/placement', methods = ['GET', 'POST'])
def placement_interface():
    """
    placing the ships on the board from the front end
    """
    global user_board, user_battleships, AI_board, AI_battleships
    user_board = initialise_board()
    AI_board = initialise_board()

    board_size = 10
    if request.method == 'GET':
        return render_template("placement.html", ships = user_battleships, board_size = board_size)
        # recieves data from server
    if request.method == 'POST':
        data = request.get_json()
        # dumps json into the placement.json
        print(data)
        with open("placement.json", "w", encoding = "UTF-8") as f:
            json.dump(data, f)
        #place the ships
        user_board = place_battleships(board = user_board, ships = user_battleships, algorithm = "custom")
        AI_board = place_battleships(board = AI_board, ships = AI_battleships, algorithm = "simple")
        if data:
            success_message = "Success"
        return jsonify({"message": success_message})
    else:
        error_message = "Error"
        return jsonify({"message": error_message})
    
@app.route('/',methods = ['GET'])
def root():
    return render_template('main.html', player_board = user_board)

@app.route('/attack', methods=['GET'])
def attack():
    if request.args:
        x = int(request.args.get('x'))
        y = int(request.args.get('y'))
        # check if the user has hit
        print(AI_board)
        user_attack = game_engine_attack(coordinates = (x, y), board = AI_board, ships = AI_battleships)
        print(user_board)
        AI_coordinates = generate_attack(len(user_board))
        AI_attack = game_engine_attack(coordinates = AI_coordinates, board = user_board, ships = user_battleships)

        user_won = False
        AI_won = False
        # check if game has ended
        if all(ship == 0 for ship in AI_battleships.values()):
            user_won = True
        if all(ship == 0 for ship in user_battleships.values()):
            AI_won = True

        print(AI_battleships)
        print(AI_won, user_won)

        if AI_won:
            return ({'hit': user_attack,
                     'AI_Turn': AI_coordinates,
                     'finished': 'Game Over! AI has won Battleships!'})
        if user_won:
            return ({'hit': user_attack,
                     'AI_Turn': AI_coordinates,
                     'finished': 'Game Over! User has won Battleships!'})
        return {'hit': user_attack, 'AI_Turn': AI_coordinates}
    return jsonify({'error':'Invalid request'})
        
if __name__ == '__main__':
    app.templates_folder = 'templates'
    app.run()