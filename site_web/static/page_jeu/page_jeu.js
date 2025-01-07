let joueur_actuel = 1
const socket = io(); // Initialiser la connexion Socket.IO
console.log('Jeu prêt !')



socket.on('connect', () => {
  console.log('Connecté au serveur Socket.IO');
});

socket.on('disconnect', () => {
  console.log('Déconnecté du serveur Socket.IO');
});

socket.on('connect_error', (err) => {
  console.error('Erreur de connexion :', err);
});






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



const bt112 = document.querySelector(".bt112")
const bt1321 = document.querySelector(".bt1321")
const tableaubloc1 = document.getElementById("bloc1")
const tableaubloc2 = document.getElementById("bloc2")

bt112.addEventListener("click", function() {
tableaubloc2.style.display="none";
tableaubloc1.style.display="grid";
bt1321.style.display="block";
bt112.style.display="none";
});

bt1321.addEventListener("click", function() {
tableaubloc2.style.display="grid";
tableaubloc1.style.display="none";
bt1321.style.display="none";
bt112.style.display="block";
});





const plateau = document.getElementById('plateau');
const tailleLigne = 20;
          
for (let i = 0; i < tailleLigne * tailleLigne; i++) {
  const cases = document.createElement('div');               
  cases.classList.add('case_tableau');                          // pour le style css
  cases.dataset.index = i;                                     // pour identifier la case grâce à l'index attribué à chaque case
  plateau.appendChild(cases);
}


//DRAG AND DROP xD


// Déclarer `pieceDeplace` globalement pour suivre la pièce en cours
let pieceDeplace = null;

// Sélection des pièces disponibles
const pieces = document.querySelectorAll('.piece');

pieces.forEach(piece => {
  piece.addEventListener('dragstart', (e) => {
      pieceDeplace = piece; // La pièce en déplacement
      piece.classList.add('dragging'); // Ajouter une classe pour différencier la pièce déplacée
      console.log("Début du déplacement de la pièce : " + pieceDeplace.id);
  });

  piece.addEventListener('dragend', () => {
      piece.classList.remove('dragging');
  });
});

const casesTableau = document.querySelectorAll('.case_tableau');

casesTableau.forEach(casesT => {
  casesT.addEventListener('dragover', (e) => {
      e.preventDefault(); // Permettre le drop
  });

  casesT.addEventListener('drop', (e) => {
      e.preventDefault();

      if (pieceDeplace) {
          const dropIndex = parseInt(casesT.dataset.index); // Identifier la case cible
          const row = Math.floor(dropIndex / 20); // Calculer la ligne
          const column = dropIndex % 20; // Calculer la colonne
          const chemin = window.location.pathname;
            const mots_url = chemin.split('/');
            const game_id = mots_url[3]; 

          // Envoyer les informations au backend pour validation
          socket.emit('player_action', {
              "game_id":game_id,
              action_type: 'place_piece',
              piece: pieceDeplace.id, // Nom ou ID de la pièce
              row: row,
              column: column,
              player: joueur_actuel // Utilisez une fonction dynamique pour le numéro du joueur si nécessaire
          });

          console.log("Tentative de placement : ", {
              "game_id":game_id,
              action_type: 'place_piece',
              piece: pieceDeplace.id,
              row: row,
              column: column,
              player: joueur_actuel
          });
      }
  });
});

socket.on('update_turn', (data) => {
  joueur_actuel = data['joueur_actuel']
  ;
  socket.emit('update_turnia',(data))
});

// Écouter la réponse du backend sur la tentative de placement
socket.on('placement_result', (data) => {
  console.log("Réponse placement_result reçue :", data);
  if (data.success) {
      console.log("Placement validé :", data);

      const targetCell = document.querySelector(`.case_tableau[data-index="${data.index}"]`);
      if (pieceDeplace && targetCell) {
          // Ajouter la pièce visuellement à la case
          targetCell.appendChild(pieceDeplace);
          pieceDeplace.classList.remove('dragging'); // Retirer la classe dragging
          pieceDeplace.style.position = 'relative'; // Si nécessaire pour l'alignement
          const vertClair=pieceDeplace.querySelector('#vertClair')  //On retire la case vert clair une fois la pièce posée
          if (vertClair) {
            vertClair.removeAttribute('id'); 
          }
          const idPiece = pieceDeplace.id;
          const pieceaRetirer = document.querySelectorAll('.piece');
          const idretirer = idPiece.split('a')[0]; 
          pieceaRetirer.forEach(piece => {
              const id = piece.id;
              if (id.startsWith(idretirer) && id !== idPiece) {
                  piece.remove(); 
              }
            });
          pieceDeplace = null; // Réinitialiser après le placement
      }
  } else {
      alert(`Placement refusé : ${data.message}`);
      console.error(data.message);
  }
});

socket.on('ia_joue', (data) => {
  const pieceChoisie = data.piece_choisie;
  const row = data.row;
  const column = data.column;
  const dataIndex = (row * 20) + column;

  const piece = document.getElementById(`piece-${pieceChoisie}`);
  const targetCell = document.querySelector(`.case_tableau[data-index="${dataIndex}"]`); // cible

  if (piece && targetCell) {
      targetCell.appendChild(piece);
  }
});


//TOURNER

//pièce 11
const boutonTourner_t23 = document.getElementById("t23")
const boutonTourner_t22 = document.getElementById("t22")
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

boutonTourner_t23.addEventListener("click", function() {
  piece11a1.style.display="none";
  piece11a2.style.display="grid";
});

boutonTourner_t22.addEventListener("click", function() {
  piece11a1.style.display="grid";
  piece11a2.style.display="none";
});

//pièce 12
const boutonTourner_t33 = document.getElementById("t33")
const boutonTourner_t32 = document.getElementById("t32")
const boutonTourner_t31 = document.getElementById("t31")
const boutonTourner_t30 = document.getElementById("t30")
const piece21a1 = document.getElementById("piece-21a1")
const piece21a2 = document.getElementById("piece-21a2")
const piece21a3 = document.getElementById("piece-21a3")
const piece21a4 = document.getElementById("piece-21a4")

boutonTourner_t30.addEventListener("click", function() {
  piece21a1.style.display="grid";
  piece21a2.style.display="none";
  piece21a3.style.display="none";
  piece21a4.style.display="none";
});

boutonTourner_t31.addEventListener("click", function() {
  piece21a1.style.display="none";
  piece21a2.style.display="grid";
  piece21a3.style.display="none";
  piece21a4.style.display="none";
});

boutonTourner_t32.addEventListener("click", function() {
  piece21a1.style.display="none";
  piece21a2.style.display="none";
  piece21a3.style.display="grid";
  piece21a4.style.display="none";
});

boutonTourner_t33.addEventListener("click", function() {
  piece21a1.style.display="none";
  piece21a2.style.display="none";
  piece21a3.style.display="none";
  piece21a4.style.display="grid";
});


//pièce 111
const boutonTourner_t43 = document.getElementById("t43")
const boutonTourner_t42 = document.getElementById("t42")
const boutonTourner_t41 = document.getElementById("t41")
const boutonTourner_t40 = document.getElementById("t40")
const piece111a1 = document.getElementById("piece-111a1")
const piece111a2 = document.getElementById("piece-111a2")

boutonTourner_t40.addEventListener("click", function() {
  piece111a1.style.display="grid";
  piece111a2.style.display="none";
});

boutonTourner_t41.addEventListener("click", function() {
  piece111a1.style.display="none";
  piece111a2.style.display="grid";
});

boutonTourner_t42.addEventListener("click", function() {
  piece111a1.style.display="grid";
  piece111a2.style.display="none";
});

boutonTourner_t43.addEventListener("click", function() {
  piece111a1.style.display="none";
  piece111a2.style.display="grid";
});


//pièce 121
const boutonTourner_t63 = document.getElementById("t63")
const boutonTourner_t62 = document.getElementById("t62")
const boutonTourner_t61 = document.getElementById("t61")
const boutonTourner_t60 = document.getElementById("t60")
const piece121a1 = document.getElementById("piece-121a1")
const piece121a2 = document.getElementById("piece-121a2")
const piece121a3 = document.getElementById("piece-121a3")
const piece121a4 = document.getElementById("piece-121a4")

boutonTourner_t60.addEventListener("click", function() {
  piece121a1.style.display="grid";
  piece121a2.style.display="none";
  piece121a3.style.display="none";
  piece121a4.style.display="none";
});

boutonTourner_t61.addEventListener("click", function() {
  piece121a1.style.display="none";
  piece121a2.style.display="grid";
  piece121a3.style.display="none";
  piece121a4.style.display="none";
});

boutonTourner_t62.addEventListener("click", function() {
  piece121a1.style.display="none";
  piece121a2.style.display="none";
  piece121a3.style.display="grid";
  piece121a4.style.display="none";
});

boutonTourner_t63.addEventListener("click", function() {
  piece121a1.style.display="none";
  piece121a2.style.display="none";
  piece121a3.style.display="none";
  piece121a4.style.display="grid";
});


//pièce 1111
const boutonTourner_t73 = document.getElementById("t73")
const boutonTourner_t72 = document.getElementById("t72")
const boutonTourner_t71 = document.getElementById("t71")
const boutonTourner_t70 = document.getElementById("t70")
const piece1111a1 = document.getElementById("piece-1111a1")
const piece1111a2 = document.getElementById("piece-1111a2")

boutonTourner_t70.addEventListener("click", function() {
  piece1111a1.style.display="grid";
  piece1111a2.style.display="none";
});

boutonTourner_t71.addEventListener("click", function() {
  piece1111a1.style.display="none";
  piece1111a2.style.display="grid";
});

boutonTourner_t72.addEventListener("click", function() {
  piece1111a1.style.display="grid";
  piece1111a2.style.display="none";
});

boutonTourner_t73.addEventListener("click", function() {
  piece1111a1.style.display="none";
  piece1111a2.style.display="grid";
});


//pièce 112
const boutonTourner_t83 = document.getElementById("t83")
const boutonTourner_t82 = document.getElementById("t82")
const boutonTourner_t81 = document.getElementById("t81")
const boutonTourner_t80 = document.getElementById("t80")
const piece112a1 = document.getElementById("piece-112a1")
const piece112a2 = document.getElementById("piece-112a2")
const piece112a3 = document.getElementById("piece-112a3")
const piece112a4 = document.getElementById("piece-112a4")

boutonTourner_t80.addEventListener("click", function() {
  piece112a1.style.display="grid";
  piece112a2.style.display="none";
  piece112a3.style.display="none";
  piece112a4.style.display="none";
});

boutonTourner_t81.addEventListener("click", function() {
  piece112a1.style.display="none";
  piece112a2.style.display="grid";
  piece112a3.style.display="none";
  piece112a4.style.display="none";
});

boutonTourner_t82.addEventListener("click", function() {
  piece112a1.style.display="none";
  piece112a2.style.display="none";
  piece112a3.style.display="grid";
  piece112a4.style.display="none";
});

boutonTourner_t83.addEventListener("click", function() {
  piece112a1.style.display="none";
  piece112a2.style.display="none";
  piece112a3.style.display="none";
  piece112a4.style.display="grid";
});



//pièce 1201
const boutonTourner_t93 = document.getElementById("t93")
const boutonTourner_t92 = document.getElementById("t92")
const boutonTourner_t91 = document.getElementById("t91")
const boutonTourner_t90 = document.getElementById("t90")
const piece1201a1 = document.getElementById("piece-1201a1")
const piece1201a2 = document.getElementById("piece-1201a2")

boutonTourner_t90.addEventListener("click", function() {
  piece1201a1.style.display="grid";
  piece1201a2.style.display="none";
});

boutonTourner_t91.addEventListener("click", function() {
  piece1201a1.style.display="none";
  piece1201a2.style.display="grid";
});

boutonTourner_t92.addEventListener("click", function() {
  piece1201a1.style.display="grid";
  piece1201a2.style.display="none";
});

boutonTourner_t93.addEventListener("click", function() {
  piece1201a1.style.display="none";
  piece1201a2.style.display="grid";
});


//pièce 1112
const boutonTourner_t103 = document.getElementById("t103")
const boutonTourner_t102 = document.getElementById("t102")
const boutonTourner_t101 = document.getElementById("t101")
const boutonTourner_t100 = document.getElementById("t100")
const piece1112a1 = document.getElementById("piece-1112a1")
const piece1112a2 = document.getElementById("piece-1112a2")
const piece1112a3 = document.getElementById("piece-1112a3")
const piece1112a4 = document.getElementById("piece-1112a4")

boutonTourner_t100.addEventListener("click", function() {
  piece1112a1.style.display="grid";
  piece1112a2.style.display="none";
  piece1112a3.style.display="none";
  piece1112a4.style.display="none";
});

boutonTourner_t101.addEventListener("click", function() {
  piece1112a1.style.display="none";
  piece1112a2.style.display="grid";
  piece1112a3.style.display="none";
  piece1112a4.style.display="none";
});

boutonTourner_t102.addEventListener("click", function() {
  piece1112a1.style.display="none";
  piece1112a2.style.display="none";
  piece1112a3.style.display="grid";
  piece1112a4.style.display="none";
});

boutonTourner_t103.addEventListener("click", function() {
  piece1112a1.style.display="none";
  piece1112a2.style.display="none";
  piece1112a3.style.display="none";
  piece1112a4.style.display="grid";
});


//pièce131
const boutonTourner_t113 = document.getElementById("t113")
const boutonTourner_t112 = document.getElementById("t112")
const boutonTourner_t111 = document.getElementById("t111")
const boutonTourner_t110 = document.getElementById("t110")
const piece131a1 = document.getElementById("piece-131a1")
const piece131a2 = document.getElementById("piece-131a2")
const piece131a3 = document.getElementById("piece-131a3")
const piece131a4 = document.getElementById("piece-131a4")

boutonTourner_t110.addEventListener("click", function() {
    piece131a1.style.display="grid";
    piece131a2.style.display="none";
    piece131a3.style.display="none";
    piece131a4.style.display="none";
  });

boutonTourner_t111.addEventListener("click", function() {
    piece131a1.style.display="none";
    piece131a2.style.display="grid";
    piece131a3.style.display="none";
    piece131a4.style.display="none";
  });

boutonTourner_t112.addEventListener("click", function() {
    piece131a1.style.display="none";
    piece131a2.style.display="none";
    piece131a3.style.display="grid";
    piece131a4.style.display="none";
  });

boutonTourner_t113.addEventListener("click", function() {
    piece131a1.style.display="none";
    piece131a2.style.display="none";
    piece131a3.style.display="none";
    piece131a4.style.display="grid";
  });



//pièce 311
//pièce 1112
const boutonTourner_t123 = document.getElementById("t123")
const boutonTourner_t122 = document.getElementById("t122")
const boutonTourner_t121 = document.getElementById("t121")
const boutonTourner_t120 = document.getElementById("t120")
const piece311a1 = document.getElementById("piece-311a1")
const piece311a2 = document.getElementById("piece-311a2")
const piece311a3 = document.getElementById("piece-311a3")
const piece311a4 = document.getElementById("piece-311a4")

boutonTourner_t120.addEventListener("click", function() {
    piece311a1.style.display="grid";
    piece311a2.style.display="none";
    piece311a3.style.display="none";
    piece311a4.style.display="none";
  });

boutonTourner_t121.addEventListener("click", function() {
    piece311a1.style.display="none";
    piece311a2.style.display="grid";
    piece311a3.style.display="none";
    piece311a4.style.display="none";
  });

boutonTourner_t122.addEventListener("click", function() {
    piece311a1.style.display="none";
    piece311a2.style.display="none";
    piece311a3.style.display="grid";
    piece311a4.style.display="none";
  });

boutonTourner_t123.addEventListener("click", function() {
    piece311a1.style.display="none";
    piece311a2.style.display="none";
    piece311a3.style.display="none";
    piece311a4.style.display="grid";
  });






  const boutonTourner_t130 = document.getElementById("t130")
  const boutonTourner_t131 = document.getElementById("t131")
  const boutonTourner_t132 = document.getElementById("t132")
  const boutonTourner_t133 = document.getElementById("t133")

  const piece11201a1 = document.getElementById("piece-11201a1")
  const piece11201a2 = document.getElementById("piece-11201a2")
  const piece11201a3 = document.getElementById("piece-11201a3")
  const piece11201a4 = document.getElementById("piece-11201a4")

  
boutonTourner_t130.addEventListener("click", function() {
        piece11201a1.style.display="grid";
        piece11201a2.style.display="none";
        piece11201a3.style.display="none";
        piece11201a4.style.display="none";
    });
  
boutonTourner_t131.addEventListener("click", function() {
        piece11201a1.style.display="none";
        piece11201a2.style.display="grid";
        piece11201a3.style.display="none";
        piece11201a4.style.display="none";
    });

boutonTourner_t132.addEventListener("click", function() {
        piece11201a1.style.display="none";
        piece11201a2.style.display="none";
        piece11201a3.style.display="grid";
        piece11201a4.style.display="none";
    });
    
boutonTourner_t133.addEventListener("click", function() {
        piece11201a1.style.display="none";
        piece11201a2.style.display="none";
        piece11201a3.style.display="none";
        piece11201a4.style.display="grid";
      });


      const boutonTourner_t140 = document.getElementById("t140")
      const boutonTourner_t141 = document.getElementById("t141")
      const boutonTourner_t142 = document.getElementById("t142")
      const boutonTourner_t143 = document.getElementById("t143")
    
      const piece122a1 = document.getElementById("piece-122a1")
      const piece122a2 = document.getElementById("piece-122a2")
      const piece122a3 = document.getElementById("piece-122a3")
      const piece122a4 = document.getElementById("piece-122a4")
    
      
    boutonTourner_t140.addEventListener("click", function() {
            piece122a1.style.display="grid";
            piece122a2.style.display="none";
            piece122a3.style.display="none";
            piece122a4.style.display="none";
        });
      
    boutonTourner_t141.addEventListener("click", function() {
            piece122a1.style.display="none";
            piece122a2.style.display="grid";
            piece122a3.style.display="none";
            piece122a4.style.display="none";
        });
    
    boutonTourner_t142.addEventListener("click", function() {
            piece122a1.style.display="none";
            piece122a2.style.display="none";
            piece122a3.style.display="grid";
            piece122a4.style.display="none";
        });
        
    boutonTourner_t143.addEventListener("click", function() {
            piece122a1.style.display="none";
            piece122a2.style.display="none";
            piece122a3.style.display="none";
            piece122a4.style.display="grid";
          });



          const boutonTourner_t150 = document.getElementById("t150")
          const boutonTourner_t151 = document.getElementById("t151")
          const boutonTourner_t152 = document.getElementById("t152")
          const boutonTourner_t153 = document.getElementById("t153")
        
          const piece212a1 = document.getElementById("piece-212a1")
          const piece212a2 = document.getElementById("piece-212a2")
          const piece212a3 = document.getElementById("piece-212a3")
          const piece212a4 = document.getElementById("piece-212a4")
        
          
        boutonTourner_t150.addEventListener("click", function() {
                piece212a1.style.display="grid";
                piece212a2.style.display="none";
                piece212a3.style.display="none";
                piece212a4.style.display="none";
            });
          
        boutonTourner_t151.addEventListener("click", function() {
                piece212a1.style.display="none";
                piece212a2.style.display="grid";
                piece212a3.style.display="none";
                piece212a4.style.display="none";
            });
        
        boutonTourner_t152.addEventListener("click", function() {
                piece212a1.style.display="none";
                piece212a2.style.display="none";
                piece212a3.style.display="grid";
                piece212a4.style.display="none";
            });
            
        boutonTourner_t153.addEventListener("click", function() {
                piece212a1.style.display="none";
                piece212a2.style.display="none";
                piece212a3.style.display="none";
                piece212a4.style.display="grid";
              });


              const boutonTourner_t160 = document.getElementById("t160")
              const boutonTourner_t161 = document.getElementById("t161")
              const boutonTourner_t162 = document.getElementById("t162")
              const boutonTourner_t163 = document.getElementById("t163")
            
              const piece1121a1 = document.getElementById("piece-1121a1")
              const piece1121a2 = document.getElementById("piece-1121a2")
              const piece1121a3 = document.getElementById("piece-1121a3")
              const piece1121a4 = document.getElementById("piece-1121a4")
            
              
            boutonTourner_t160.addEventListener("click", function() {
                    piece1121a1.style.display="grid";
                    piece1121a2.style.display="none";
                    piece1121a3.style.display="none";
                    piece1121a4.style.display="none";
                });
              
            boutonTourner_t161.addEventListener("click", function() {
                    piece1121a1.style.display="none";
                    piece1121a2.style.display="grid";
                    piece1121a3.style.display="none";
                    piece1121a4.style.display="none";
                });
            
            boutonTourner_t162.addEventListener("click", function() {
                    piece1121a1.style.display="none";
                    piece1121a2.style.display="none";
                    piece1121a3.style.display="grid";
                    piece1121a4.style.display="none";
                });
                
            boutonTourner_t163.addEventListener("click", function() {
                    piece1121a1.style.display="none";
                    piece1121a2.style.display="none";
                    piece1121a3.style.display="none";
                    piece1121a4.style.display="grid";
                  });


                  const boutonTourner_t170 = document.getElementById("t170")
                  const boutonTourner_t171 = document.getElementById("t171")
                  const boutonTourner_t172 = document.getElementById("t172")
                  const boutonTourner_t173 = document.getElementById("t173")
                
                  const piece20102a1 = document.getElementById("piece-20102a1")
                  const piece20102a2 = document.getElementById("piece-20102a2")
                  const piece20102a3 = document.getElementById("piece-20102a3")
                  const piece20102a4 = document.getElementById("piece-20102a4")
                
                  
                boutonTourner_t170.addEventListener("click", function() {
                        piece20102a1.style.display="grid";
                        piece20102a2.style.display="none";
                        piece20102a3.style.display="none";
                        piece20102a4.style.display="none";
                    });
                  
                boutonTourner_t171.addEventListener("click", function() {
                        piece20102a1.style.display="none";
                        piece20102a2.style.display="grid";
                        piece20102a3.style.display="none";
                        piece20102a4.style.display="none";
                    });
                
                boutonTourner_t172.addEventListener("click", function() {
                        piece20102a1.style.display="none";
                        piece20102a2.style.display="none";
                        piece20102a3.style.display="grid";
                        piece20102a4.style.display="none";
                    });
                    
                boutonTourner_t173.addEventListener("click", function() {
                        piece20102a1.style.display="none";
                        piece20102a2.style.display="none";
                        piece20102a3.style.display="none";
                        piece20102a4.style.display="grid";
                      });


                      const boutonTourner_t180 = document.getElementById("t180")
                      const boutonTourner_t181 = document.getElementById("t181")
                      const boutonTourner_t182 = document.getElementById("t182")
                      const boutonTourner_t183 = document.getElementById("t183")
                    
                      const piece1202a1 = document.getElementById("piece-1202a1")
                      const piece1202a2 = document.getElementById("piece-1202a2")
                      const piece1202a3 = document.getElementById("piece-1202a3")
                      const piece1202a4 = document.getElementById("piece-1202a4")
                    
                      
                    boutonTourner_t180.addEventListener("click", function() {
                        piece1202a1.style.display="grid";
                        piece1202a2.style.display="none";
                        piece1202a3.style.display="none";
                        piece1202a4.style.display="none";
                        });
                      
                    boutonTourner_t181.addEventListener("click", function() {
                            piece1202a1.style.display="none";
                            piece1202a2.style.display="grid";
                            piece1202a3.style.display="none";
                            piece1202a4.style.display="none";
                        });
                    
                    boutonTourner_t182.addEventListener("click", function() {
                        piece1202a1.style.display="none";
                        piece1202a2.style.display="none";
                        piece1202a3.style.display="grid";
                        piece1202a4.style.display="none";
                        });
                        
                    boutonTourner_t183.addEventListener("click", function() {
                        piece1202a1.style.display="none";
                        piece1202a2.style.display="none";
                        piece1202a3.style.display="none";
                        piece1202a4.style.display="grid";
                          });

                          const boutonTourner_t190 = document.getElementById("t190")
                          const boutonTourner_t191 = document.getElementById("t191")
                          const boutonTourner_t192 = document.getElementById("t192")
                          const boutonTourner_t193 = document.getElementById("t193")
                        
                          const piece20201a1 = document.getElementById("piece-20201a1")
                          const piece20201a2 = document.getElementById("piece-20201a2")
                          const piece20201a3 = document.getElementById("piece-20201a3")
                          const piece20201a4 = document.getElementById("piece-20201a4")
                        
                          
                        boutonTourner_t190.addEventListener("click", function() {
                            piece20201a1.style.display="grid";
                            piece20201a2.style.display="none";
                            piece20201a3.style.display="none";
                            piece20201a4.style.display="none";
                            });
                          
                        boutonTourner_t191.addEventListener("click", function() {
                            piece20201a1.style.display="none";
                            piece20201a2.style.display="grid";
                            piece20201a3.style.display="none";
                            piece20201a4.style.display="none";
                            });
                        
                        boutonTourner_t192.addEventListener("click", function() {
                            piece20201a1.style.display="none";
                            piece20201a2.style.display="none";
                            piece20201a3.style.display="grid";
                            piece20201a4.style.display="none";
                            });
                            
                        boutonTourner_t193.addEventListener("click", function() {
                            piece20201a1.style.display="none";
                            piece20201a2.style.display="none";
                            piece20201a3.style.display="none";
                            piece20201a4.style.display="grid";
                              });

                              const boutonTourner_t210 = document.getElementById("t210")
                              const boutonTourner_t211 = document.getElementById("t211")
                              const boutonTourner_t212 = document.getElementById("t212")
                              const boutonTourner_t213 = document.getElementById("t213")
                            
                              const piece11111a1 = document.getElementById("piece-11111a1")
                              const piece11111a2 = document.getElementById("piece-11111a2")
                              const piece11111a3 = document.getElementById("piece-11111a3")
                              const piece11111a4 = document.getElementById("piece-11111a4")
                            
                              
                            boutonTourner_t210.addEventListener("click", function() {
                                piece11111a1.style.display="grid";
                                piece11111a2.style.display="none";
                                piece11111a3.style.display="none";
                                piece11111a4.style.display="none";
                                });
                              
                            boutonTourner_t211.addEventListener("click", function() {
                                piece11111a1.style.display="none";
                                piece11111a2.style.display="grid";
                                piece11111a3.style.display="none";
                                piece11111a4.style.display="none";
                                });
                            
                            boutonTourner_t212.addEventListener("click", function() {
                                piece11111a1.style.display="none";
                                piece11111a2.style.display="none";
                                piece11111a3.style.display="grid";
                                piece11111a4.style.display="none";
                                });
                                
                            boutonTourner_t213.addEventListener("click", function() {
                                piece11111a1.style.display="none";
                                piece11111a2.style.display="none";
                                piece11111a3.style.display="none";
                                piece11111a4.style.display="grid";
                                  });






socket.on('player_passed', (data) => {
    console.log("Le joueur a passé :", data.joueur);
});

socket.on('player_abandoned', (data) => {
    console.log("Le joueur a abandonné :", data.joueur);
});

socket.on('game_over', (data) => {
    console.log("Fin de la partie :", data.message);
    alert(data.message); // Affiche un message de fin de partie
});

socket.on('update_turn', (data) => {
  joueur_actuel = data['joueur_actuel']
  ;
  console.log("JOUEUR:", joueur_actuel);
});

socket.on('rejoindre_la_room_solo', (roomName) => {
  console.log("Rejoindre la room :", roomName);
  socket.emit('rejoindre_la_room_solo', roomName);
});

socket.on('pas_tour',() => {
  alert(`Ce n'est pas votre tour !`);
});
