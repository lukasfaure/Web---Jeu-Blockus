        const popup_connexion = document.getElementById('popup_connexion');
        const popup = document.getElementById('popuplogin');
        const fond_flouté = document.getElementById('flou');
        const popup_param1 = document.getElementById('popup_param1')
        const popup_param2 = document.getElementById('popup_param2')
        
        popup_connexion.addEventListener('click', () => {     // Ouvrir la modale
            popup.style.display = 'block';
            fond_flouté.style.display = 'block';
        });


        fond_flouté.addEventListener('click', () => {       // Fermer en cliquant en dehors du popup 
            popup.style.display = 'none';
            fond_flouté.style.display = 'none';
        });





        popup_param1.addEventListener('click', () => {
            popup_param2.style.display ='block';
            fond_flouté.style.display = 'block';
        });

        fond_flouté.addEventListener('click', () => {       // Fermer en cliquant en dehors du popup 
            popup_param2.style.display = 'none';
            fond_flouté.style.display = 'none';
        });






        let musiqueActive = false;                          //Au départ il n'y a pas de musique
        const musique = document.getElementById('musique')
        const musiqueAccueil = new Audio('../static/accueil/musique.mp3');
        const volume = document.getElementById('volume')
        musiqueAccueil.loop = true;                         //Musique en boucle

        musique.addEventListener('click', () => {           //Active ou Désactive la musique selon si le bouton musique est barré ou non
            musique.classList.toggle('no-after');
            if (musiqueActive) {
                musiqueAccueil.pause()
                musiqueActive = false
            } 
            else {
                musiqueAccueil.play()
                musiqueActive = true
            }
        });

        volume.addEventListener('input', () => {            //Gère la barre de volume
            musiqueAccueil.volume = volume.value;
        });
       





        const luminosité = document.getElementById('luminosité')
        

        luminosité.addEventListener('input', () => {                            //Gère la luminosité
            const  valeurLuminosité = luminosité.value;
            document.body.style.filter = `brightness(${valeurLuminosité}%)`;
        });





        const popup_inscription1 = document.getElementById('popup_inscription1')
        const popup_inscription2 = document.getElementById('popup_inscription2')

        popup_inscription1.addEventListener('click', () => {
            popup_inscription2.style.display = 'block';
            fond_flouté.style.display = 'block';
        });

        fond_flouté.addEventListener('click', () => {       // Fermer en cliquant en dehors du popup 
            popup_inscription2.style.display = 'none';
            fond_flouté.style.display = 'none';
        });

        const popup_reconnexion = document.getElementById('popup_reconnexion')

        popup_reconnexion.addEventListener('click', () => {                //On est déjà inscrit donc on retourne sur connecter
            popup.style.display = 'block'
            fond_flouté.style.display ='block'
            popup_inscription2.style.display = 'none'
            
        });