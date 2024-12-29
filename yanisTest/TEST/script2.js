//Plateau de jeu -> divisé en 20 colonnes (voir css) auquel on va ajouter des cases une par une avec un boucle for. Ces cases ont pour classe "case_tableau".
const plateau = document.getElementById('plateau');
const tailleLigne = 20;

for (let i = 0; i < tailleLigne * tailleLigne; i++) {
    const cases = document.createElement('div');               
    cases.classList.add('case_tableau');                          // pour le style css
    cases.dataset.index = i;                                     // pour identifier la case grâce à l'index attribué à chaque case
    plateau.appendChild(cases);
}


//DRAG AND DROP xD

const pieces = document.querySelectorAll('.pieces');

pieces.forEach(piece => {

    let pieceDeplace = null;                   //pas de piece déplacé au départ

    piece.addEventListener('dragstart', (e) => {
        pieceDeplace = piece;                 // cet evenement commence dès qu'on grab et qu'on commence à glisser une piece avec notre cursor
        piece.classList.add('dragging');      //pour chaque piece présent dans le container "pieces" -> si l'une des pieces est déplacé alors la variable pieceDeplace prend la "valeur" de la piece déplacé et j'ai ajouté une classe dragging pour qu'on puisse différencier la piece déplacé des autres grâce à la modif de l'opacité 
    });

    piece.addEventListener('dragend', () => {
        pieceDeplace = null;                 //cet evenement coorespond au moment où on lache la piece
        piece.classList.remove('dragging');
    });

});


const casesTableau = document.querySelectorAll('.case_tableau');

casesTableau.forEach(casesT => {
    casesT.addEventListener('dragover', (e) => {
        e.preventDefault();
    });

    casesT.addEventListener('drop', (e) => {
        e.preventDefault();

        const pieceDeplace = document.querySelector('.dragging'); // on recup la pièce actuellement en cours de déplacement

        if (pieceDeplace) {
            casesT.appendChild(pieceDeplace);                  // drop la pièce déplacée dans la case
            pieceDeplace.classList.remove('dragging'); 
            pieceDeplace = null;
        }
    });
});


