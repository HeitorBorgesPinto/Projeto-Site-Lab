import os
from flask import Blueprint, render_template, request, redirect, url_for, current_app, send_from_directory
from werkzeug.utils import secure_filename
from models.dog_model import DogModel

dog_bp = Blueprint('dog', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@dog_bp.route('/cadastrar-cao', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        description = request.form.get('description', '')
        location = request.form.get('location')
        size = request.form.get('size')
        aggressive = request.form.get('aggressive')
        injured = request.form.get('injured')
        collar = request.form.get('collar')
        urgency_input = request.form.get('urgency')

        file = request.files.get('photo')
        photo_filename = 'default.jpg'

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            upload_folder = current_app.config['UPLOAD_FOLDER']
            
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)

            file.save(os.path.join(upload_folder, filename))
            photo_filename = filename

        DogModel.add_dog(description, location, photo_filename, size, aggressive, injured, collar, urgency_input)
        return redirect(url_for('auth.dashboard'))

    return render_template('register_dog.html')

@dog_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)

@dog_bp.route('/caes-regiao', methods=['GET'])
def region_search():
    region = request.args.get('region', '')
    dogs = DogModel.get_by_location(region) if region else []
    return render_template('region_dogs.html', dogs=dogs, region=region)