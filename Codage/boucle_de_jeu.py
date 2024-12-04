    class Joueur:
        def __init__(self, nom, id,):
            self.nom = nom
            self.id = id

    class Board:
        def __init__(self, joueurs, taille_board):
            taille_board= 20
            self.board= [[0 for _ in range(taille_board)]0 for _ in range(taille_board)]
            self.joueurs = joueurs
            self.joueur_actuel = 0
            self.joueur_passe = 0               #le jeu s'aarête quand tout les joueurs passent leur tour

        def joueur_suivant(self):
            self.joueur_actuel = (self.joueur_actuel +1)%len(self.joueurs)     #pour passer au joueur suivant


        def tous_passent(self):
            return self.joueur_passe >= len(self.joueurs)       #test si tout les joueurs passent
        
        

    #boucle de jeu

    def boucle_jeu(Board):
        while Board.tous_passent():
            joueur = Board.joueurs[Board.joueur_actuel]


            passe=  # faut le relier à un bouton sur le site 
            piece= # relier le fait de cliquer sur la pièce à faire correspondre la pièce sur python
            if passe = True:
                Board.joueur_passe += 1
            else:
                try:
                    piece = #la pièce qu'il décide de jouer
                    if isValid(Board.board, piece, row, column,joueur):             #on test si elle passe là ou il veut la placer et si c'est le cas on la place et on remet le compteur de "passe" à 0
                        place_piece(Board.board, piece, x, y, joueur)
                        Board.joueur_passe = 0
                    else:
                        print("Ca marche pas t'es con ou quoi")                 #juste faudra penser à changer le message mais vsy il est tard j'suis mdr de ma blague donc je la laisse
                        continue 
                except ValueError:
                    print("choisis une pièce couillon")                 #de même
                    continue

            Board.joueur_suivant()                      #on passe au joueur suivant
            
        print("Fin de Partie")



                