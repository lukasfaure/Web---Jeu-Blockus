        const popup_connexion = document.getElementById('popup_connexion');
        const popup = document.getElementById('popuplogin');
        const fond_flouté = document.getElementById('flou');
        const popup_param1 = document.getElementById('popup_param1')
        const popup_param2 = document.getElementVtId('popup_param2')
        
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