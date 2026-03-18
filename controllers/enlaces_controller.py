from flask import Blueprint, render_template, redirect, url_for, flash
from models.mysql_model import obtener_todos_mysql, eliminar_enlace_mysql
from models.mongo_model import obtener_meta_por_id, eliminar_enlace_mongo

enlaces_bp = Blueprint('enlaces', __name__)

@enlaces_bp.route('/enlaces')
def enlaces():
    registros_mysql = obtener_todos_mysql()
    enlaces_combinados = []

    for row in registros_mysql:
        meta = obtener_meta_por_id(row['id'])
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
    eliminar_enlace_mysql(enlace_id)
    eliminar_enlace_mongo(enlace_id)
    return redirect(url_for('enlaces.enlaces'))
