from flask import Blueprint, render_template, request, flash, redirect, url_for
from models.mysql_model import enlace_ya_existe, guardar_enlace_mysql, init_mysql
from models.mongo_model import guardar_enlace_mongo
import random
import string

home_bp = Blueprint('home', __name__)

def generar_codigo(longitud=6):
    caracteres = string.ascii_letters + string.digits
    return ''.join(random.choices(caracteres, k=longitud))

@home_bp.route('/', methods=['GET', 'POST'])
def home():
    init_mysql()
    mensaje = None
    tipo_mensaje = None

    if request.method == 'POST':
        url_original = request.form.get('url_original', '').strip()
        url_imagen   = request.form.get('url_imagen', '').strip()
        descripcion  = request.form.get('descripcion', '').strip()

        if not url_original:
            mensaje = 'El campo de enlace es obligatorio.'
            tipo_mensaje = 'danger'
        elif enlace_ya_existe(url_original):
            mensaje = 'Este enlace ya fue registrado anteriormente.'
            tipo_mensaje = 'warning'
        else:
            enlace_id = generar_codigo()
            url_corta = request.host_url + enlace_id
            guardar_enlace_mysql(enlace_id, url_original, url_corta)
            guardar_enlace_mongo(enlace_id, url_imagen, descripcion)
            mensaje = f'Enlace acortado creado exitosamente: {url_corta}'
            tipo_mensaje = 'success'

    return render_template('home.html', mensaje=mensaje, tipo_mensaje=tipo_mensaje)
