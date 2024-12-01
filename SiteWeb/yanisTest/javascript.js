        const popup_connexion = document.getElementById('popup_connexion');
        const popup = document.getElementById('popuplogin');
        const fond_flouté = document.getElementById('flou');

        
        popup_connexion.addEventListener('click', () => {     // Ouvrir la modale
            popup.style.display = 'block';
            fond_flouté.style.display = 'block';
        });


       
        fond_flouté.addEventListener('click', () => {       // Fermer en cliquant en dehors du popup 
            popup.style.display = 'none';
            fond_flouté.style.display = 'none';
        });