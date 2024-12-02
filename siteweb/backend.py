
from flask import Flask, render_template, request, redirect, url_for, abort
import sqlite3


app = Flask(__name__)

conn = sqlite3.connect("db/game.db") #ouverture de la bd
cursor = conn.cursor() # nécessaire pour intéragir avec la bd
cursor.execute("SELECT id_partie FROM Partie") # récupe les id des parties 
ligne = cursor.fetchall() # permet de mettre les id récup précédement dans une liste de tuple et puisque'on a sélectionné qu'une colonne c'est du style [(x,),(y,)....]
id_partie = [age[0] for age in ligne ]


@app.route('/accueil')
def accueil():
    return render_template('Page_d_acceuil.html')


@app.route('/game/<game_id>') # cas d'une partie déjà existante
def game(game_id):
    if not (game_id in id_partie):
        abort(404)
        
        
        
        
@app.route('/gametest')
def gametest(): 
    return render_template('page_jeu.html')



if __name__ == '__main__':
    app.run(debug=True)