from flask import Blueprint, redirect
from models.mysql_model import buscar_por_codigo

redirect_bp = Blueprint('redirect', __name__)

@redirect_bp.route('/<string:codigo>')
def redirigir(codigo):
    # Evitar conflicto con rutas conocidas
    if codigo in ('enlaces', 'static', 'favicon.ico'):
        from flask import abort
        abort(404)

    resultado = buscar_por_codigo(codigo)
    if resultado:
        return redirect(resultado['url_original'])
    else:
        from flask import abort
        abort(404)
