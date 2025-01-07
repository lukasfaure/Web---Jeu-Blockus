from flask import Flask, render_template, request, jsonify, redirect, url_for   
from flask_socketio import SocketIO, emit, rooms, join_room, leave_room
import sqlite3
import json
from fonctions_bases import * 
from datetime import datetime 
from piece import *
import time
import random
from ia import *


mod = None

app = Flask(__name__)
socketio = SocketIO(app)

from flask import g

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("2game.db")
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()

GrapheDesRotations = TournerUnBlocV2(listV2)
print(GrapheDesRotations['1121a1'])


def trouver_index_joueur(joueurs, numero):
    for i, joueur in enumerate(joueurs):
        if joueur.numero == numero:
            return i
    return None  # Retourne None si aucun joueur avec ce numéro

# Classe Joueur et Board
class Joueur:
    def __init__(self, nom, num,est_ia):
        self.nom = nom
        self.numero = num
        self.est_ia = est_ia

    def to_dict(self):
        return {
            "nom": self.nom,
            "numero": self.numero,
            "est_ia": self.est_ia
        }
    
class Board:
    def __init__(self, board_data, joueurs):
        self.board = board_data  
        self.joueurs = joueurs  # Liste de joueurs (Joueur(nom, num))
        self.joueur_actuel = 1  # Index du joueur actif (lié au numéro)
        self.joueurs_passes = set()  # Ensemble des joueurs ayant passé leur tour
        self.partie_terminee = False

    def jsontoboard(self, board_json):
        """Convertit un JSON en un objet Board."""
        board_dict = json.loads(board_json)
        self.board = board_dict.get("plateau")
        self.joueurs = [Joueur(j["nom"], j["numero"],j["est_ia"]) for j in board_dict.get("joueurs", [])]
        self.joueur_actuel = board_dict.get("joueur_actuel", 0)
        self.joueurs_passes = set(board_dict.get("joueurs_passes", []))
        self.partie_terminee = board_dict.get("partie_terminee", False)

    def to_dict(self):
        return {
        "plateau": self.board, 
        "joueurs": [joueur.to_dict() for joueur in self.joueurs],  # Convertir chaque joueur en dict
        "joueur_actuel": self.joueur_actuel,
        "joueurs_passes": list(self.joueurs_passes),  # Convertir l'ensemble en liste pour JSON
        "partie_terminee": self.partie_terminee
        }
    
    def board_create(self,taille=20):
       
        return [[0 for _ in range(taille)] for _ in range(taille)]
    
    def joueur_suivant(self):
        """Passer au joueur suivant."""
        self.joueur_actuel = (self.joueur_actuel % 4) + 1


    def joueur_actuel_numero(self):
        """Retourne le numéro du joueur actif."""
        
        return self.joueur_actuel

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
    def tous_passent(self):
        """Vérifie si tous les joueurs restants ont passé leur tour."""
        return len(self.joueurs_passes) == len(self.joueurs)


def est_tour_ia(board):
    joueur_actuel = board.joueurs[board.joueur_actuel-1]
    return joueur_actuel.est_ia

#route principale
@app.route('/')
def index():
    return render_template("Page_d_accueil.html")


@app.route('/game/solo/<joueurs>')
def game_test(joueurs):
    nom_de_la_room= 1 
    liste_joueurs = json.loads(joueurs)
    joueurs= [Joueur(d["nom"], d["numero"],d["est_ia"]) for d in liste_joueurs]
    print(joueurs)
    print(joueurs)
    print('gametest activé')
    global board
    global mod 
    mod = 1
    board = Board([[0 for i in range(20)] for i in range(20)],joueurs=joueurs)
    board.joueur_actuel = 1
    print(nom_de_la_room)
    socketio.emit('rejoindre_la_room_solo', nom_de_la_room)
    return render_template("page_jeu.html",nom_de_la_room=nom_de_la_room)

@socketio.on('rejoindre_la_room_solo')
def rejoindre_la_room(nom_de_la_r):
    room = nom_de_la_r
    join_room(room)
    print(f"Client {request.sid} a rejoint la room : {room}")
    emit('room_joined', {'room': room}, to=request.sid)  # Réponse au client

@app.route('/game/duo/<game_id>/<pseudo>/<joueurs>')
def gametest(joueurs,game_id,pseudo):
    liste_joueurs = json.loads(joueurs)
    
    joueurs= [Joueur(d["nom"], d["numero"],d['est_ia']) for d in liste_joueurs]
    print(joueurs)
    print('gametest activé')
    global board
    board = Board([[0 for i in range(20)] for i in range(20)],joueurs=joueurs)

    return render_template("page_jeu.html")
# Route pour se connecter
@app.route('/co', methods=['POST'])
def connexion():
    conn = get_db() #ouverture de la bd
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
        return redirect(url_for('connexion_pseudo', pseudo=Pseudo))
    
@app.route('/co<pseudo>')
def connexion_pseudo(pseudo):
    # Permet de met /co"pseudo"
    return render_template('page_apres_accueil.html', pseudo=pseudo)
        
# Route pour s'inscrire  
@app.route('/ins', methods=['POST'])        
def inscription():
    conn = get_db() #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    pseudo = donnees.get('pseudo')
    password = donnees.get('password')
    cursor.execute("INSERT INTO Joueur (Pseudo, Password) VALUES (?, ?)", (pseudo, password))
    conn.commit()
    conn.close()
    return render_template("Page_d_accueil.html")



@app.route('/game/duo/<game_id>/<pseudo>')
def connexion_lobby(game_id, pseudo):
    print(f"{game_id}")
    print('connexion au lobby')
    return render_template("lobby.html")



@socketio.on('rejoindre_la_room')
def rejoindre_la_room(data):
    print('REJOINDRE LA ROOM')
    global joueurs
    game_id=data['game_id']
    pseudo=data['pseudo']
    mode= data['mode']
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Numéro_joueur WHERE id_partie = ?", (game_id,))
    nbr_joueurs = cursor.fetchone()
    nombre_de_joueurs = nbr_joueurs[0]
    print(nombre_de_joueurs)

    if mode == 'duo':
        nom_de_la_room=f"Lobby n°{game_id}"
        join_room(nom_de_la_room)
        conn.commit()
        conn.close()
        emit('player_joined', {"joueurs":[joueur.to_dict() for joueur in joueurs], 'game_id':game_id, 'pseudo':pseudo, 
                                'message': f"{pseudo} a rejoint la partie !", 'nombre_de_joueurs' : nombre_de_joueurs}, to=nom_de_la_room)
        print(nombre_de_joueurs)
        if nombre_de_joueurs == 4:
            print(f"Vous avez rejoint la {nom_de_la_room}")
            time.sleep(2)
            print('fin du sleep')
            """emit("connexion_au_jeu_duo",
                  {"joueurs":[joueur.to_dict() for joueur in joueurs],"game_id":game_id, "pseudo":pseudo,
                    "joueurs":[joueur.to_dict() for joueur in joueurs]})"""
            return
        return

    """if mode == 'trio':
        nom_de_la_room=f"Lobby n°{game_id}"
        join_room(nom_de_la_room)

    user_rooms = rooms(request.sid)  # Liste des rooms associées à cet utilisateur
    print(f"Rooms for user {request.sid}: {user_rooms}")
    print(f"Vous avez rejoint la {nom_de_la_room}")
    emit('player_joined', {'message': f"{pseudo} a rejoint la partie !"}, to=nom_de_la_room)"""

@socketio.on('join_game')
def join_game(data):
    global joueurs
    game_id = data['game_id']
    pseudo = data['pseudo']
    conn = get_db()
    cursor = conn.cursor()
    mode = data['mode']
    # Vérifier si la partie existe
    cursor.execute("SELECT id_partie FROM Partie WHERE id_partie = ?", (game_id,))
    id_partie = cursor.fetchone()
    print(id_partie)
    # Sinon on prévient l'utilisateur
    if not id_partie:
        emit('game_joined', {'success': False, 'message': 'La partie n\'existe pas'})
        return
    id_partie = id_partie[0]
    # Vérifier si la partie est déjà complète
    cursor.execute("SELECT COUNT(*) FROM Numéro_joueur WHERE id_partie = ?", (game_id,))
    nbr_joueurs = cursor.fetchone()
    nombre_de_joueurs = nbr_joueurs[0]
    print('juste avant la bd', nombre_de_joueurs)
    cursor.execute("INSERT INTO Numéro_joueur (Pseudo, id_partie,numéro_joueur) VALUES (?, ?, ?)", 
                   (pseudo,game_id,nombre_de_joueurs + 1))
    conn.commit()
    conn.close()
    nombre_de_joueurs = nombre_de_joueurs + 1
    print(nombre_de_joueurs)
    # Sinon on prévient l'utilisateur
    if mode  == 'duo' :  # Si la partie est déjà pleine
        if  nombre_de_joueurs <= 4:
            print('juste avant game_joined en backend', nombre_de_joueurs)
            joueurs.append(Joueur(pseudo, 4,False))
            emit('game_joined', { 'success': True , 'nombre_de_joueurs':nombre_de_joueurs, 'game_id': game_id, 'pseudo':pseudo, 'messag': f"Bienvenue dans la partie {game_id} !"}, to=request.sid)
            return
        else :
            emit('game_joined', {'success': False, 'message': 'La partie est déjà complète'})
        return
    if mode == 'trio':
        pass
    else :
        return 'nothing'

    conn.commit()
    conn.close()
    print('juste avant le emit de join game')
    # Envoie le message de succès au java
    emit('game_joined', {'success': True, 'game_id': game_id, 'pseudo':pseudo, 'messag': f"Bienvenue dans la partie {game_id} !"}, to=request.sid)





@socketio.on('create_game')
# Connexion à la base de données et insertion d'une nouvelle partie
def add_new_game(data):
    global joueurs
    print('create game lancée')
    mode = data['mode']
    pseudo = data['pseudo']
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Partie")
    idp = cursor.fetchone()[0] + 1 #id de la partie qui correspond au numéro de la partie dans la db ce qui permet d'éviter d'avoir 2 id identiques
    # Convertir le plateau de jeu en chaîne JSON
    board = str([[0 for i in range(20)] for i in range(20)])

    # Requête SQL pour insérer une nouvelle partie
    requete_ajout_partie = """INSERT INTO Partie
                          (id_partie, date_creation, état, dernier_joueur, numéro_dernier_tour, Matrice) 
                           VALUES 
                          (?,?,'en_cours',1,0,?)"""

    # Ajouter les joueurs par défaut en fonction du mode
    """for i in range(1, {"solo": 2, "duo": 3, "trio": 4}[mode]):
        cursor.execute(
            "INSERT INTO Numéro_joueur (id_partie, Pseudo) VALUES (?, ?)",
            (idp, f"Joueur{i}")
        )"""

    # Exécution de la requête d'insertion
    date = str(datetime.now())
    cursor.execute(requete_ajout_partie, (idp,date,board ))
    cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,1)", (pseudo,idp,))
    if mode == 'solo':
        cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,2)", ('IA1',idp,))
        cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,3)", ('IA2',idp,))
        cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,4)", ('IA3',idp,))
        # Créer les objets Joueur pour la classe
        joueurs = [Joueur(pseudo, 1,False),Joueur("IA1", 2,True),Joueur("IA2", 3,True),Joueur("IA3", 4,True)]
        
        # Validation des changements
        conn.commit()
        conn.close()
        print(f"Nouvelle partie ajoutée avec succès. ID: {idp}")

        # Émettre une réponse vers le client pour rediriger
        emit('lance_la_game', {"joueurs":[joueur.to_dict() for joueur in joueurs]})
        return
        # Fermeture de la connexion

    
    if mode == 'duo':
        cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,2)", ('IA1',idp,))
        cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,3)", ('IA2',idp,))
        joueurs = [Joueur(pseudo, 1,False),Joueur("IA1", 2,True),Joueur("IA2", 3,True)]
        # Validation des changements
        conn.commit()
        print("Nouvelle partie ajoutée avec succès. ID: {idp}")
        #On rejoint la salle du lobby
        # Émettre une réponse vers le client pour rediriger
        emit('game_created', {'success': True, 'pseudo': pseudo, 'game_id': idp,"joueurs":[joueur.to_dict() for joueur in joueurs]},  broadcast=False)
        # Fermeture de la connexion
        conn.close()

    if mode == 'trio':
        cursor.execute("INSERT INTO Numéro_joueur (Pseudo,id_partie,numéro_joueur) VALUES (?,?,2)", ('IA1',idp,))
        
        # Validation des changements
        conn.commit()
        print("Nouvelle partie ajoutée avec succès. ID: {idp}")
        #On rejoint la salle du lobby
        # Émettre une réponse vers le client pour rediriger
        emit('game_created', {'success': True, 'pseudo': pseudo, 'game_id': idp}, broadcast=False)
        # Fermeture de la connexion
        conn.close()

        print('fin de create game')
#


# Événement Socket.IO pour gérer les actions des joueurs
@socketio.on('player_action')

def player_action(data):  # il faut rajouter action pass et si tous les joueurs passent et le passage au tour suivant qui sont au dessus mais faut le faire en java et attendre d'avoir bien set up la création de partie 
    """Gère les actions des joueurs."""
    global board
    global mod
    n = board.joueur_actuel
    action_type = data['action_type']
    game_id = data['game_id']
    player = board.joueur_actuel
    print(n)
    if mod ==1 :
         socketio.emit('update_turn',{ "joueur_actuel": board.joueur_actuel_numero()},to=request.sid) 

    if is_not_turn(player):
          socketio.emit('pas_tour', to=request.sid)
          return
    
    if action_type == 'place_piece':
        buff = data['piece']
        piece_name = buff.split("-")[1]
        row = data['row']
        column = data['column']
        piece = GrapheDesRotations[piece_name]

        try:
            board.board = place_piece(board, piece, column, row, player)
            print(board.board)
            # Émettre un résultat de placement réussi
            if mod ==1 :
                     socketio.emit('placement_result',{'success': True, 'index': row * 20 + column,'player':player}, to=request.sid)
            socketio.emit('placement_result',{'success': True, 'index': row * 20 + column,}, to=request.sid)
            print(f'piece_placée{player}')
            print(f"Événement 'placement_result' émis pour partie {game_id}, index: {row * 20 + column}")

        except ValueError as e:
            # En cas de placement invalide message d'erreur
            socketio.emit('placement_result', {'success': False, 'message': str(e)}, to=request.sid)
            return
    
    board.joueur_suivant()
    n = board.joueur_actuel
    print(n)
    if mod ==1 :
         socketio.emit('update_turn',{ "joueur_actuel": board.joueur_actuel_numero()},to=request.sid)    

    socketio.emit(
        'update_turn',{ "joueur_actuel": board.joueur_actuel_numero()},room=f'partie_{game_id}')


@socketio.on('update_turnia')
def update_turnia(data): 
    global board
    print(est_tour_ia(board))
    if est_tour_ia(board):
        joueur = board.joueur_actuel_numero() 
        if joueur ==1 : 
            return 
        jouer_tour_ia( joueur)
        return

"""
def player_action(data): # il faut rajouter action pass et si tous les joueurs passent et le passage au tour suivant
    game_id = data['game_id']
    action_type = data['action_type']
    board = app.config.get(f'game_{game_id}')
    player = data['player']
    if not board:
        emit('error', {"message": "Partie introuvable"})
        return

    joueur_nom = board.joueur_actuel_nom()

    if board.joueur_actuel_est_ia():
        joueur_ia = board.joueur_actuel_numero()
        jouer_tour_ia(board, joueur_ia)
        return

    if action_type == 'pass':
        board.joueurs_passes.add(joueur_nom)
        emit('player_passed', {"joueur": joueur_nom}, broadcast=True)
    elif action_type == 'place_piece':
        piece_name = data['piece']
        row = data['row']
        column = data['column']
        piece = get_matrice(piece_name,TournerUnBlocV2)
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
"""


@socketio.on('jouer_tour_ia')
def jouer_tour_ia(joueur_ia):
    global board
    global mod
    niveau=['facile'] #pour l'instant
    try: 
        piece_choisie, placement = tour_ia(board,joueur_ia,niveau)
        row, column = placement  
        piece = GrapheDesRotations[piece_choisie]
        board.board = place_piece(board, piece, row, column, joueur_ia)
        print(f'ia_piece_placée{joueur_ia}')
        socketio.emit('ia_joue', {
            "joueur": joueur_ia,
            "piece_choisie": piece_choisie,
            "row": row,
            "column": column
        })
        print(board.board)
    except ValueError as e:
        board.joueurs_passes.add(joueur_ia)  
        board.joueur_suivant()
        socketio.emit('ia_echoue', {
            "message": "L'IA n'a pas pu placer sa pièce."
        })
    board.joueur_suivant()
    if mod ==1 :
         socketio.emit('update_turn',{ "joueur_actuel": board.joueur_actuel_numero()},to=request.sid)    




@socketio.on('abandon_game')
def abandon(data):
    #print("Event received") #c'est un test
    #print(f"Data received: {data}") #idem
    game_id = data['game_id']
    pass
    # print(f"Game {game_id} abandoned.")
    player_number = data['player_number']
    player_pseudo = data['player_pseudo']
    players = app.config.get[f'joueurs_{game_id}']
    players.remove(f'{player_pseudo}')
    conn = get_db()
    cursor = conn.cursor()
    update_request = """
        DELETE FROM Numéro_joueur
            WHERE Pseudo = ? AND id_partie = ?;
                            """
    cursor.execute(update_request, (player_pseudo,game_id)) # enlève la table avec le joueur et l'id de la partie pour montrer qu'il a give up
    board.retirer_joueur(player_number)
    emit('abandon_game', {"joueur": player_number}, broadcast=True)
    if len(board.joueurs) == 0:
        emit('game_over', {"message": "Tous les joueurs ont abandonné. Fin de la partie."}, broadcast=True)
    else:
        emit('update_turn', {"joueur_actuel": board.joueur_actuel_numero()}, broadcast=True)
        
        
@socketio.on('pass_turn')
def pass_turn(data):
    """Gestion du passage de tour."""
    game_id = data['game_id']
    player = data['player']
    board = data['board']
    board.joueur_passe(player)
    emit('player_passed', {"joueur": player}, broadcast=True)

    if board.tous_passent():
        emit('game_over', {"message": "Tous les joueurs ont passé leur tour. Fin de la partie."}, broadcast=True)
    else:
        board.joueur_suivant()
        emit('update_turn', {"joueur_actuel": board.joueur_actuel_numero()}, broadcast=True)


@socketio.on('connect')
def handle_connect():
    print("Client connected")

@socketio.on('disconnect')
def handle_disconnect():
    print("Client disconnected")



players_in_rooms = {}

def is_not_turn(player):
    global board
    print("player=",player)
    return not(player == board.joueur_actuel)




if __name__ == "__main__":
    # Pour ceux qui veulent lancer "python backend.py"
    socketio.run(app, host="0.0.0.0", port=5050, debug=True)
    
