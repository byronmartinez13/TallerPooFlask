from flask import Blueprint, render_template
from app.data_bloques import bloques

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html', bloques=bloques)
