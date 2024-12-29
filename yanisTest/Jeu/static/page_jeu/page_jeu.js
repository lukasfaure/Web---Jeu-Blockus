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



// Pour récupérer le tabeau3 (tableau avec des pièces ) de la table HTML
const tableau3 = document.getElementById('tableau3');
    
// Fonction pour créer un modal
function creerModal(id) {
    const modal = document.createElement('div');   //équivalent (pour piece n°1) de <div class='modal-1'> <div class="modal-contenu"> <h2> Pièce n°1 ...</h2>...</div> </div>
    modal.className = 'modal';
    modal.id = `modal-${id}`;
    modal.style.display = 'none'; // Par défaut, il est caché
    modal.innerHTML = `
        <div class="modal-contenu">
            <h2>Pièce n°${id}</h2>
            <p>GOUGOU GAGA</p>
            <button class="tourner">Tourner</button>
            <button class="valider">Valider</button>
            <button class="annuler" data-id="${id}">Annuler</button>
        </div>
    `;
    document.body.appendChild(modal);     //ajouter dans le modal

    // pour ajouter un événement au bouton "Annuler" pour fermer le modal
    const annulerBtn = modal.querySelector('.annuler');
    annulerBtn.addEventListener('click', () => {
        modal.style.display = 'none'; // Cacher le modal
    });

    // pour ajouter un événement pour fermer le modal en cliquant à l'extérieur (dehors de pop up)
    modal.addEventListener('click', (event) => {
        if (event.target === modal) {
            modal.style.display = 'none'; // cacher le modal
        }
    });
}

let compteur = 1; // pour initialiser le compteur pour les pièces

// boucle pour créer 7 lignes du tableau
for (let i = 0; i < 7; i++) {
    const ligne3 = document.createElement('tr'); // Crée une ligne

    // boucle pour créer 3 cellules dans chaque ligne
    for (let j = 0; j < 3; j++) {
        if (compteur > 21) break; // Arrêter si le compteur dépasse 21

        const cellule3 = document.createElement('td'); // Crée une cellule (ça parcours de gauche à droite-> d'abord, il crée les 3 cellules une par une en ajoutant les contenus directement puis il va à la ligne ainsi de suite)
        if (compteur=1)
        // on crée un bouton piece avec les numéros pour chaque cellule
        const bouton = document.createElement('bouton'); // equivalent de <button class="piece" data-id="${id}">pièce n°..</button>
        const numeroPiece = compteur.toString().padStart(2, '0'); // ça ajoute un zéro si le numéro est inférieur à 10 (ex: 02 au lieu de 2)
        bouton.className= 'pieces';
        bouton.id='piece'
        bouton.innerHTML+= `<p><div class="piece" id="piece_${compteur}" draggable="true"> <div class="case_piece"></div></div></p>`;   
           
        if (compteur=2)                                                //METTRE LE NOM DE LA CLASS
        const bouton = document.createElement('bouton'); // equivalent de <button class="piece" data-id="${id}">pièce n°..</button>
        const numeroPiece = compteur.toString().padStart(2, '0'); // ça ajoute un zéro si le numéro est inférieur à 10 (ex: 02 au lieu de 2)
        bouton.className= 'pieces';
        bouton.id='piece'
        bouton.innerHTML+= `<p><div class="piece" id="piece_${compteur}" draggable="true"> <div class="case_piece"></div></div></p>`; 
        // on ajoute un événement de click pour ouvrir le modal
        bouton.addEventListener('click', (event) => {
            const id = event.target.dataset.id; // Récupérer l'id depuis data-id
            const modal = document.getElementById(`modal-${id}`);
            modal.style.display = 'flex'; // afficher le modal
        });

        cellule3.appendChild(bouton); // pour ajouter le bouton à la cellule
        ligne3.appendChild(cellule3); // pour ajouter la cellule à la ligne
        compteur++; // incrémenter le compteur
    }

    tableau3.appendChild(ligne3); // ajouter la ligne au tableau 
}













// on récupère le "tableau" (plateau) de la table HTML
const tableau = document.getElementById('tableau');

// Boucle pour créer 20 lignes
for (let i = 0; i < 20; i=i+1) {
    const ligne = document.createElement('tr'); // on crée une ligne
    // Boucle pour créer 20 cellules dans chaque ligne
    for (let j = 0; j < 20; j=j+1) {
        const cellule = document.createElement('td'); // on crée une cellule
        ligne.appendChild(cellule); // on ajoute la cellule à la ligne
    }
    tableau.appendChild(ligne); // on ajoute la ligne au tableau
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










