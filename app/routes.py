
import os
import uuid

from flask import render_template, request, redirect, url_for
from flask_login import (
    current_user,
    login_user,
    logout_user,
    login_required
)
from werkzeug.utils import secure_filename

from app import app

from app.alquimias import (
    validate_user_password,
    user_exists,
    create_user,
    create_post,
    get_timeline,
    update_user_profile
)


# Extensões permitidas para as fotos
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}


# ==========================================
# 1. PÁGINA INICIAL
# ==========================================

@app.route('/')
@login_required
def index():
    timeline = get_timeline()

    return render_template(
        'index.html',
        timeline=timeline
    )


# ==========================================
# 2. LOGIN
# ==========================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = validate_user_password(username, password)

        if user:
            login_user(user)
            return redirect(url_for('index'))

        return 'Usuário ou senha incorretos!'

    return render_template('login.html')


# ==========================================
# 3. CADASTRO
# ==========================================

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        photo_url = request.form['photo_url']
        bio = request.form['bio']

        if user_exists(username):
            return 'Esse nome de usuário já existe!'

        create_user(username, password, photo_url, bio)

        return redirect(url_for('login'))

    return render_template('cadastro.html')


# ==========================================
# 4. LOGOUT
# ==========================================

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


# ==========================================
# 5. CRIAR PUBLICAÇÃO
# ==========================================

@app.route('/post', methods=['GET', 'POST'])
@login_required
def post():
    if request.method == 'POST':
        body = request.form['body']

        if body.strip():
            create_post(body, current_user)

        return redirect(url_for('index'))

    return render_template('post.html')


# ==========================================
# 6. EDITAR PERFIL E ENVIAR FOTO
# ==========================================

@app.route('/perfil', methods=['GET', 'POST'])
@login_required
def perfil():
    if request.method == 'POST':

        bio = request.form['bio']

        # Mantém a foto atual caso nenhuma nova seja escolhida
        photo_url = current_user.photo_url

        photo = request.files.get('photo')

        if photo and photo.filename:

            filename = secure_filename(photo.filename)

            if '.' not in filename:
                return 'Arquivo de imagem inválido!'

            extension = filename.rsplit('.', 1)[1].lower()

            if extension not in ALLOWED_EXTENSIONS:
                return 'Formato não permitido! Use JPG, PNG, GIF ou WEBP.'

            # Cria um nome único para evitar conflitos
            new_filename = f'{uuid.uuid4().hex}.{extension}'

            # Salva a imagem na pasta uploads
            photo.save(
                os.path.join(
                    app.config['UPLOAD_FOLDER'],
                    new_filename
                )
            )

            photo_url = url_for(
                'static',
                filename=f'uploads/{new_filename}'
            )

        update_user_profile(
            current_user,
            photo_url,
            bio
        )

        return redirect(url_for('index'))

    return render_template('perfil.html')
