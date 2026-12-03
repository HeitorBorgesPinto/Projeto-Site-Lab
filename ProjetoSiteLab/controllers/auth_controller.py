from flask import Blueprint, render_template, request, redirect, url_for
from models.user_model import UserModel
from models.dog_model import DogModel

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if UserModel.validate_credentials(username, password):
            return redirect(url_for('auth.dashboard', username=username))
        else:
            error = "Usuário ou senha incorretos."

    return render_template('login.html', error=error)

@auth_bp.route('/dashboard')
def dashboard():
    username = request.args.get('username', 'Visitante')
    region = request.args.get('region', '')

    # Se o utilizador digitou uma região, filtra. Senão, mostra todos do feed.
    if region:
        dogs = DogModel.get_by_location(region)
    else:
        dogs = DogModel.get_all()

    return render_template('dashboard.html', username=username, dogs=dogs, region=region)