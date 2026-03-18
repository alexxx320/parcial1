# ============================================
# SCRIPT DE RUTAS - Acortador de Enlaces
# Proyecto: parcial1
# Framework: Flask con Blueprints (MVC)
# ============================================

# --------------------------------------------
# RUTA 1 — HOME
# --------------------------------------------
# URL:      /
# Método:   GET  → Muestra el formulario de registro de enlace
# Método:   POST → Procesa el formulario:
#                  - Verifica si la URL ya existe en MySQL
#                  - Si existe: muestra mensaje de advertencia
#                  - Si no existe: genera código aleatorio (máx 8 chars),
#                    guarda URL original y corta en MySQL,
#                    guarda imagen y descripción en MongoDB
# Archivo:  controllers/home_controller.py → función home()
# Template: views/templates/home.html
# --------------------------------------------

# --------------------------------------------
# RUTA 2 — ENLACES
# --------------------------------------------
# URL:      /enlaces
# Método:   GET → Muestra tabla con todos los enlaces registrados
#                 combinando datos de MySQL (url_original, url_corta)
#                 y MongoDB (url_imagen, descripcion) mediante ID compartido
# Archivo:  controllers/enlaces_controller.py → función enlaces()
# Template: views/templates/enlaces.html
# --------------------------------------------

# --------------------------------------------
# RUTA 3 — ELIMINAR ENLACE
# --------------------------------------------
# URL:      /eliminar/<enlace_id>
# Método:   POST → Elimina el registro del enlace indicado
#                  tanto en MySQL como en MongoDB usando el ID compartido
# Archivo:  controllers/enlaces_controller.py → función eliminar()
# Redirige: /enlaces
# --------------------------------------------

# --------------------------------------------
# RUTA 4 — REDIRECCIÓN
# --------------------------------------------
# URL:      /<codigo>
# Método:   GET → Busca el código en MySQL y redirige
#                 automáticamente a la URL original
#                 Si no existe el código, retorna 404
# Archivo:  controllers/redirect_controller.py → función redirigir()
# Nota:     Rutas reservadas excluidas: /enlaces, /static, /favicon.ico
# --------------------------------------------


# ============================================
# RESUMEN DE RUTAS
# ============================================
# GET  /                    → Formulario HOME
# POST /                    → Procesar formulario HOME
# GET  /enlaces             → Tabla de todos los enlaces
# POST /eliminar/<id>       → Eliminar enlace por ID
# GET  /<codigo>            → Redirigir a URL original
# ============================================
