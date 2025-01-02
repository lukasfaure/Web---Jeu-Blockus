

piece = [[1,0,0],[1,0,0],[1,0,0]]

def corner_piece(piece):
    Hauteur = len(piece)
    Largeur = len(piece[0])
    L = []
    h = 0
    while h <= Hauteur-1:
        l = 0
        while l <= Largeur-1:
            if piece[h][l] == 1:
                if (h == 0 or h == Hauteur-1) and (l == 0 or l == Largeur -1):
                    L.append((h,l))
                elif h == 0:
                    if piece[h][l-1] == 0 or piece[h][l+1] == 0:
                        L.append((h,l))
                elif h == Hauteur-1:
                    if piece[h][l-1] == 0 or piece[h][l+1] == 0:
                        L.append((h,l))
                elif l == 0:
                    if piece[h-1][l] == 0 or piece[h+1][l] == 0:
                        L.append((h,l))
                elif l == Largeur-1 and piece[h][l] == 1:
                    if piece[h-1][l] == 0 or piece[h+1][l] == 0:
                        L.append((h,l))
                else :
                    if (piece[h][l-1] == 0 or piece[h][l+1] == 0) and (piece[h-1][l] == 0 or piece[h+1][l] == 0):
                        L.append((h,l))
            l = l + 1 
        h = h + 1
    return L
    

def is_in_starting_corner(piece, row, column, player):

    #Vérifie si une cellule pleine de la pièce, se trouve dans le coin de départ du joueur.

    # Coordonnées des coins de départ pour chaque joueur
    starting_positions = {1: (0, 0), 2: (0, 19), 3: (19, 19), 4: (19, 0)}
    target_row, target_col = starting_positions[player]

    # Trouver la cellule pleine la plus en bas à droite et la plus à gauche
    (c, d) = most_right_bottom(piece)
    (a, b) = most_left_up(piece)
    (e,f) = most_left_bottom(piece)
    (g,h) = most_right_up(piece)


    # Calculer la position réelle de la cellule ancrée selon le joueur
    if player == 1:  # Coin haut-gauche
        actual_row = row - c
        actual_col = column - d + b
    elif player == 2:  # Coin haut-droit
        actual_row = row - c 
        actual_col = column  - d + h
    elif player == 3:  # Coin bas-droit
        actual_row = row 
        actual_col = column 
    elif player == 4:  # Coin bas-gauche
        actual_row = row 
        actual_col = column - d + f
    else:
        return False  # Joueur invalide

    # Vérifier si la cellule se trouve dans le coin de départ
    return (actual_row, actual_col) == (target_row, target_col)
"""
def nexttocorner(board,piece,row,column,player): # verif qu'un coin de pièce touche bien un autre block allié 
    (a,b) = most_left(piece)
    (c,d)= most_right_bottom(piece)
    height = len(piece)
    width = len(piece[0])
    if is_in_starting_corner(piece, row, column, player):
        return False
    
    res = False 
    corner = corner_piece(piece) # liste des coords des "coins" de la pièce
    for (x,y) in corner:
        for p in [-1,1]: 
                    for q in [-1,1]:
                        if board[row+x+p][column+y+q] == player :
                            res = True
    return res
"""
def nexttocorner(board, piece, row, column, player):
    """
    Vérifie qu'un coin de la pièce touche un autre bloc allié par un coin.
    """
    # Obtenez les dimensions de la pièce
    height = len(piece)
    width = len(piece[0])

    # Récupérer les coins de la pièce
    corners = corner_piece(piece)  # Liste des coordonnées des coins de la pièce

    # Initialiser la vérification
    for (x, y) in corners:
        for p in [-1, 1]:  # Vérification dans les directions adjacentes
            for q in [-1, 1]:
                # Calculer les coordonnées globales
                global_row = row - (height - 1 - x) + p
                global_col = column - (width - 1 - y) + q

                # Vérifiez si les coordonnées sont dans les limites du plateau
                if 0 <= global_row < len(board) and 0 <= global_col < len(board[0]):
                    # Vérifiez si c'est un bloc allié
                    if board[global_row][global_col] == player:
                        return True  # Un coin touche un bloc allié
    return False  # Aucun coin ne touche un bloc allié

def IsValid(board,piece,row,column,player): # vérifie si un placement est valide
    (a,b) = most_left(piece)
    (c,d)= most_right_bottom(piece)
    if player == 1 : 
        height = len(piece)
        width = len(piece[0])
    
    #test si les dimensions globale de la pièce rentre dans le plateau
    
        if (row + (height-1-a) > 19 or width + column>19) or row - a <0 :
            return False
        row_buff1, column_buff1 = row, column # copie de row et column 
    
    # test si l'endroit où l'on veut placer la pièce est bien vierge ou s'il y a déjà une autre pièce
    
        
        column_buff1, row_buff1 = column,row
        for i in range(width):
            if board[row][column_buff1] :
                return False
            column_buff1 += 1
            
        column_buff1, row_buff1 = column,row-1
                
        for i in range(0,c,-1):
            column_buff1 = column
            for j in range(width):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 += 1
            row_buff1 -= 1
                    
        column_buff1, row_buff1 = column,row+1
        for i in range(c+1,height):
            column_buff1 = column
            for j in range(width):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 += 1
            row_buff1 += 1
            
    if player == 4 : 
        height = len(piece)
        width = len(piece[0])
    
    #test si les dimensions globale de la pièce rentre dans le plateau
    
        if(row + (height-1-a) > 19 or width + column>19) or row - a <0 :
            return False
        row_buff1, column_buff1 = row, column # copie de row et column 
    
    # test si l'endroit où l'on veut placer la pièce est bien vierge ou s'il y a déjà une autre pièce
    
        
        column_buff1, row_buff1 = column,row
        for i in range(width):
            if board[row][column_buff1] :
                return False
            column_buff1 += 1
            
        column_buff1, row_buff1 = column,row-1
                
        for i in range(0,c,-1):
            column_buff1 = column
            for j in range(width):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 += 1
            row_buff1 -= 1
                    
        column_buff1, row_buff1 = column,row+1
        for i in range(c+1,height):
            column_buff1 = column
            for j in range(width):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 += 1
            row_buff1 += 1
            
            
            
    if player == 2 : 
        height = len(piece)
        width = len(piece[0])
    
    #test si les dimensions globale de la pièce rentre dans le plateau
    
        if (row + (height-c) > 19 or (-width + column)<0) or row - c <0 : 
            return False
        row_buff1, column_buff1 = row, column # copie de row et column 
    
    # test si l'endroit où l'on veut placer la pièce est bien vierge ou s'il y a déjà une autre pièce
        
        column_buff1, row_buff1 = column,row
        for i in range(width):
            if board[row][column_buff1] :
                return False
            column_buff1 -= 1
            
        column_buff1, row_buff1 = column,row-1
                
        for i in range(0,c,-1):
            column_buff1 = column
            for j in range(width):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 -= 1
            row_buff1 -= 1
                    
        column_buff1, row_buff1 = column,row+1
        for i in range(c+1,height):
            column_buff1 = column
            for j in range(width):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 -= 1
            row_buff1 += 1
            
            
    if player == 3 : 
        height = len(piece)
        width = len(piece[0])
    
    #test si les dimensions globale de la pièce rentre dans le plateau
    
        if (row + (height-1-c) > 19 or (-width + column)<0) or row - c <0  : 
            return False
        row_buff1, column_buff1 = row, column # copie de row et column 
    
    # test si l'endroit où l'on veut placer la pièce est bien vierge ou s'il y a déjà une autre pièce
    
        
        column_buff1, row_buff1 = column,row
        for i in range(column_buff1):
            if board[row][column_buff1] :
                return False
            column_buff1 -= 1
            
        column_buff1, row_buff1 = column,row-1
                
        for i in range(0,c,-1):
            column_buff1 = column
            for j in range(column):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 -= 1
            row_buff1 -= 1
                    
        column_buff1, row_buff1 = column,row+1
        for i in range(c+1,height):
            column_buff1 = column
            for j in range(column):
                if board[row_buff1][column_buff1] :
                    return False
                column_buff1 -= 1
            row_buff1 += 1
            
            
            
    # test si le block sera adjacent à un block allié
    row_buff2, column_buff2 = row, column
    

    # Regarde si un bloc allié est au-dessus / en dessous
    for i in range(width):  
        if row != 0:  # Vérifie si ce n'est pas la première ligne
            if ((player == 1 and (column - b, row - c) == (0, 0)) or 
                (player == 2 and (row - c, column + (width - 1 - b)) == (0, 19)) or 
                (player == 3 and (row + (height - 1 - c), column + (width - 1 - b)) == (19, 19)) or 
                (player == 4 and (row + (height - 1 - c), column - b) == (19, 0))):  
            # Vérifie les coins spécifiques
                break
            if board[row - 1][column_buff2] == player and piece[0][i] == 1:
                return False
        if row != 19:  # Vérifie si ce n'est pas la dernière ligne
            if ((player == 1 and (column - b, row - c) == (0, 0)) or 
            (player == 2 and (row - c, column + (width - 1 - b)) == (0, 19)) or 
            (player == 3 and (row + (height - 1 - c), column + (width - 1 - b)) == (19, 19)) or 
            (player == 4 and (row + (height - 1 - c), column - b) == (19, 0))):  
                break
            if board[row + height][column_buff2] == player and piece[height - 1][i] == 1:
                return False
        if player in [1, 4]:  # Joue dans les coins haut-gauche et bas-gauche
            column_buff2 += 1  # Déplace à droite
        if player in [2, 3]:  # Joue dans les coins haut-droite et bas-droite
            column_buff2 -= 1  # Déplace à gauche
    
        # regarde si un bloc allié est sur le côté 
    row_buff2, column_buff2 = row, column
    
    for i in range(height):  
        if column != 0 :
            if board[row_buff2][column-1] == player and piece[i][0]==1 :
                return False
        if column != 19 :
            if board[row_buff2][column + width] == player and piece[i][width-1]==1:
                return False
        row_buff2 += 1
    
    # vérif si soit le block est placé dans le coin du joueur soit qu'il y ai un block allié dans un de ses coins
    
    # Vérification : soit le bloc est placé dans le coin du joueur, soit un bloc allié touche un coin
    (c, d) = most_right_bottom(piece)  # Coordonnées de la case en bas à droite de la pièce
    (a,b)= most_left(piece)
    if not (nexttocorner(board, piece, row, column, player) or is_in_starting_corner(piece,row,column,player)):
        return False


    return True
    
def most_right(piece): #récup les coord de la case pleine la plus à droite
    for column in range(0,len(piece[0])):
        for row in range(len(piece)):
            if piece[row][column] :
                return (row,column)


def most_left(piece): #récup les coord de la case pleine la plus à gauche
    for column in range(len(piece[0])):
        for row in range(len(piece)):
            if piece[row][column] :
                return (row,column)

def most_left_up(piece):
    # Récupère les coordonnées de la cellule pleine la plus à gauche sur la première ligne
    row = 0  
    for column in range(len(piece[row])):
        if piece[row][column] == 1:
            return (row, column)

def most_right_bottom(piece):
    # Récupère les coordonnées de la cellule pleine la plus à droite sur la dernière ligne
    row = len(piece) - 1  # Toujours la dernière ligne
    for column in range(len(piece[row]) - 1, -1, -1):  # Parcours de droite à gauche
        if piece[row][column] == 1:
            return (row, column)
        
def most_left_bottom(piece):
    # Récupère les coordonnées de la cellule pleine la plus à gauche sur la dernière ligne
    row = len(piece) - 1  # Toujours la dernière ligne
    for column in range(len(piece[row])):  # Parcours de gauche à droite
        if piece[row][column] == 1:
            return (row, column)
        
def most_right_up(piece):
    # Récupère les coordonnées de la cellule pleine la plus à droite sur la première ligne
    row = 0  # Toujours la première ligne
    for column in range(len(piece[row]) - 1, -1, -1):  # Parcours de droite à gauche
        if piece[row][column] == 1:
            return (row, column)

def place_piece(board, piece, x, y, player):
    new_board = board.copy()
    height = len(piece)
    width = len(piece[0])

    # Trouver la cellule pleine la plus en bas à droite
    (c, d) = most_right_bottom(piece)

    # Vérifier si le placement est valide
    if IsValid(board, piece, x, y, player):
        # Parcourir la matrice de la pièce
        for i in range(height):
            for j in range(width):
                if piece[i][j] == 1:  # Si la cellule de la pièce est occupée
                    # Calculer la position réelle sur le plateau
                    new_board[y - (c - i)][x - (d - j)] = player
        return new_board

    # Lever une exception si le placement est invalide
    raise ValueError("Placement non valide")
    