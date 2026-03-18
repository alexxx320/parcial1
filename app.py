from flask import Flask
from controllers.home_controller import home_bp
from controllers.enlaces_controller import enlaces_bp
from controllers.redirect_controller import redirect_bp

app = Flask(__name__, template_folder='views/templates')

app.secret_key = 'parcial1_secret_key'

# Registrar blueprints
app.register_blueprint(home_bp)
app.register_blueprint(enlaces_bp)
app.register_blueprint(redirect_bp)

if __name__ == '__main__':
    app.run(debug=True)
