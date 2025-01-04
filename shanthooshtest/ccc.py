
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
