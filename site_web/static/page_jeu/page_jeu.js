// Fonction pour jouer l'audio
function playAudio() {
    var audio = document.getElementById('myAudio');
    audio.muted = false;  // Assure que l'audio n'est pas coupé
    audio.play();  // Démarre l'audio
}

// Fonction pour couper/reprendre le son
function toggleMute() {
    var audio = document.getElementById('myAudio');
    audio.muted = !audio.muted;  // Inverse l'état du son (muté ou non)
}

// Fonction pour ajuster le volume
function setVolume(volume) {
    var audio = document.getElementById('myAudio');
    audio.volume = volume;  // Ajuste le volume en fonction de la valeur du curseur
}










// Récupération de la table HTML
const tableau3 = document.getElementById('tableau3');
    
// Fonction pour créer un modal dynamique
function creerModal(id) {
    const modal = document.createElement('div');
    modal.className = 'modal';
    modal.id = `modal-${id}`;
    modal.style.display = 'none'; // Par défaut, il est caché
    modal.innerHTML = `
        <div class="modal-content">
            <h2>Pièce n°${id}</h2>
            <p>GOUGOU GAGA</p>
            <button class="tourner">Tourner</button>
            <button class="valider">Valider</button>
            <button class="annuler" data-id="${id}">Annuler</button>
        </div>
    `;
    document.body.appendChild(modal);

    // Ajouter un événement au bouton "Annuler" pour fermer le modal
    const annulerBtn = modal.querySelector('.annuler');
    annulerBtn.addEventListener('click', () => {
        modal.style.display = 'none'; // Cacher le modal
    });

    // Ajouter un événement pour fermer le modal en cliquant à l'extérieur
    modal.addEventListener('click', (event) => {
        if (event.target === modal) {
            modal.style.display = 'none'; // Cacher le modal
        }
    });
}

let compteur = 1; // Initialiser le compteur pour les pièces

// Boucle pour créer 7 lignes
for (let i = 0; i < 7; i++) {
    const ligne3 = document.createElement('tr'); // Crée une ligne

    // Boucle pour créer 3 cellules dans chaque ligne
    for (let j = 0; j < 3; j++) {
        if (compteur > 21) break; // Arrêter si le compteur dépasse 21

        const cellule3 = document.createElement('td'); // Crée une cellule

        // Créer un bouton
        const bouton = document.createElement('button');
        const numeroPiece = compteur.toString().padStart(2, '0'); // Ajoute un zéro si le numéro est inférieur à 10
        bouton.className= 'piece'; 
        bouton.textContent = `pièce n°${numeroPiece}`; // Texte du bouton
        bouton.dataset.id = compteur; // Ajouter un data-id au bouton
        creerModal(compteur); // Créer un modal pour chaque bouton

        // Ajouter un événement de clic pour ouvrir le modal
        bouton.addEventListener('click', (event) => {
            const id = event.target.dataset.id; // Récupérer l'id depuis data-id
            const modal = document.getElementById(`modal-${id}`);
            modal.style.display = 'flex'; // Afficher le modal
        });

        cellule3.appendChild(bouton); // Ajouter le bouton à la cellule
        ligne3.appendChild(cellule3); // Ajouter la cellule à la ligne
        compteur++; // Incrémenter le compteur
    }

    tableau3.appendChild(ligne3); // Ajouter la ligne au tableau
}













// Récupération de la table HTML
const tableau = document.getElementById('tableau');

// Boucle pour créer 20 lignes
for (let i = 0; i < 20; i=i+1) {
    const ligne = document.createElement('tr'); // Crée une ligne
    // Boucle pour créer 20 cellules dans chaque ligne
    for (let j = 0; j < 20; j=j+1) {
        const cellule = document.createElement('td'); // Crée une cellule
        ligne.appendChild(cellule); // Ajoute la cellule à la ligne
    }
    tableau.appendChild(ligne); // Ajoute la ligne au tableau
}
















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








// Sélection des éléments
const modalPause = document.querySelector('.modal-Pause'); // Sélection par classe
const openModalButtonPause = document.querySelector('.Pause'); // Bouton Pause
const resumeButtonPause = document.querySelector('.Reprendre'); // Bouton Reprendre

// Afficher la modale
openModalButtonPause.addEventListener('click', () => {
    modalPause.style.display = 'flex'; // Afficher la modale
});

// Fermer la modale uniquement en cliquant sur "Reprendre"
resumeButtonPause.addEventListener('click', () => {
    modalPause.style.display = 'none'; // Cacher la modale
});













const modalJoueur = document.querySelector('.modal-Joueur');
            const openModalButtonJoueur = document.querySelector('.Info_joueurs');
            const closeModalButtonJoueur = document.querySelector('.close-Joueur');

            openModalButtonJoueur.addEventListener('click', () => {
                modalJoueur.style.display = 'flex';
            });

            closeModalButtonJoueur.addEventListener('click', () => {
            modalJoueur.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalJoueur) {
                    modalJoueur.style.display = 'none';
                }
            });










            const modalParametres = document.querySelector('.modal-Parametres');
            const openModalButtonParametres = document.querySelector('.Parametres');
            const closeModalButtonParametres = document.querySelector('.close-Parametres');

            openModalButtonParametres.addEventListener('click', () => {
                modalParametres.style.display = 'flex';
            });

            closeModalButtonParametres.addEventListener('click', () => {
                modalParametres.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalParametres) {
                    modalParametres.style.display = 'none';
                }
            });



            const modalMusique = document.querySelector('.modal-Musique');
            const openModalButtonMusique = document.querySelector('.Musique');
            const closeModalButtonMusique = document.querySelector('.close-Musique');

            openModalButtonMusique.addEventListener('click', () => {
                modalMusique.style.display = 'flex';
            });

            closeModalButtonMusique.addEventListener('click', () => {
                modalMusique.style.display = 'none';
            });

            window.addEventListener('click', (event) => {
                if (event.target === modalMusique) {
                    modalMusique.style.display = 'none';
                }
            });










