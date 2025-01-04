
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
    for rotation in range(4):
        for row in range(len(board)):
            for column in range(len(board[0])):
                try:
                    new_board = place_piece(board, piece, column, row, player)               
                    score = calculer_placeVide(new_board) #on compte le nbr de place vide
                    if score < meilleur_score: #le but est d'obtenir le moins de carreaux possible (carreau= case d'une piece)
                        meilleur_score = score   
                        meilleur_placement = (row, column, rotation)
                except ValueError:    #on skip les placements invalides
                    pass

        piece = TournerUnBloc(piece)  #on tourne la pièce à chq itération

    return meilleur_placement 

def place_piece_optimal(board, piece, player):
    meilleur_placement = placement_optimal(board, piece, player)
    if meilleur_placement:
        row, column, rotation = meilleur_placement
        for _ in range(rotation):
            piece = TournerUnBloc(piece)
        return place_piece(board, piece, column, row, player)

    raise ValueError("Placement valide non trouvé")



#backend :
#backend : choix entre placement normal ou optimal
import random 

def tour_ia(board,niveau):
    joueur_nom = board.joueur_actuel_nom()
    proba = 0.0 
    piece_choisi = None
    placement_succes = False

    if niveau == 'facile':
        proba = 0.2
    elif niveau == 'moyen':
        proba = 0.5
    elif niveau == 'difficile':
        proba = 0.8

    for piece_name, piece in GrapheDesRotations.items():
        if random.random() < proba:
            try:
                new_board = place_piece_optimal(board.board, piece, joueur_nom)
                board.board = new_board
                placement_succes = True
                piece_choisi = piece_name
                break
            except ValueError:
                continue
        else:
            for rotation in range(4):  #on regarde pour toutes les rotations
                for row in range(len(board.board)):
                    for column in range(len(board.board[0])):
                        try:
                            new_board = place_piece(board.board, piece, column, row, joueur_nom)
                            board.board = new_board
                            placement_succes = True
                            piece_choisi = piece_name
                            break
                        except ValueError:
                            continue
                    if placement_succes:
                        break
                if placement_succes:
                    break
                piece = TournerUnBlocV2(piece)