from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import sqlite3
import json
from fonctions_bases import place_piece  

app = Flask(__name__)
socketio = SocketIO(app)

# Connexion à la base de données (éviter `check_same_thread=False` en production)
DATABASE = "db/game.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Classe Joueur et Board
class Joueur:
    def __init__(self, nom, id):
        self.nom = nom
        self.id = id

class Board:
    def __init__(self, board_data, joueurs):
        self.board = board_data
        self.joueurs = joueurs
        self.joueur_actuel = 0
        self.joueurs_passes = set()

    def joueur_suivant(self):
        self.joueur_actuel = (self.joueur_actuel + 1) % len(self.joueurs)

    def tous_passent(self):
        return len(self.joueurs_passes) == len(self.joueurs)

#route principale
@app.route('/')
def index():
    return render_template("Page_d_accueil.html")
    #return render_template('Page_d_accueil.html')  # Rendu du fichier HTML

# Route pour gérer une partie
@app.route('/game/<int:game_id>')
def manage_game(game_id):
    conn = get_db()
    cursor = conn.cursor()

    # Vérifier si la partie existe
    cursor.execute("SELECT * FROM Partie WHERE id_partie = ?", (game_id,))
    partie = cursor.fetchone()

    if not partie:
        return render_template('partie_non_trouve.html')

    # Vérifier l'état de la partie
    if partie['état'] == "terminée":
        return render_template('partie_finie.html')

    # Charger les joueurs
    cursor.execute("""
        SELECT Joueur.Pseudo 
        FROM Numéro_joueur
        JOIN Joueur ON Numéro_joueur.Pseudo = Joueur.Pseudo
        WHERE Numéro_joueur.id_partie = ?
    """, (game_id,))
    joueurs_data = cursor.fetchall()
    joueurs = [Joueur(nom=row['Pseudo'], id=index) for index, row in enumerate(joueurs_data)]

    # Charger la matrice (plateau de jeu)
    board_data = json.loads(partie['Matrice'])

    conn.close()

    return render_template(
        'game_page.html',
        game_id=game_id,
        board=board_data,
        joueurs=[joueur.nom for joueur in joueurs]
    )

# Événement Socket.IO pour démarrer une partie
@socketio.on('start_game')
def start_game(data):
    game_id = data['game_id']
    conn = get_db()
    cursor = conn.cursor()

    # Charger la matrice
    cursor.execute("SELECT Matrice FROM Partie WHERE id_partie = ?", (game_id,))
    board_data = json.loads(cursor.fetchone()['Matrice'])

    # Charger les joueurs
    cursor.execute("""
        SELECT Joueur.Pseudo 
        FROM Numéro_joueur
        JOIN Joueur ON Numéro_joueur.Pseudo = Joueur.Pseudo
        WHERE Numéro_joueur.id_partie = ?
    """, (game_id,))
    joueurs_data = cursor.fetchall()
    joueurs = [Joueur(nom=row['Pseudo'], id=index) for index, row in enumerate(joueurs_data)]

    # Initialiser le plateau
    board = Board(board_data, joueurs)

    emit('update_board', {
        'board': board.board,
        'joueurs': [joueur.nom for joueur in joueurs]
    })

    conn.close()

# Événement Socket.IO pour gérer les actions des joueurs
@socketio.on('player_action')
def player_action(data):
    action_type = data['action_type']
    game_id = data['game_id']
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT Matrice FROM Partie WHERE id_partie = ?", (game_id,))
    board_data = json.loads(cursor.fetchone()['Matrice'])

    if action_type == 'pass':
        emit('player_passed', {"message": "Le joueur a passé son tour"})
    elif action_type == 'place_piece':
        piece = data['piece']
        x = data['x']
        y = data['y']
        joueur_nom = data['joueur']
        try:
            place_piece(board_data, piece, x, y, joueur_nom)  # Remplir la logique
            cursor.execute("UPDATE Partie SET Matrice = ? WHERE id_partie = ?", (json.dumps(board_data), game_id))
            conn.commit()
            emit('update_board', {"board": board_data})
        except ValueError:
            emit('error', {"message": "Placement non valide"})

    conn.close()




# Route pour afficher le formulaire et traiter les données soumises
@app.route('/co', methods=['POST'])
def connexion():
    conn = sqlite3.connect("db/game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    Pseudo = donnees.get('pseudo')
    Password = donnees.get('password')
    cursor.execute("SELECT Password from Joueur WHERE pseudo = ?", (Pseudo,)) 
    mdp = cursor.fetchone()
    print(mdp)
    if mdp is None or mdp[0] != Password:
        return "Pseudo ou mot de passe faux1"
    else :
        return render_template('page_apres_accueil.html')
        
        
@app.route('/ins', methods=['POST'])        
def inscription():
    conn = sqlite3.connect("db/game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    pseudo = donnees.get('pseudo')
    password = donnees.get('password')
    cursor.execute("INSERT INTO Joueur (Pseudo, Password) VALUES (?, ?)", (pseudo, password))
    conn.commit()
    conn.close()
    return 'okok'

# Route pour se connecter
@app.route('/co', methods=['POST'])
def connexion():
    conn = sqlite3.connect("db/game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    Pseudo = donnees.get('pseudo')
    Password = donnees.get('password')
    cursor.execute("SELECT Password from Joueur WHERE pseudo = ?", (Pseudo,)) 
    mdp = cursor.fetchone()
    print(mdp)
    if mdp is None or mdp[0] != Password:
        return "Pseudo ou mot de passe faux1"
    else :
        return render_template('page_apres_accueil.html')
        
# Route pour s'inscrire  
@app.route('/ins', methods=['POST'])        
def inscription():
    conn = sqlite3.connect("db/game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    pseudo = donnees.get('pseudo')
    password = donnees.get('password')
    cursor.execute("INSERT INTO Joueur (Pseudo, Password) VALUES (?, ?)", (pseudo, password))
    conn.commit()
    conn.close()
    return render_template("Page_d_accueil.html")




# Démarrer le serveur
if __name__ == '__main__':
    socketio.run(app, debug=True)
