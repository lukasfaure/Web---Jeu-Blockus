from TournerUnBloc import *



board = NewPlateau()


piece = [[1,0,0],[1,0,0],[1,0,0]]

def corner_piece(piece):  # récupère les coins de la pièce
    
    height = len(piece)
    width = len(piece[0])
    corner = []
    # test si les 4 coins de piece font partie de la pièce ou non 
    
    for i in [0,height-1]:
        for j in [0,width-1]:
            if piece[i][j] == 1 : 
                corner.append((i,j))
                
    # test si sur la premiere/derniere ligne il y a un coin
    
    for i in range(1,width-1):
        if (piece[0][i]==1 and piece[0][i-1]==0) and piece[0][i+1] == 0 :
            corner.append((0,i))
        if (piece[height-1][i]==1 and piece[height-1][i-1]==0) and piece[height-1][i+1] == 0 :
            corner.append((height-1,i))
    
    # test si sur la premiere/derniere colonne il y a un coin
    for i in range(1,height-1):
        if (piece[i][0]==1 and piece[i-1][0]==0) and piece[i+1][0] == 0 :
            corner.append((i,0))
        if (piece[i][width-1]==1 and piece[i-1][width-1]==0) and piece[i+1][width-1] == 0 :
            corner.append((i,0))
    
    # test sur le reste 
    
    for i in range(1,height-1): 
        for j in range(1,width-1):
            if piece[i][j] == 1 :
                nb = 0 # nb représente le nombre de 0 entourrant piece[i][j] de chaque coté (max 4 pour une piece de une case isolé)
                for p in [-1,1]: 
                    for q in [-1,1]: 
                        if piece[i+p][i+q] == 0 :
                            nb += 1
                if nb >= 2 : 
                    corner.append((i,j))
                    
                    
    return corner 
    
    



def nexttocorner(board,piece,row,column,player): # verif qu'un coin de pièce touche bien un autre block allié 
    (a,b) = most_left(piece)
    (c,d)= most_right(piece)
    height = len(piece)
    width = len(piece[0])
    if (( (player and (column,row-a) == (0,0))) or (player ==2 and (row+a,column) == (0,19)) ) or (player ==3 and (row+(height-1-a),column) == (19,19))or (player ==4 and (row+(height-1-a),column) == (19,0)):
        return False
    
    res = False 
    corner = corner_piece(piece) # liste des coords des "coins" de la pièce
    for (x,y) in corner:
        for p in [-1,1]: 
                    for q in [-1,1]:
                        if board[row+x+p][column+y+q] == player :
                            res = True
    return res


def IsValid(board,piece,row,column,player): # vérifie si un placement est valide
    (a,b) = most_left(piece)
    (c,d)= most_right(piece)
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
    

        # regarde si un bloc allié est au dessus / en dessous
    
    for i in range(width):  
        if row != 0 :
            if (( (player and (column,row-a) == (0,0))) or (player ==2 and (row+a,column) == (0,19)) ): # evite de check si c'est les premiers blocks placés
                break
            if board[row-1][column_buff2] == player and piece[0][i]==1 :
                return False
        if row != 19 :
            if (player ==3 and (row+(height-1-a),column) == (19,19))or (player ==4 and (row+(height-1-a),column) == (19,0)):
                break
            if board[row+height][column_buff2] == player and piece[height-1][i]==1:
                return False
        if player or player ==4 :
            column_buff2 += 1
        if player in [2,3]:
            column_buff2 -= 1
    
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
    
    if player == 1 :
        if not( nexttocorner(board,piece,row,column,player) or (column,row-a) == (0,0)) :
            return False
    if player == 2 :
        if not( nexttocorner(board,piece,row,column,player) or (row+a,column) == (0,19)) :
            return False
    if player == 3 :
        if not( nexttocorner(board,piece,row,column,player) or (row+(height-1-a),column) == (19,19)) :
            return False
    if player == 4 :
        if not( nexttocorner(board,piece,row,column,player) or (row+(height-1-a),column) == (19,0)) :
            return False

    return True
    


def most_left(piece): #récup les coord de la case pleine la plus à gauche
    for column in range(len(piece[0])):
        for row in range(len(piece)):
            if piece[row][column] :
                return (row,column)
def most_right(piece): #récup les coord de la case pleine la plus à droite
    for column in range(0,len(piece[0])):
        for row in range(len(piece)):
            if piece[row][column] :
                return (row,column)

def place_piece(board, piece, x, y, player):
    height = len(piece)
    width = len(piece[0])
    if IsValid(board,piece,y,x,player):
        x,y = y,x
        if player or player == 4 : 
            (a,b) = most_left(piece)
            x_copy1, y_copy1 = x,y
            if player : 
                for elt in piece[a]:
                    if elt :
                        board[x][y] = player
                    y += 1
                y = y_copy1
                x -=1
                for i in range(0,a,-1):
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y += 1
                    x -= 1
                x, y = x_copy1+1,y_copy1
                for i in range(a+1,height):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y += 1
                    x+= 1
            else : 
                x , y = x_copy1, y_copy1
                for elt in piece[a]:
                    if elt :
                        board[x][y] = player
                    y += 1
                y = y_copy1
                x -=1
                for i in range(0,a,-1):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y += 1
                    x-= 1
                x = x_copy1 +1
                y = y_copy1
                for i in range(a+1,height):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y += 1
                    x += 1
        
        if player==2 or player == 3 : #pour l'instanr c'est 2 fois les même c normal
            (c,d) = most_right(piece)
            x , y = x_copy1, y_copy1
            if player==2 : 
                for elt in piece[c]:
                    if elt :
                        board[x][y] = player
                    y -= 1
                y = y_copy1
                x -= 1
                for i in range(0,c,-1):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y -= 1
                    x -= 1
                x, y = x_copy1+1,y_copy1
                for i in range(c+1,height):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y -= 1
                    x += 1

            else : 
                x_copy1, y_copy1 = x,y
                for elt in piece[c]:
                    if elt :
                        board[x][y] = player
                    y -= 1
                y = y_copy1
                x-=1
                for i in range(0,c,-1):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y -= 1
                    x-=1
                x, y = x_copy1+1,y_copy1
                for i in range(c+1,height):
                    y = y_copy1
                    for elt in piece[i]:
                        if elt :
                            board[x][y] = player
                        y -= 1
                    x += 1
        
        return board
    
    









def test_blokus_functions():
    # Crée un plateau de 20x20 vide
    board = [[0 for _ in range(20)] for _ in range(20)]
    
    # Test 1: Vérification des coins d'une pièce : ya un pb ici

    # Test 2: Vérification du placement valide dans le coin haut-gauche pour le joueur 1
    piece2 = [[1, 1], [0, 1]]
    is_valid1 = IsValid(board, piece2, 0, 0, 1)
    assert is_valid1, "Test 2 Failed: Placement should be valid for player 1"
    print("Test 2 Passed: IsValid for player 1")

    # Test 3: Placement effectif d'une pièce pour le joueur 1
    board_after_place = place_piece(board, piece2, 0, 0, 1)
    expected_board = [[1, 1] + [0] * 18] + [[0, 1] + [0] * 18] + [[0] * 20 for _ in range(18)]
    assert board_after_place == expected_board, "Test 3 Failed: Incorrect board after placement"
    print("Test 3 Passed: place_piece for player 1")

    # Test 4: Vérification d'un placement non valide (superposition)
    is_valid2 = IsValid(board_after_place, piece2, 0, 0, 1)
    assert not is_valid2, "Test 4 Failed: Placement should not be valid due to overlap"
    print("Test 4 Passed: IsValid for overlap")

    # Test 5: Vérification d'un placement dans un coin incorrect
    is_valid3 = IsValid(board_after_place, piece2, 10, 10, 1)
    assert not is_valid3, "Test 5 Failed: Placement should not be valid in a random spot"
    print("Test 5 Passed: IsValid for invalid corner")

    print("All tests passed successfully!")


# Exécuter les tests
test_blokus_functions()