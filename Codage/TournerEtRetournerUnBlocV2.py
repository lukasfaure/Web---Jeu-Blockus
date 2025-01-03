



listV2 = [(1,[[1]]) , (11,[[1,1]]), (111 , [[1,1,1]]), (21 ,[[1,1],[1,0]]), (1111 , [[1,1,1,1]]), (112 , [[1,1,1],[0,0,1]]), (121 , [[1,1,1],[0,1,0]]), 
(22 , [[1,1],[1,1]]), (1201 , [[1,1,0],[0,1,1]]), (11111 , [[1,1,1,1,1]]), 
(1112 , [[1,1,1,1],[0,0,0,1]]), (11201 , [[1,1,1,0],[0,0,1,1]]) , 
(122 , [[1,1,1],[0,1,1]]), (212 , [[1,1,1],[1,0,1]]), 
(1121 , [[1,1,1,1],[0,0,1,0]]), (131 , [[1,1,1],[0,1,0],[0,1,0]]), 
(311 , [[1,1,1],[1,0,0],[1,0,0]]), (1202 , [[1,1,0],[0,1,1],[0,0,1]]) , 
(20102 , [[1,0,0],[1,1,1],[0,0,1]]), (20201 , [[1,0,0],[1,1,1],[0,1,0]]), 
(91301 , [[0,1,0],[1,1,1],[0,1,0]])]

def TournerUnBlocV2(list):
    RotaBlocs = {}
    for k in range(len(list)):                                  #k représente le bloc numéro k de la liste : "list"
        RotaBlocs[str(list[k][0]) + 'a1'] = list[k][1]
        RotationNum = 1
        N = RotaBlocs[str(list[k][0]) + 'a' + str(RotationNum)]
        RotationNum = 2
        while RotationNum <= 4 :
            L = []
            NombreColonne = len(N[0])                           #Nombre de Colonnes de la pièce précédente
            NombreLigne = len(N)
            for a in range(NombreColonne):
                L.append([])
            for i in range(NombreColonne):                  #i représente la ligne de la future pièce, j représente la colonne de la future pièce
                for j in range(NombreLigne):
                    L[i].append(N[NombreLigne-1-j][i])      
            RotaBlocs[str(list[k][0]) + 'a' + str(RotationNum)] = L
            N = RotaBlocs[str(list[k][0])+ 'a' + str(RotationNum)]
            RotationNum = RotationNum + 1
    return RotaBlocs

GrapheDesRotations = TournerUnBlocV2(listV2)    #Graphe avec toutes les rotations possibles

"""def InverserListe(list):
    L = []
    for i in range (len(list)):
        L.append(list[-i-1])
    return L

def RetournerUnBloc(Matrice,list) :
    for k in range(len(list)):                          #Parcours tous les blocs présent dans la liste (111, 1112,...)
        bloc = list[k][0]
        for m in range(1,5):                            # toutes les rotations
            A = Matrice[(bloc,m)]
            L = InverserListe(A)                        #Inverser les lignes (les 'GROSSES' listes)
            for i in range(len(L)):
                L[i] = InverserListe(L[i])              #Inverser les colonnes (les 'PETITES' listes)
            Matrice[(bloc,-m)] = L
    return Matrice

Graphe = RetournerUnBloc(GrapheDesRotations)    #Graphe final avec toutes les rotations possibles et tout les retournements possibles
"""



"""   Le résultat est sous la forme :
Graphe = { (121, 1) : [[1, 1, 1] , [0, 1, 0]],
 (121, 2): [[0, 1], [1, 1], [0, 1]],
 (121, 3): [[0, 1, 0], [1, 1, 1]],
 (121, 4): [[1, 0], [1, 1], [1, 0]]}  
 ....
 (121, -1) : [[0, 1, 0] , [1, 1, 1]],
 (121, -2) : [[1,0],[1,1],[1,0]],
 ....
      """



    