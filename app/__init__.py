
import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)

# Chave secreta da aplicação
app.config['SECRET_KEY'] = os.environ.get(
    'SECRET_KEY',
    'chave-temporaria-para-desenvolvimento'
)

# Configuração do banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///microblog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Configuração das fotos de perfil
app.config['UPLOAD_FOLDER'] = os.path.join(
    app.root_path, 'static', 'uploads'
)

# Limite de tamanho da imagem: 2 MB
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024

# Inicialização do banco de dados
db = SQLAlchemy(app)

# Configuração do Flask-Login
login = LoginManager(app)
login.login_view = 'login'

from app import routes
