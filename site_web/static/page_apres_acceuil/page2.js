
const popup = document.getElementById("popup_id");
const gameId = document.getElementById("game_id");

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

const socket = io(); 
function createGame(mode) {
    // Émettre l'événement pour créer une partie
    const chemin = window.location.pathname;
    const pseudo = chemin.substring(3);
    console.log('create game va p-e etre lancée')
    socket.emit('create_game', { mode: mode, pseudo: pseudo });
    socket.on('game_created', (data) => {
        if (data.success) {
            console.log('partie créée')
            // Rediriger vers la page de la partie
            if (mode == 'duo') {
                window.location.href = `/game/duo/${data.game_id}/${data.pseudo}`;
            console.log('on a bien changé de page')
            };
        };
    });
};

function joinGame(mode) {
    // Émettre l'événement pour créer une partie
    var game_id = gameId.value;
    const chemin = window.location.pathname;            // Récuperer le pseudo du compte
    const pseudo = chemin.substring(3);
    console.log('le java se lance');
    socket.emit('join_game', { 'mode': mode, 'game_id': game_id, pseudo: pseudo });
    socket.on('game_joined', (data) => {
        if (data.success) {
            console.log(data.messag);  
            // Rediriger vers la page de la partie
            if (mode === "duo") {
            console.log('verification du mode');
                window.location.href = `/game/duo/${data.game_id}/${data.pseudo}`;
                console.log('changement de page fait')
            };
            
            if (mode === "solo") {
            window.location.href = `/game/solo/${data.game_id}/lancée`;
            }
            }
        });
    };

    /*socket.on('player_joined', (data) => {
        console.log('player_joined est activé!!!');
        console.log(data.message); 
            const messageAutresJoueurs = document.getElementById('message');
            if (messageAutresJoueurs) {
                console.log('messageAUtresJoueurs reçu !');
                console.log(data.message);
                messageAutresJoueurs.innerHTML += `<p>${data.message}</p>`;
                console.log('le message a été transféré au html')
                nombre_de_joueurs = data['nombre_de_joueurs']
                print(nombre_de_joueurs)
                if (nombre_de_joueurs === 4) {
                    console.log('le lien de la partie se lance dans 1seconde')
                    setTimeout(() => {
                        window.location.href = `/game/duo/${data.game_id}/${data.pseudo}/${encodeURIComponent(joueursJSON)}`;
                    }, 1000);
                }
                    
            } else {
                // Si on veut juste ignorer, on ne fait rien
                // ou bien on log un message: console.log("Pas de #message dans cette page");
            }
        });*/

socket.on('connect', () => {
    console.log('Connecté au serveur WebSocket');
});

socket.on('disconnect', () => {
    console.log('Déconnecté du serveur WebSocket');
});

socket.on('lance_la_game', (data) => {
    console.log('lance la game en cours');
    const joueursJSON = JSON.stringify(data.joueurs);

    window.location.href = `/game/solo/${encodeURIComponent(joueursJSON)}`
});