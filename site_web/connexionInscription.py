from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("Page_d_accueil.html")
    #return render_template('Page_d_accueil.html')  # Rendu du fichier HTML

# Route pour afficher le formulaire et traiter les données soumises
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
    return 'okok'

if __name__ == '__main__':
    app.run(debug=True)
