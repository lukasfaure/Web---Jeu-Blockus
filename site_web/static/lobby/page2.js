console.log("java lobby!");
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
                nombre_de_joueurs = data['nombre_de_joueurs']
                if (nombre_de_joueurs === 4) {
                    console.log('le lien de la partie se lance dans 1seconde')
                    console.log('voici', data.joueurs);
                    setTimeout(() => {
                        const joueursJSON = JSON.stringify(data.joueurs);
                        const game_id = data.game_id
                        const pseudo = data.pseudo
                        window.location.href = `/game/duo/${game_id}/${pseudo}/${encodeURIComponent(joueursJSON)}`;
                    }, 5000);
                }
            } else {
                // Si on veut juste ignorer, on ne fait rien
                // ou bien on log un message: console.log("Pas de #message dans cette page");
            }

        });

        socket.on('connect', () => {
            console.log('Connecté au serveur WebSocket');
            const chemin = window.location.pathname;
            const mots_url = chemin.split('/');
            const mode = mots_url[2];
            const game_id = mots_url[3]; 
            const pseudo = mots_url[4]; 
            socket.emit('rejoindre_la_room' , {'mode': mode , 'game_id':game_id, 'pseudo':pseudo})
        });

        socket.on('start_game', function(data) {
            let game_id = data.game_id;
            // Redirige vers la page de jeu
            window.location.href = `/game/duo/${game_id}`;
        });

/*socket.on("connexion_au_jeu_duo", (data) =>  {
    console.log('connexion_au_jeu lancée')
    const joueursJSON = JSON.stringify(data.joueurs);
    window.location.href = `/game/duo/${data.game_id}/${data.pseudo}/${encodeURIComponent(joueursJSON)}`;
});*/