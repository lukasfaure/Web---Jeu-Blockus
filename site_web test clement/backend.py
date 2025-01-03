from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import sqlite3
import json
from fonctions_bases import place_piece 
from datetime import datetime 
from piece import *

app = Flask(__name__)
socketio = SocketIO(app)

GrapheDesRotations = TournerUnBlocV2(listV2)

# Connexion à la base de données (éviter `check_same_thread=False` en production)


def get_db():
    conn = sqlite3.connect("game.db")
    conn.row_factory = sqlite3.Row
    return conn

# Classe Joueur et Board
class Joueur:
    def __init__(self, nom, num):
        self.nom = nom
        self.numero = num
        
def trouver_index_joueur(joueurs, numero):
    for i, joueur in enumerate(joueurs):
        if joueur.numero == numero:
            return i
    return None  # Retourne None si aucun joueur avec ce numéro

class Board:
    def __init__(self, board_data, joueurs):
        self.board = board_data  
        self.joueurs = joueurs  # Liste de joueurs (Joueur(nom, num))
        self.joueur_actuel = 0  # Index du joueur actif (lié au numéro)
        self.joueurs_passes = set()  # Ensemble des joueurs ayant passé leur tour
        self.partie_terminee = False

    def joueur_suivant(self):
        """Passer au joueur suivant."""
        self.joueur_actuel = (self.joueur_actuel + 1) % len(self.joueurs)

    def joueur_actuel_numero(self):
        """Retourne le numéro du joueur actif."""
        return self.joueurs[self.joueur_actuel].numero

    def retirer_joueur(self, numero):
        """Supprime un joueur par son numéro et ajuste l'index du joueur actif."""
        joueur_index = trouver_index_joueur(self.joueurs, numero)
        if joueur_index is not None:
            # Vérifier si c'est le tour du joueur qui abandonne
            joueur_abandonne = (joueur_index == self.joueur_actuel)

            # Supprimer le joueur
            self.joueurs.pop(joueur_index)

            # Réajuster l'index du joueur actif
            if joueur_abandonne:
                # Si c'était son tour, passer au joueur suivant
                self.joueur_actuel = self.joueur_actuel % len(self.joueurs)
            elif joueur_index < self.joueur_actuel:
                # Si un joueur précédent est supprimé, ajuster l'index
                self.joueur_actuel -= 1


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
connected_players = []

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
    socketio.emit('update_players', {'players': connected_players}, broadcast=True)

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
    board = app.config.get(f'game_{game_id}')
    player = data['player']
    if not board:
        emit('error', {"message": "Partie introuvable"})
        return

    joueur_nom = board.joueur_actuel_nom()

    if action_type == 'pass':
        board.joueurs_passes.add(joueur_nom)
        emit('player_passed', {"joueur": joueur_nom}, broadcast=True)
    elif action_type == 'place_piece':
        piece_name = data['piece']
        row = data['row']
        column = data['column']
        piece = piece_dico.get(piece_name)
        try:
            # Tente de placer la pièce
            updated_board = place_piece(board.board, piece, row, column, player)
            board.board = updated_board  # Mettre à jour le plateau dans l'état
            socketio.emit('placement_result', {
                'success': True,
                'index': row * 20 + column,
                'board': board.board  # Optionnel : Diffuser l'état du plateau
            }, broadcast=True)
        except ValueError as e:
            # En cas de placement invalide, envoyer un message d'erreur
            emit('placement_result', {'success': False, 'message': str(e)}, to=request.sid)
            return

    # Vérifier si tous les joueurs ont passé leur tour
    if board.tous_passent():
        socketio.emit('game_over', {"message": "Tous les joueurs ont passé leur tour. Fin de la partie."}, broadcast=True)

    # Passer au joueur suivant
    board.joueur_suivant()
    socketio.emit('update_turn', {"joueur_actuel": board.joueur_actuel_numero()}, broadcast=True)


@socketio.on('abandon_game')

def abandon(data):
    # Récupérer les informations de la requête
    game_id = data['game_id']
    player_number = data['player_number']
    player_pseudo = data['player_pseudo']

    # Charger le plateau et la liste des joueurs depuis la configuration
    board = app.config.get(f'game_{game_id}')
    players = app.config.get(f'joueurs_{game_id}')

    if not board or not players:
        emit('error', {"message": "Partie introuvable ou joueurs introuvables"}, to=request.sid)
        return

    # Supprimer le joueur des données locales
    if player_pseudo in players:
        players.remove(player_pseudo)

    # Supprimer le joueur de la base de données
    conn = sqlite3.connect('game.db')
    cursor = conn.cursor()
    update_request = """
        DELETE FROM Numéro_joueur
        WHERE Pseudo = ? AND id_partie = ?;
    """
    cursor.execute(update_request, (player_pseudo, game_id))
    conn.commit()
    conn.close()

    # Vérifier si un seul joueur reste
    if len(board.joueurs) == 1:
        board.terminer_partie()
        socketio.emit('game_over', {"message": f"{board.joueurs[0].nom} a gagné, tous les autres joueurs ont abandonné."}, broadcast=True)
        return

    # Retirer le joueur de la partie
    board.retirer_joueur(player_number)

    # Informer les autres joueurs de l'abandon
    socketio.emit('player_abandoned', {
        "game_id": game_id,
        "player_number": player_number,
        "player_pseudo": player_pseudo
    }, broadcast=True)

    # Émettre une mise à jour générale sur l'état du jeu
    socketio.emit('update_players', {
        "game_id": game_id,
        "remaining_players": [joueur.nom for joueur in board.joueurs],
        "current_turn": board.joueur_actuel_numero()
    }, broadcast=True)



@socketio.on('connect')
def handle_connect():
    print("Client connected")

@socketio.on('disconnect')
def handle_disconnect():
    print("Client disconnected")



# Démarrer le serveur
if __name__ == '__main__':
    socketio.run(app, debug=True)
