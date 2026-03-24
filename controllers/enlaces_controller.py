from flask import Blueprint, render_template, redirect, url_for
from models.mysql_model import EnlaceMySQL
from models.mongo_model import EnlaceMongo

enlaces_bp = Blueprint('enlaces', __name__)

@enlaces_bp.route('/enlaces')
def enlaces():
    mysql = EnlaceMySQL()
    mongo = EnlaceMongo()

    registros_mysql = mysql.obtener_todos()
    enlaces_combinados = []

    for row in registros_mysql:
        meta = mongo.obtener_por_id(row['id'])
        enlaces_combinados.append({
            'id':           row['id'],
            'url_original': row['url_original'],
            'url_corta':    row['url_corta'],
            'url_imagen':   meta['url_imagen']  if meta else '',
            'descripcion':  meta['descripcion'] if meta else ''
        })

    return render_template('enlaces.html', enlaces=enlaces_combinados)

@enlaces_bp.route('/eliminar/<string:enlace_id>', methods=['POST'])
def eliminar(enlace_id):
    mysql = EnlaceMySQL()
    mongo = EnlaceMongo()

    mysql.eliminar(enlace_id)
    mongo.eliminar(enlace_id)

    return redirect(url_for('enlaces.enlaces'))
