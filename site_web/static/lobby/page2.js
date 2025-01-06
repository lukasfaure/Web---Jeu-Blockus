console.log("Le fichier js s'est bien chargé !");
const socket = io(); 
socket.on('player_joined', (data) => {
        console.log('player_joined est activé');
        console.log(data.message); 
            const messageAutresJoueurs = document.getElementById('message');
            if (messageAutresJoueurs) {
                console.log('messageAUtresJoueurs reçu !');
                console.log(data.message);
                messageAutresJoueurs.innerHTML += `<p>${data.message}</p>`;
                console.log('le message a été transféré au html')
            } else {
                // Si on veut juste ignorer, on ne fait rien
                // ou bien on log un message: console.log("Pas de #message dans cette page");
            }
        });

        socket.on('connect', () => {
            console.log('Connecté au serveur WebSocket');
            const chemin = window.location.pathname;
            const mots_url = chemin.split('/');
            const game_id = mots_url[3]; 
            const pseudo = mots_url[4]; 
            socket.emit('rejoindre_la_room' , {'game_id':game_id, 'pseudo':pseudo})
        });

        socket.on('start_game', function(data) {
            let game_id = data.game_id;
            // Redirige vers la page de jeu
            window.location.href = `/game/duo/${game_id}`;
        });