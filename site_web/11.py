from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def index():
    return f"Yes"
    #return render_template('Page_d_accueil.html')  # Rendu du fichier HTML
