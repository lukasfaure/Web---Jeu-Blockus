import copy
from flask import Flask, render_template, request, jsonify, redirect, url_for, g
from flask_socketio import SocketIO, emit, rooms, join_room, leave_room
import sqlite3
import json
from datetime import datetime
import time
from piece import *
from fonctions_bases import * 

class Joueur:
    def __init__(self, nom, num):
        self.nom = nom
        self.numero = num

def trouver_index_joueur(joueurs, numero):
    for i, joueur in enumerate(joueurs):
        if joueur.numero == numero:
            return i
    return None

class Board:
    def __init__(self, board_data, joueurs):
        """
        board_data : matrice 20x20 (ou autre)
        joueurs : liste de Joueur
        """
        self.board = board_data  # [[0, ...], [0, ...], ...]
        self.joueurs = joueurs   # [Joueur(...), Joueur(...), ...]
        self.joueur_actuel = 0   # index dans self.joueurs
        self.joueurs_passes = set()
        self.partie_terminee = False

    def joueur_suivant(self):
        self.joueur_actuel = (self.joueur_actuel + 1) % len(self.joueurs)
        while True:
            self.joueur_actuel = (self.joueur_actuel + 1) % len(self.joueurs)
            if self.joueurs[self.joueur_actuel].numero not in self.joueurs_passes:
                break

    def joueur_actuel_numero(self):
        return self.joueurs[self.joueur_actuel].numero

    def retirer_joueur(self, numero):
        joueur_index = trouver_index_joueur(self.joueurs, numero)
        if joueur_index is not None:
            # Vérifier si c'était le tour du joueur qui abandonne
            joueur_abandonne = (joueur_index == self.joueur_actuel)
            self.joueurs.pop(joueur_index)
            if joueur_abandonne:
                self.joueur_actuel = self.joueur_actuel % len(self.joueurs)
            elif joueur_index < self.joueur_actuel:
                self.joueur_actuel -= 1

    def tous_passent(self):

        return len(self.joueurs_passes) == len(self.joueurs)

    def get_valid_moves(self, num, pieces_disponibles):
        """
        Génère tous les coups valides pour le joueur.
        """
        valid_moves = []
        for piece_name in pieces_disponibles:
            # 4 rotations "a1", "a2", "a3", "a4"
            for rotation_num in range(1, 5):
                rotation = f"{piece_name}a{rotation_num}"
                if rotation not in GrapheDesRotations:
                    continue
                current_piece = GrapheDesRotations[rotation]

                # Parcourt toutes les cases du board pour tester la validité
                for row in range(len(self.board)):
                    for col in range(len(self.board[0])):
                        if IsValid(self.board, current_piece, row, col, num):
                            valid_moves.append((piece_name, rotation, row, col))
        return valid_moves

    def simulate_move(self, piece_matrix, row, col, player_num):
        """simule les mouvement possible sans modifier le plateau"""
        new_board = copy.deepcopy(self) #copie en profondeur 
        place_piece(new_board.board, piece_matrix, col, row, player_num)
        return new_board

    def evaluate(self, player_num):
       """évalue la pertinance du placement en fonction du nombre de case totale """
        my_score = 0
        other_score = 0
        for row in range(len(self.board)):
            for col in range(len(self.board[0])):
                val = self.board[row][col]
                if val == player_num:
                    my_score += 1
                elif val != 0:
                    other_score += 1
        return my_score - other_score



def alpha_beta(board, depth, alpha, beta, current_player_num, other_player_num, pieces_dispos,maximizing_player=True):
    """
    Retourne (best_value, best_move).
    best_value : score estimé
    best_move : (piece_name, rotation_key, row, col) ou None

    Hypothèse simple : 2 joueurs. Si 4 joueurs => adapter la logique de next_player.
    """
    # Condition d'arrêt
    if depth == 0:
        return board.evaluate(current_player_num), None

    # Génération de tous les coups possibles pour current_player_num
    valid_moves = board.get_valid_moves(current_player_num, pieces_dispos[current_player_num])
    if not valid_moves:
        # Aucun coup possible => évalue la position
        return board.evaluate(current_player_num), None

    best_move = None

    if maximizing_player:
        best_value = float('-inf')
        for (piece_name, rotation_key, row, col) in valid_moves:
            piece_matrix = GrapheDesRotations[rotation_key]
            # Simule le coup
            new_board = board.simulate_move(piece_matrix, row, col, current_player_num)

            # Retire la pièce des dispos de ce joueur
            new_pieces_dispos = copy.deepcopy(pieces_dispos)
            new_pieces_dispos[current_player_num].remove(piece_name)

            # Appel récursif
            value, _ = alpha_beta(
                new_board,
                depth - 1,
                alpha,
                beta,
                other_player_num,  # l'adversaire joue
                current_player_num,  # re-basculera sur le joueur initial ensuite
                new_pieces_dispos,
                maximizing_player=False
            )

            if value > best_value:
                best_value = value
                best_move = (piece_name, rotation_key, row, col)

            alpha = max(alpha, best_value)
            if alpha >= beta:
                break  # élagage

        return best_value, best_move

    else:
        # Joueur adverse -> on veut minimiser le score de current_player_num
        best_value = float('inf')
        for (piece_name, rotation_key, row, col) in valid_moves:
            piece_matrix = GrapheDesRotations[rotation_key]
            new_board = board.simulate_move(piece_matrix, row, col, current_player_num)

            new_pieces_dispos = copy.deepcopy(pieces_dispos)
            new_pieces_dispos[current_player_num].remove(piece_name)

            value, _ = alpha_beta(
                new_board,
                depth - 1,
                alpha,
                beta,
                other_player_num,
                current_player_num,
                new_pieces_dispos,
                maximizing_player=True
            )

            if value < best_value:
                best_value = value
                best_move = (piece_name, rotation_key, row, col)

            beta = min(beta, best_value)
            if beta <= alpha:
                break  # élagage

        return best_value, best_move

################################################################################
# Exemple d'utilisation de cette IA
################################################################################

app = Flask(__name__)
socketio = SocketIO(app)

# On imagine que vous avez un Board quelque part
# Exemple : board = Board(board_data=[[0]*20 for _ in range(20)], joueurs=[Joueur("Player1", 1), Joueur("Player2", 2)])
# De même, un dict pour les pièces disponibles par joueur
# pieces_dispos = { 1: {"111", "1121", ...}, 2: {"311", "21", ...} }

@app.route('/')
def index():
    return render_template("Page_d_accueil.html")

@socketio.on('demande_ia')
def handle_ia_turn(data):
    """
    Exemple : on reçoit { 'game_id': ..., 'player_num': 1 }
    On exécute l'IA pour ce joueur si c'est bien son tour.
    """
    game_id = data.get('game_id')
    player_num = data.get('player_num')

    # Récupération du Board depuis quelque part (ex: app.config ou un dict global)
    board = app.config.get('current_board')
    pieces_dispos = app.config.get('pieces_dispos')  # {1: set([...]), 2: set([...])}

    if board is None or pieces_dispos is None:
        emit('ia_move', {'error': 'No board or pieces info available'}, to=request.sid)
        return

    # On choisit l'autre joueur pour un mode 2 joueurs
    # (si plus de joueurs, adapter la logique de next_player)
    if player_num == 1:
        other_player_num = 2
    else:
        other_player_num = 1

    # Lancer alpha-beta
    depth = 2  # profondeur de recherche
    alpha = float('-inf')
    beta = float('inf')

    best_score, best_move = alpha_beta(
        board=board,
        depth=depth,
        alpha=alpha,
        beta=beta,
        current_player_num=player_num,
        other_player_num=other_player_num,
        pieces_dispos=pieces_dispos,
        maximizing_player=True  # si c'est l'IA, on maximise
    )

    if best_move:
        piece_name, rotation_key, row, col = best_move
        piece_matrix = GrapheDesRotations[rotation_key]

        # On place vraiment la pièce sur le board
        place_piece(board.board, piece_matrix, col, row, player_num)
        pieces_dispos[player_num].remove(piece_name)

        emit('ia_move', {
            'player': player_num,
            'piece_name': piece_name,
            'rotation_key': rotation_key,
            'row': row,
            'col': col,
            'best_score': best_score
        }, broadcast=True)
    else:
        # Aucun coup possible => passer
        emit('ia_move', {
            'player': player_num,
            'message': 'No valid moves left, passing turn...',
            'best_score': best_score
        }, broadcast=True)
