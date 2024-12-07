import json
from flask import Flask, render_template, request, redirect, url_for, abort
import sqlite3


app = Flask(__name__)

conn = sqlite3.connect("db/game.db") #ouverture de la bd
cursor = conn.cursor() # nécessaire pour intéragir avec la bd
cursor.execute("SELECT id_partie FROM Partie") # récupe les id des parties 
ligne = cursor.fetchall() # permet de mettre les id récup précédement dans une liste de tuple et puisque'on a sélectionné qu'une colonne c'est du style [(x,),(y,)....]
id_partie = [idpart[0] for idpart in ligne ]
cursor.execute("SELECT Matrice FROM Partie")
ligne = cursor.fetchall()
boards = [board[0] for board in ligne]


@app.route('/accueil')
def accueil():
    return render_template('Page_d_acceuil.html')


@app.route('/game/<int:game_id>') # cas d'une partie déjà existante
def game(game_id):
    if not (game_id in id_partie):
        return render_template('partie_non_trouve.html')
    cursor.execute("SELECT état FROM Partie WHERE id_partie = ?", (game_id,)) # point d'interrogation est remplacé par game_id
    result = cursor.fetchone()
    if not result[0]:
        return render_template('partie_finie.html')
    cursor.execute("SELECT Matrice FROM Partie WHERE id_partie = ?", (game_id,)) # point d'interrogation est remplacé par game_id
    result = cursor.fetchone()
    board =  json.loads(result[0])
    cursor.execute("SELECT  numéro_dernier_tour FROM Partie WHERE id_partie = ?", (game_id,))
    result = cursor.fetchone()
    last_turn = result[0]
    cursor.execute("SELECT  dernier_joueur FROM Partie WHERE id_partie = ?", (game_id,))
    result= cursor.fetchone()
    last_player = result[0]
    #bon là faut insérer la boucle de jeu et faire les truc qui permettent de l'update en temps réel. Pour ça check socketIO, emit et faut aussi l'implémenter dans la page 

        
        
        
@app.route('/gametest') # juste pour les test ici 
def gametest(): 
    return render_template('page_jeu.html')

# Route pour se connecter
@app.route('/co', methods=['POST'])
def connexion():
    conn = sqlite3.connect("db/game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    Pseudo = donnees.get('pseudo')
    Password = donnees.get('password')
    cursor.execute("SELECT Password from Joueur WHERE pseudo = ?", (Pseudo,)) 
    mdp = cursor.fetchone()
    print(mdp)
    if mdp is None or mdp[0] != Password:
        return "Pseudo ou mot de passe faux1"
    else :
        return render_template('page_apres_accueil.html')
        
# Route pour s'inscrire  
@app.route('/ins', methods=['POST'])        
def inscription():
    conn = sqlite3.connect("db/game.db") #ouverture de la bd
    cursor = conn.cursor() # nécessaire pour intéragir avec la bd
    donnees = request.form
    pseudo = donnees.get('pseudo')
    password = donnees.get('password')
    cursor.execute("INSERT INTO Joueur (Pseudo, Password) VALUES (?, ?)", (pseudo, password))
    conn.commit()
    conn.close()
    return render_template("Page_d_accueil.html")



if __name__ == '__main__':
    app.run(debug=True)