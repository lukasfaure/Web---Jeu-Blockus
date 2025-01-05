
const popup = document.getElementById("popup_id");
const gameId = document.getElementById("game_id");
const socket = io(); 


// Ouvrir la fenêtre popup
function ouvrirPopup() {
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


function createGame(mode) {
    // Émettre l'événement pour créer une partie
    const chemin = window.location.pathname;
    const pseudo = chemin.substring(2);
    socket.emit('create_game', { mode: mode, pseudo: pseudo });
    socket.on('game_created', (data) => {
        if (data.success) {
            console.log('partie créée')
            // Rediriger vers la page de la partie
            if (mode == 'duo') {
            window.location.href = `/game/duo/${data.game_id}`;
            }
        } else {
            alert("Erreur lors de la création de la partie.");
        }
    });
}

function joinGame(mode) {
    // Émettre l'événement pour créer une partie
    var game_id = gameId.value;
    const chemin = window.location.pathname;            // Récuperer le pseudo du compte
    const pseudo = chemin.substring(3);
    console.log('le java se lance');
    socket.emit('join_game', { mode: mode, game_id: game_id, pseudo: pseudo });
    socket.on('game_joined', (data) => {
        if (data.success) {
            console.log(data.message);
            // Rediriger vers la page de la partie
            if (mode === "duo") {
            console.log('verification du mode');
            window.location.href = `/game/duo/${data.game_id}`;
            }
            if (mode === "solo") {
            window.location.href = `/game/solo/${data.game_id}/lancée`;
            }
        } else {
            alert("Veuillez entrer un ID de partie.");
        }
    });
}

socket.on('player_joined', (data) => {
    console.log('player_joined est activé');
    console.log(data.message); 
    const messageAutresJoueurs = document.getElementById('message');
    messageAutresJoueurs.innerHTML += `<p>${data.message}</p>`;
});

socket.on('connect', () => {
    console.log('Connecté au serveur WebSocket');
});

socket.on('disconnect', () => {
    console.log('Déconnecté du serveur WebSocket');
});