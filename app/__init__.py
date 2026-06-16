# Arquivo: app/__init__.py
import os

from dotenv import load_dotenv
from flask import Flask

# 1. Importamos nossas extensões neutras e os Blueprints
from app.extensions import cors, db
from app.routes import api_bp, web_bp

load_dotenv() # Traz as senhas do .env para a memória RAM

def create_app():
    app = Flask(__name__)
    
    # 2. Configurações de Banco e Segurança (Sessões/Flash Messages)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL")
    app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")
    
    # 3. Inicializa as extensões acoplando-as ao app atual
    db.init_app(app)
    
    # Ativa o CORS EXCLUSIVAMENTE para a nossa API. 
    # Nossas rotas Web (HTML) continuam bloqueadas e seguras!
    origens_permitidas = os.getenv("CORS_ORIGINS").split(",")
    cors.init_app(app, resources={r"/api/*": {"origins": origens_permitidas}})
    
    # 4. Registra os Blueprints (Nossos Módulos de Rotas)
    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp)
    
    # 5. Cria as tabelas físicas no banco de dados, se não existirem
    with app.app_context():
        db.create_all()
        
    return app
