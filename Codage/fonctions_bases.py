from TournerUnBloc import *

" Les pièces sont placé selon leur case qui se situe en haut à gauche : lorsque le joueur prendra une piece, c'est cette case qui sera le point d'encrage "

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
    height = len(piece)
    width = len(piece[0])
    res = False 
    corner = corner_piece(piece) # liste des coords des "coins" de la pièce
    for (x,y) in corner:
        for p in [-1,1]: 
                    for q in [-1,1]:
                        if board[row+x+p][column+y+q] == player :
                            res = True
    return res


def IsValid(board,piece,row,column,player): # vérifie si un placement est valide
    height = len(piece)
    width = len(piece[0])
    
    #test si les dimensions globale de la pièce rentre dans le plateau
    
    if row - height > 19 or width + column > 19 : 
        return False
    row_buff1, column_buff1 = row, column # copie de row et column 
    
    # test si l'endroit où l'on veut placer la pièce est bien vierge ou s'il y a déjà une autre pièce
    
    for i in range(height): 
        column_buff1 = column # copie de row et column 
        for j in range(width):
            if board[ row_buff1][column_buff1] != 0 : 
                return False
            column_buff1 += 1
        row_buff1 += 1 
        
    # test si le block sera adjacent à un block allié
    row_buff2, column_buff2 = row, column
    

        # regarde si un bloc allié est au dessus 
    
    for i in range(width):  
        if row != 0 :
            if board[row-1][column_buff2] == player and piece[0][i]==1 :
                return False
        if row != 19 :
            if board[row+height][column_buff2] == player and piece[height-1][i]==1:
                return False
        column_buff2 += 1
    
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
        if not( nexttocorner(board,piece,row,column,player) or (column,row) == (19,0)) :
            return False
    if player == 2 :
        if not( nexttocorner(board,piece,row,column,player) or (column,row) == (19,19)) :
            return False
    if player == 3 :
        if not( nexttocorner(board,piece,row,column,player) or (column,row) == (0,19)) :
            return False
    if player == 4 :
        if not( nexttocorner(board,piece,row,column,player) or (column,row) == (0,0)) :
            return False

    return True

def place_piece(board, piece, y, x, player):
    if IsValid(board,piece,y,x,player):
        for row in range(len(piece)):
            for column in range(len(piece[0])):
                if piece[row][column]:
                    board[x][y] = player
                y = y+1
            x = x +1
        return board
    
    


print(place_piece(board,piece,19,0,1))