from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route('/')

def index():
    return render_template('page_accueil/Page_d_acceuil.html')

