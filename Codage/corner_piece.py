piece1 = [[1,0,0],[1,1,0],[1,0,0]]
piece2 = [[1,0,0],[1,1,1],[0,1,0]]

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

print(corner_piece(piece2))
        


