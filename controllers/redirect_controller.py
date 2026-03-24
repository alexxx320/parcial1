from flask import Blueprint, redirect, abort
from models.mysql_model import EnlaceMySQL

redirect_bp = Blueprint('redirect', __name__)

@redirect_bp.route('/<string:codigo>')
def redirigir(codigo):
    if codigo in ('enlaces', 'static', 'favicon.ico'):
        abort(404)

    mysql = EnlaceMySQL()
    resultado = mysql.buscar_por_codigo(codigo)

    if resultado:
        return redirect(resultado['url_original'])
    else:
        abort(404)
