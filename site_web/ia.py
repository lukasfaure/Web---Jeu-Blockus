import random 
from piece import *
from fonctions_bases import *
from backend import *

def calculer_placeVide(board):
    a = 0
    for row in board:
        for case in row:
            if case == 0:
                a += 1
    return a     #on compte le nbr de place vide du plateau

def placement_optimal(board, piece, player):
    meilleur_score = 400
    meilleur_placement = None 
    for row in range(len(board)):
        for column in range(len(board[0])):
            try:
                new_board = place_piece(board, piece, column, row, player)               
                score = calculer_placeVide(new_board) #on compte le nbr de place vide
                if score < meilleur_score: #le but est d'obtenir le moins de carreaux possible (carreau= case d'une piece)
                    meilleur_score = score   
                    meilleur_placement = (row, column)
            except ValueError:    #on skip les placements invalides
                pass
    return meilleur_placement 

def choix_meilleure_piece(board, GrapheDesRotations, player):
    meilleur_score = 400
    meilleure_piece = None
    meilleur_placement = None
    for piece_name, piece in GrapheDesRotations.items():
        placement = placement_optimal(board, piece, player)
        if placement:
            row, column = placement
            copy_board = [row[:] for row in board]                                              # on copie le plateau
            try:
                new_board = place_piece(copy_board, piece, column, row, player)
                score = calculer_placeVide(new_board) 
                if score < meilleur_score:
                    meilleur_score = score
                    meilleure_piece = piece_name
                    meilleur_placement = placement
            except ValueError:
                continue                                                                # on ignore les placements invalides

    if meilleure_piece is not None:
        return meilleure_piece, meilleur_placement
    raise ValueError("Aucune pièce valide ne peut être placée.")

def tour_ia(board, joueur_ia, niveau):
    proba = 0.0
    piece_choisie = None
    placement_succes = False

    if niveau == 'facile':
        proba = 0.2
    elif niveau == 'moyen':
        proba = 0.5
    elif niveau == 'difficile':
        proba = 0.8

    try:
        if random.random() < proba:
            piece_choisie, placement = choix_meilleure_piece(board.board, GrapheDesRotations, joueur_ia)
        else:
            for piece_name, piece in GrapheDesRotations.items():
                for row in range(len(board.board)):
                    for column in range(len(board.board[0])):
                        try:
                            board.board = place_piece(board, piece, column, row, joueur_ia)
                            placement_succes = True
                            piece_choisie = piece_name
                            placement = row,column
                            break
                        except ValueError:
                            continue
                    if placement_succes:
                        break
                if placement_succes:
                    break
        if placement_succes:
            return piece_choisie, placement
        raise ValueError("Placement valide non trouvé.")
    except ValueError:
        print("Aucune pièce ne peut être placée")



#il faut envoyer 2 info à html pour qu'il fasse le drag and drop automatiquement.