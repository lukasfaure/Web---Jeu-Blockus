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










