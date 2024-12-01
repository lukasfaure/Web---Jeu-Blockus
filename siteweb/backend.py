
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)


@app.route('/')

def index():
    return render_template('page_accueil/Page_d_acceuil.html')


@app.route('/game/<game_id>')