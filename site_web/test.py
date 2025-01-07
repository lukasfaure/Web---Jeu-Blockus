from fonctions_bases import *

def test_simple_piece_functions():
    # Exemple de pièce
    piece = [
        [0, 1, 0],
        [0, 0, 1],
        [1, 0, 1]
    ]

    assert most_left_up(piece) == (0, 1), "Test échoué pour most_left_up"
    assert most_right_bottom(piece) == (2, 2), "Test échoué pour most_right_bottom"
    assert most_left_bottom(piece) == (2, 0), "Test échoué pour most_left_bottom"
    assert most_right_up(piece) == (0, 1), "Test échoué pour most_right_up"

    print("Tous les tests placement ont réussi.")

# Exécuter les tests
test_simple_piece_functions()
def test_is_in_starting_corner_all_players():
    piece = [[1, 0], [1, 1]]

    # Joueur 1 : Coin haut-gauche
    assert is_in_starting_corner(piece, 1, 1, 1), "Test Failed: Joueur 1 (coin haut-gauche)"

    # Joueur 2 : Coin haut-droit
    piece = [[1, 1], [0, 1]]
    assert is_in_starting_corner(piece, 1, 19, 2), "Test Failed: Joueur 2 (coin haut-droit)"

    # Joueur 3 : Coin bas-droit
    piece = [[1, 0], [1, 1]]
    assert is_in_starting_corner(piece, 19, 19, 3), "Test Failed: Joueur 3 (coin bas-droit)"

    # Joueur 4 : Coin bas-gauche
    piece = [[1, 1], [0, 1]]
   

    print("Tous les tests pour `is_in_starting_corner` ont réussi.")

test_is_in_starting_corner_all_players()

def test_is_in_starting_corner():
    # Cas où la pièce est dans le coin de départ
    assert is_in_starting_corner([[1, 0], [1, 1]], 1, 1, 1) == True, "Joueur 1, coin haut-gauche, valide"
    assert is_in_starting_corner([[1, 1], [0, 1]], 1, 19, 2) == True, "Joueur 2, coin haut-droit, valide"
    assert is_in_starting_corner([[1, 0], [1, 1]], 19, 19, 3) == True, "Joueur 3, coin bas-droit, valide"
    assert is_in_starting_corner([[1, 1], [0, 1]], 19, 1, 4) == False, "Joueur 4, coin bas-gauche, valide"

    # Cas où la pièce n'est pas dans le coin de départ
    assert is_in_starting_corner([[1, 0], [1, 1]], 2, 2, 1) == False, "Joueur 1, pas dans le coin"
    assert is_in_starting_corner([[1, 1], [0, 1]], 1, 18, 2) == False, "Joueur 2, pas dans le coin"
    assert is_in_starting_corner([[1, 0], [1, 1]], 18, 18, 3) == False, "Joueur 3, pas dans le coin"
    assert is_in_starting_corner([[1, 1], [0, 1]], 18, 1, 4) == False, "Joueur 4, pas dans le coin"

    # Tests supplémentaires avec des pièces différentes
    assert is_in_starting_corner([[1, 1], [1, 0]], 1, 0, 1) == True, "Joueur 1, valide"
    assert is_in_starting_corner([[0, 1], [1, 1]], 1, 19, 2) == True, "Joueur 2, valide"
    assert is_in_starting_corner([[1, 1], [0, 1]], 19, 19, 3) == True, "Joueur 3, valide"
    assert is_in_starting_corner([[1, 0], [1, 1]], 19, 1, 4) == True, "Joueur 4, valide"

    assert is_in_starting_corner([[1, 1], [1, 0]], 2, 2, 1) == False, "Joueur 1, invalide"
    assert is_in_starting_corner([[0, 1], [1, 1]], 0, 18, 2) == False, "Joueur 2, invalide"
    assert is_in_starting_corner([[1, 1], [0, 1]], 18, 18, 3) == False, "Joueur 3, invalide"
    assert is_in_starting_corner([[1, 0], [1, 1]], 18, 1, 4) == False, "Joueur 4, invalide"

    # Cas limites
    assert is_in_starting_corner([[1]], 0, 0, 1) == True, "Joueur 1, case unique, valide"
    assert is_in_starting_corner([[1]], 0, 19, 2) == True, "Joueur 2, case unique, valide"
    assert is_in_starting_corner([[1]], 19, 19, 3) == True, "Joueur 3, case unique, valide"
    assert is_in_starting_corner([[1]], 19, 0, 4) == True, "Joueur 4, case unique, valide"

    assert is_in_starting_corner([[1]], 1, 1, 1) == False, "Joueur 1, case unique, invalide"
    assert is_in_starting_corner([[1]], 0, 18, 2) == False, "Joueur 2, case unique, invalide"
    assert is_in_starting_corner([[1]], 18, 18, 3) == False, "Joueur 3, case unique, invalide"
    assert is_in_starting_corner([[1]], 18, 1, 4) == False, "Joueur 4, case unique, invalide"

    print("Tous les tests de `is_in_starting_corner` ont réussi.")
    
    
test_is_in_starting_corner()
def test_placement():
    # Plateau vide (20x20)
    board = [[0 for _ in range(20)] for _ in range(20)]

    # Pièces à tester
    piece1 = [[1, 0], [1, 1]]  # Forme en L
    piece2 = [[1, 1], [0, 1]]  # Forme en L inversé
    piece3 = [[1, 1], [1, 1]]  # Carré 2x2
    piece4 = [[1, 0, 0], [1, 1, 1]]  # Forme en T inversé
    piece5 = [[1]]  # Une seule cellule

    try:
        # Tests pour le joueur 1 (coin haut-gauche)
        updated_board = place_piece(board, piece1, 1, 1, 1)  # Placement valide
        assert updated_board[0][0] == 1, "Joueur 1, coin haut-gauche, valide"
        assert updated_board[1][1] == 1, "Joueur 1, vérification de la pièce"
    
        # Test pour placement invalide
        try:
            updated_board = place_piece(board, piece2, 2, 2, 1)  # Placement invalide
            assert False, "Joueur 1, placement invalide, mais aucun ValueError levé"
        except ValueError:
            pass  # Placement invalide correctement détecté

        # Tests pour le joueur 2 (coin haut-droit)
        updated_board = place_piece(board, piece2, 19, 1, 2)  # Placement valide
        assert updated_board[0][19] == 2, "Joueur 2, coin haut-droit, valide"
        assert updated_board[1][19] == 2, "Joueur 2, vérification de la pièce"

        # Tests pour le joueur 3 (coin bas-droit)
        updated_board = place_piece(board, piece3, 19, 19, 3)  # Placement valide
        assert updated_board[19][19] == 3, "Joueur 3, coin bas-droit, valide"
        assert updated_board[18][18] == 3, "Joueur 3, vérification de la pièce"

        # Tests pour le joueur 4 (coin bas-gauche)
        updated_board = place_piece(board, piece4, 2, 19, 4)  # Placement valide
        assert updated_board[19][0] == 4, "Joueur 4, coin bas-gauche, valide"
        assert updated_board[18][0] == 4, "Joueur 4, vérification de la pièce"

        # Test d'adjacence (doit toucher une pièce alliée par un coin)
        board[5][5] = 1  # Ajout d'une pièce pour le joueur 1
        updated_board = place_piece(board, piece1, 7, 7, 1)  # Placement valide
        assert updated_board[7][7] == 1, "Joueur 1, touche par un coin, valide"

        # Test pour placement invalide (touche par un côté)
        try:
            updated_board = place_piece(board, piece2, 7, 6, 1)  # Placement invalide
            assert False, "Joueur 1, placement invalide, mais aucun ValueError levé"
        except ValueError:
            pass  # Placement invalide correctement détecté

        # Test de superposition
        board[10][10] = 2
        try:
            updated_board = place_piece(board, piece3, 10, 10, 2)  # Placement invalide
            assert False, "Joueur 2, superposition invalide, mais aucun ValueError levé"
        except ValueError:
            pass  # Placement invalide correctement détecté

        try:
            updated_board = place_piece(board, piece4, 18, 19, 3)  # Placement invalide
            assert False, "Joueur 3, placement incorrect, mais aucun ValueError levé"
        except ValueError:
            pass  # Placement invalide correctement détecté

        print("Tous les tests de placement ont réussi.")
    except AssertionError as e:
        print(f"Test échoué : {e}")

test_placement()