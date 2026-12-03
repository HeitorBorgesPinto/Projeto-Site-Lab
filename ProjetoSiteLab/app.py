import os
from flask import Flask
from database import init_db
from controllers.auth_controller import auth_bp
from controllers.dog_controller import dog_bp

app = Flask(__name__, template_folder='views')

# Configuração da pasta de uploads de fotos
UPLOAD_FOLDER = os.path.join(app.root_path, 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Inicializa a base de dados em SQLite puro ao arrancar
init_db()

# Registo dos Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(dog_bp)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)