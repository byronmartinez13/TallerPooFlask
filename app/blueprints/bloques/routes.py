from flask import Blueprint, render_template
from app.data_bloques import bloques

bloques_bp = Blueprint('bloques', __name__, url_prefix='/bloque')

@bloques_bp.route('/<int:bloque_id>')
def ver_bloque(bloque_id):
    bloque = next((b for b in bloques if b["id"] == bloque_id), None)
    if bloque:
        return render_template('bloque.html', bloque=bloque)
    return "Bloque no encontrado", 404

@bloques_bp.route('/<int:bloque_id>/ejercicio/<int:ejercicio_num>')
def ver_ejercicio(bloque_id, ejercicio_num):
    bloque = next((b for b in bloques if b["id"] == bloque_id), None)
    if not bloque:
        return "Bloque no encontrado", 404
    ejercicio = next((e for e in bloque["ejercicios"] if e["num"] == ejercicio_num), None)
    if not ejercicio:
        return "Ejercicio no encontrado", 404
    return render_template('ejercicio.html', bloque=bloque, ejercicio=ejercicio)
