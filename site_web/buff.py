# Dictionnaire contenant les pièces (nom : matrice)
PIECE_DICTIONARY = {
    'piece-1': [[1, 0], [1, 1]],  # Exemple
    'piece-2': [[1, 1], [0, 1]],  # Exemple
    # Ajoutez toutes vos pièces ici
}

@socketio.on('validate_placement')
def handle_validate_placement(data):
    """
    Événement pour valider et placer une pièce sur le plateau.
    """
    piece_name = data.get('piece')  # Nom de la pièce
    row = data.get('row')           # Ligne où placer
    column = data.get('column')     # Colonne où placer
    player = data.get('player')     # ID du joueur

    # Récupérer la matrice de la pièce depuis le dictionnaire
    piece = PIECE_DICTIONARY.get(piece_name)
    if not piece:
        emit('placement_result', {'success': False, 'message': f'Pièce inconnue : {piece_name}'})
        return

    # Valider et placer la pièce
    is_valid = IsValid(board, piece, row, column, player)  # Fonction de validation
    if is_valid:
        place_piece(board, piece, row, column, player)  # Placez la pièce si valide
        emit('placement_result', {'success': True, 'message': 'Placement réussi', 'board': board}, broadcast=True)
    else:
        emit('placement_result', {'success': False, 'message': 'Placement invalide'})