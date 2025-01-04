
const popup = document.getElementById("popup_id");
const btn = document.getElementById("ouvre_popup");
const gameId = document.getElementById("game_id");

// Ouvrir la fenêtre popup
btn.onclick = function() {
    popup.style.display = "block";
}


// Fermer la fenêtre modale si l'utilisateur clique à l'extérieur
window.onclick = function(event) {
    if (event.target == popup) {
        popup.style.display = "none";
    }
}

// Fonction pour soumettre l'ID de la partie
function submitGameId() {
    var game_id = gameId.value;
    if (game_id) {
        alert("L'ID de la partie est : " + game_id);
        popup.style.display = "none";  // Ferme le modal après soumission
    } else {
        alert("Veuillez entrer un ID de partie.");
    }
}

const socket = io(); 
function createGame(mode) {
    // Émettre l'événement pour créer une partie
    socket.emit('create_game', { mode: mode });
    console.log('Bouton cliqué, mode:', mode);
    socket.on('game_created', (data) => {
        if (data.success) {
            // Rediriger vers la page de la partie
            window.location.href = `/game/${data.game_id}`;
        } else {
            alert("Erreur lors de la création de la partie.");
        }
    });
}
