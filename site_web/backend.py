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



if __name__ == '__main__':
    app.run(debug=True)