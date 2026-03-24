from flask import Blueprint, render_template, request, redirect, url_for
from models.mysql_model import EnlaceMySQL
from models.mongo_model import EnlaceMongo
import random
import string

home_bp = Blueprint('home', __name__)

def generar_codigo(longitud=6):
    caracteres = string.ascii_letters + string.digits
    return ''.join(random.choices(caracteres, k=longitud))

@home_bp.route('/', methods=['GET', 'POST'])
def home():
    mysql = EnlaceMySQL()
    mysql.init_db()

    mensaje = None
    tipo_mensaje = None

    if request.method == 'POST':
        url_original = request.form.get('url_original', '').strip()
        url_imagen   = request.form.get('url_imagen', '').strip()
        descripcion  = request.form.get('descripcion', '').strip()

        if not url_original:
            mensaje = 'El campo de enlace es obligatorio.'
            tipo_mensaje = 'danger'
        elif mysql.ya_existe(url_original):
            mensaje = 'Este enlace ya fue registrado anteriormente.'
            tipo_mensaje = 'warning'
        else:
            enlace_id = generar_codigo()
            url_corta = request.host_url + enlace_id
            mysql.guardar(enlace_id, url_original, url_corta)

            mongo = EnlaceMongo()
            mongo.guardar(enlace_id, url_imagen, descripcion)

            mensaje = f'Enlace acortado creado exitosamente: {url_corta}'
            tipo_mensaje = 'success'

    return render_template('home.html', mensaje=mensaje, tipo_mensaje=tipo_mensaje)
