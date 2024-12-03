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
            self.joueur_actuel = (self.joueur_actuel +1)%len(self.joueurs)


        def tous_passent(self):
            return self.joueur_passe >= len(self.joueurs)
        
        

    #boucle de je

    def boucle_jeu(Board):
        while Board.tous_passent():
            joueur = Board.joueurs[Board.joueur_actuel]


            passe=  # faut le relier à un bouton sur le site 
            if passe = True:
                Board.joueur_passe += 1
            else:
                try:
                    piece = #la pièce qu'il décide de jouer