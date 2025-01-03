from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import sqlite3
import json
from fonctions_bases import place_piece 
from datetime import datetime 
<<<<<<< HEAD
=======
from piece import *
>>>>>>> a0a51bf (ajout fichier piece)

app = Flask(__name__)
socketio = SocketIO(app)

<<<<<<< HEAD
# Connexion à la base de données (éviter `check_same_thread=False` en production)

connected_players = []
games={}
=======
GrapheDesRotations = TournerUnBlocV2(listV2)

>>>>>>> a0a51bf (ajout fichier piece)
def get_db():
    conn = sqlite3.connect("game.db")
    conn.row_factory = sqlite3.Row
    return conn

# Classe Joueur et Board
class Joueur:
    def __init__(self, nom, num):
        self.nom = nom
        self.numero = num

class Board:
    def __init__(self, board_data, joueurs):
        self.board = board_data  
        self.joueurs = joueurs  
        self.joueur_actuel = 0  
        self.joueurs_passes = set()  # Ensemble des joueurs ayant passé leur tour : set est une structure de donnée , non ordonnée et sans répétition : {1;2;3}
        self.partie_terminee = False

    def joueur_suivant(self):
        self.joueur_actuel = (self.joueur_actuel + 1) % len(self.joueurs)

    def tous_passent(self):
        return len(self.joueurs_passes) == len(self.joueurs)

    def joueur_actuel_nom(self):
        return self.joueurs[self.joueur_actuel].nom

    def terminer_partie(self):
        self.partie_terminee = True

#route principale
@app.route('/')
def index():
    return render_template("Page_d_accueil.html")
    #return render_template('Page_d_accueil.html')  # Rendu du fichier HTML

@app.route('/gametest')
def gametest():
    return render_template("page_jeu.html")

# Route pour se connecter
@app.route('/co', methods=['POST'])
def connexion():
    conn = sqlite3.connect(".\site_web\db\game.db") #ouverture de la bd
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
    conn = sqlite3.connect(".\site_web\db\game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    pseudo = donnees.get('pseudo')
    password = donnees.get('password')
    cursor.execute("INSERT INTO Joueur (Pseudo, Password) VALUES (?, ?)", (pseudo, password))
    conn.commit()
    conn.close()
    return render_template("Page_d_accueil.html")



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
        SELECT Joueur.Pseudo, 
        FROM Numéro_joueur
        JOIN Joueur ON Numéro_joueur.Pseudo = Joueur.Pseudo
        WHERE Numéro_joueur.id_partie = ?
    """, (game_id,))
    joueurs_data = cursor.fetchall()
    joueurs = []
    for row in joueurs_data:
        joueurs.append(Joueur(nom=row['Pseudo'], num=i))
        i += 1

    # Charger la matrice (plateau de jeu)
    board = json.loads(partie['Matrice'])

    conn.close()

    return render_template('game_page.html', game_id=game_id, board=board, joueurs=[joueur.nom for joueur in joueurs])






@socketio.on('create_game')
# Connexion à la base de données et insertion d'une nouvelle partie
def add_new_game():
    conn = sqlite3.connect('')
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Partie")
    idp = cursor.fetchone()[0] + 1 #id de la partie qui correspond au numéro de la partie dans la db ce qui permet d'éviter d'avoir 2 id identiques
    # Convertir le plateau de jeu en chaîne JSON
    board = [[0 for i in range(20)] for i in range(20)]

    # Requête SQL pour insérer une nouvelle partie
    requete_ajout_partie = """INSERT INTO db/game.db
                          (id_partie, date_creation, etat, dernier_joueur, numero_dernier_tour, Matrice) 
                           VALUES 
                          (?,?,'en_cours',1,0,?)"""
    
    # Exécution de la requête d'insertion
    date = str(datetime.now())
    cursor.execute(requete_ajout_partie, (idp,date,board ))

    # Validation des changements
    conn.commit()
    print("Nouvelle partie ajoutée avec succès.")

    # Fermeture de la connexion
    conn.close()

# Événement Socket.IO pour démarrer une partie
@socketio.on('start_game')

def start_game(data):
    game_id = data['game_id']
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT Matrice FROM Partie WHERE id_partie = ?", (game_id,))
    board = json.loads(cursor.fetchone()['Matrice'])

    cursor.execute("""
        SELECT Joueur.Pseudo 
        FROM Numéro_joueur
        JOIN Joueur ON Numéro_joueur.Pseudo = Joueur.Pseudo
        WHERE Numéro_joueur.id_partie = ?
    """, (game_id,))
    joueurs_data = cursor.fetchall()
    joueurs = []
    for row in joueurs_data:
        joueurs.append(Joueur(nom=row['Pseudo'], num=i))
        i += 1
    app.config['jouer_{game_id}'] = joueurs #permet de sauvegarder temporairement les joueurs et y accéder dans d'autres fonctions
    # Initialiser le plateau et la partie
    board = Board(board, joueurs)
    app.config['board'] = board
    # Émettre l'état initial du jeu
    emit('update_board', {'board': board.board, 'joueurs': [joueur.nom for joueur in joueurs]})

    conn.close()


# Événement Socket.IO pour gérer les actions des joueurs
@socketio.on('player_action')

def player_action(data):
    """Gère les actions des joueurs."""
    game_id = data['game_id']
    action_type = data['action_type']
    board = games.get(game_id)

    if not board:
        emit('error', {"message": "Partie introuvable"})
        return

    joueur_nom = board.joueur_actuel_nom()

    if action_type == 'pass':
        board.joueurs_passes.add(joueur_nom)
        emit('player_passed', {"joueur": joueur_nom}, broadcast=True)
    elif action_type == 'place_piece':
        piece = data['piece']
        x = data['x']
        y = data['y']
        try:
            place_piece(board.board, piece, x, y, joueur_nom)
            board.joueurs_passes.clear()  # Réinitialiser les passes si une pièce est placée
            emit('update_board', {"board": board.board}, broadcast=True)
        except ValueError:
            emit('error', {"message": "Placement non valide"})
            return

    # Vérifier si tous les joueurs ont passé leur tour
    if board.tous_passent():
        emit('game_over', {"message": "Tous les joueurs ont passé leur tour. Fin de la partie."}, broadcast=True)

    # Passer au joueur suivant
    board.joueur_suivant()


@socketio.on('abandon_game')
def abandon(data):
    #print("Event received") #c'est un test
    #print(f"Data received: {data}") #idem
    game_id = data['game_id']
    pass
    # print(f"Game {game_id} abandoned.")
    player_number = data['player_number']
    player_pseudo = data['player_pseudo']
    board = games.get(game_id)
    players = app.config.get[f'joueurs_{game_id}']
    players.remove(f'{player_pseudo}')
    conn = sqlite3.connect('game.db')
    cursor = conn.cursor()
    update_request = """
        DELETE FROM Numéro_joueur
            WHERE Pseudo = ? AND id_partie = ?;
                            """
    cursor.execute(update_request, (player_pseudo,game_id)) # enlève la table avec le joueur et l'id de la partie pour montrer qu'il a give up

    # informer 
    socketio.emit('abandon_game', {
        'game_id': game_id,
        'player_number': player_number
    }, broadcast=True)

    

@socketio.on('join_game')
def handle_join_game():
    global connected_players

    if len(connected_players) >= 4:
        # Refuser si le nombre max de joueurs est atteint
        emit('assign_player_id', {'playerId': None, 'message': 'Partie complète'})
        return

    # Assigner un nouvel ID (1 à 4) basé sur l'ordre de connexion
    new_player_id = len(connected_players) +1
    connected_players.append(new_player_id)

    # Informer le joueur de son ID
    emit('assign_player_id', {'playerId': new_player_id, 'message': 'Bienvenue dans la partie'})


    # Diffuser la liste des joueurs à tous les clients
    socketio.emit('update_players', {'players': connected_players}, broadcast=True



@socketio.on('connect')
def handle_connect():
    print("Client connected")

@socketio.on('disconnect')
def handle_disconnect():
    print("Client disconnected")



# Démarrer le serveur
if __name__ == '__main__':
    socketio.run(app, debug=True)
