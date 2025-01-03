// Fonction pour jouer l'audio
function playAudio() {
    var audio = document.getElementById('laMusique');
    audio.muted = false;  // Assure que l'audio n'est pas coupé
    audio.play();  // Démarre l'audio
}

// Fonction pour couper/reprendre le son
function mute() {
    var audio = document.getElementById('laMusique');
    audio.muted = !audio.muted;  // Inverse l'état du son (muté ou non)
}

// Fonction pour ajuster le volume
function volume(volume) {
    var audio = document.getElementById('laMusique');
    audio.volume = volume;  // Ajuste le volume en fonction de la valeur du curseur
}

// on récupère le "tableau" (plateau) de la table HTML
const tableau = document.getElementById('tableau');






const tableau2 = document.getElementById('tableau2');

            // Boucle pour créer 4 lignes
            for (let i = 0; i < 4; i=i+1) {
                const ligne2 = document.createElement('tr');
                // Boucle pour créer 2 cellules dans chaque ligne
                for (let j = 0; j < 2; j=j+1) {
                    const cellule2 = document.createElement('td');
                    ligne2.appendChild(cellule2); 
                }
                tableau2.appendChild(ligne2);
            }




// on sélectionne des éléments avec leur class
const modalPause = document.querySelector('.modal-Pause'); // Sélection par classe
const openModalButtonPause = document.querySelector('.Pause'); // Bouton Pause
const resumeButtonPause = document.querySelector('.Reprendre'); // Bouton Reprendre

// pour afficher la modale
openModalButtonPause.addEventListener('click', () => {
    modalPause.style.display = 'flex'; // Afficher la modale
});

// pour fermer la modale uniquement en cliquant sur "Reprendre"
resumeButtonPause.addEventListener('click', () => {
    modalPause.style.display = 'none'; // Cacher la modale
});




            const modalJoueur = document.querySelector('.modal-Joueur');
            const ouvrirJoueur = document.querySelector('.Info_joueurs');
            const fermerJoueur = document.querySelector('.close-Joueur');

            ouvrirJoueur.addEventListener('click', () => {
                modalJoueur.style.display = 'flex';
            });

            fermerJoueur.addEventListener('click', () => {
            modalJoueur.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalJoueur) {
                    modalJoueur.style.display = 'none';
                }
            });


            const modalParametres = document.querySelector('.modal-Parametres');
            const ouvrirParametres = document.querySelector('.Parametres');
            const fermerParametres = document.querySelector('.close-Parametres');

            ouvrirParametres.addEventListener('click', () => {
                modalParametres.style.display = 'flex';
            });

            fermerParametres.addEventListener('click', () => {
                modalParametres.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalParametres) {
                    modalParametres.style.display = 'none';
                }
            });



            const modalMusique = document.querySelector('.modal-Musique');
            const ouvrirMusique = document.querySelector('.Musique');
            const fermerMusique = document.querySelector('.close-Musique');

            ouvrirMusique.addEventListener('click', () => {
                modalMusique.style.display = 'flex';
            });

            fermerMusique.addEventListener('click', () => {
                modalMusique.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalMusique) {
                    modalMusique.style.display = 'none';
                }
            });


            

            const modalPiece = document.querySelector('.modal-Piece');
            const ouvrirPiece = document.querySelector('.n00');
            const fermerPiece = document.querySelector('.close-Piece');

            ouvrirPiece.addEventListener('click', () => {
                modalPiece.style.display = 'flex';
            });

            fermerPiece.addEventListener('click', () => {
                modalPiece.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalPiece) {
                    modalPiece.style.display = 'none';
                }
            });





const plateau = document.getElementById('plateau');
const tailleLigne = 20;
            
for (let i = 0; i < tailleLigne * tailleLigne; i++) {
    const cases = document.createElement('div');               
    cases.classList.add('case_tableau');                          // pour le style css
    cases.dataset.index = i;                                     // pour identifier la case grâce à l'index attribué à chaque case
    plateau.appendChild(cases);
}

function envoyerAction(actionType, piece, x, y) {
    if (joueurActuel !== playerId) {
        alert("Ce n'est pas votre tour !");
        return;
    }

    socket.emit('player_action', {
        game_id: gameId,
        action_type: actionType,
        piece: piece,
        x: x,
        y: y,
        player_number: playerId, // Envoi du numéro du joueur
    });
}
// Écouter l'abandon d'un joueur
socket.on('player_abandoned', (data) => {
    console.log(`Le joueur ${data.player_pseudo} (n°${data.player_number}) a abandonné.`);
    alert(`Le joueur ${data.player_pseudo} a quitté la partie.`);
});

// Écouter les mises à jour des joueurs restants
socket.on('update_players', (data) => {
    console.log(`Joueurs restants :`, data.remaining_players);
    console.log(`C'est au tour du joueur n°${data.current_turn}`);
    // Mettre à jour l'affichage de la liste des joueurs et du tour actuel
});

socket.on('update_turn', (data) => {
    const joueurActuel = data.joueur_actuel;
    console.log(`C'est au tour du joueur ${joueurActuel}`);
    document.getElementById('tour-actuel').textContent = `Tour du joueur : ${joueurActuel}`;
});

//DRAG AND DROP xD
const socket = io();
const pieces = document.querySelectorAll('.piece');

pieces.forEach(piece => {

    let pieceDeplace = null;                   //pas de piece déplacé au départ

    piece.addEventListener('dragstart', (e) => {
        pieceDeplace = piece;                 // cet evenement commence dès qu'on grab et qu'on commence à glisser une piece avec notre cursor
        piece.classList.add('dragging');      //pour chaque piece présent dans le container "pieces" -> si l'une des pieces est déplacé alors la variable pieceDeplace prend la "valeur" de la piece déplacé et j'ai ajouté une classe dragging pour qu'on puisse différencier la piece déplacé des autres grâce à la modif de l'opacité
        console.log("t'as commencé à bouger la piece "+ pieceDeplace.id)   //message dans la console -> la piece bougée
    });

    piece.addEventListener('dragend', () => {
        pieceDeplace = null;                 //cet evenement coorespond au moment où on lache la piece
        piece.classList.remove('dragging');
    });

});


const casesTableau = document.querySelectorAll('.case_tableau');

casesTableau.forEach(casesT => {
    casesT.addEventListener('drop', (e) => {
        e.preventDefault();

        const pieceDeplace = document.querySelector('.dragging'); // Pièce en déplacement
        if (pieceDeplace) {
            const dropIndex = parseInt(casesT.dataset.index);
            const row = Math.floor(dropIndex / 20);
            const column = dropIndex % 20;

            // Vérifier si c'est le tour du joueur
            if (joueurActuel !== playerId) {
                alert("Ce n'est pas votre tour !");
                return;
            }

            // Envoyer les données au backend pour validation
            socket.emit('player_action', {
                game_id: gameId,
                action_type: 'place_piece',
                piece: pieceDeplace.id,
                row: row,
                column: column,
                player: playerId
            });

            console.log("Tentative de placement : ", {
                game_id: gameId,
                action_type: 'place_piece',
                piece: pieceDeplace.id,
                row: row,
                column: column,
                player: playerId
            });
        }
    });
});

// Écouter le résultat du placement
socket.on('placement_result', (data) => {
    if (data.success) {
        // Placement validé
        console.log("Placement validé :", data);
        const pieceDeplace = document.querySelector('.dragging');
        const targetCell = document.querySelector(`.case_tableau[data-index="${data.index}"]`);
        if (pieceDeplace && targetCell) {
            targetCell.appendChild(pieceDeplace);
            pieceDeplace.classList.remove('dragging');
        }
    } else {
        // Placement refusé
        alert(`Placement refusé : ${data.message}`);
    }
    pieceDeplace = null;
});


//TOURNER 

const boutonTourner_t21 = document.getElementById("t21")
const boutonTourner_t20 = document.getElementById("t20")
const piece11a2 = document.getElementById("piece-11a2")
const piece11a1 = document.getElementById("piece-11a1")

boutonTourner_t21.addEventListener("click", function() {
    piece11a1.style.display="none";
    piece11a2.style.display="grid";
  });

  boutonTourner_t20.addEventListener("click", function() {
    piece11a1.style.display="grid";
    piece11a2.style.display="none";
  });











