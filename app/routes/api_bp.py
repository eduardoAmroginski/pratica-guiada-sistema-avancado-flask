# Arquivo: app/rotas/api_bp.py
from flask import Blueprint, jsonify

from app.models import Categoria, Produto, Usuario

api_bp = Blueprint('api', __name__, url_prefix="/api")

@api_bp.route("/produtos", methods=["GET"])
def get_produtos():
    produtos = Produto.query.all()
    # Usando o método .to_dict() que criamos no models.py!
    lista_json = [p.to_dict() for p in produtos]
    return jsonify(lista_json), 200

@api_bp.route("/categorias", methods=["GET"])
def get_categorias():
    categorias = Categoria.query.all()
    lista_json = [{"id": c.id, "nome": c.nome} for c in categorias]
    return jsonify(lista_json), 200

@api_bp.route("/usuarios", methods=["GET"])
def get_usuarios():
    usuarios = Usuario.query.all()
    lista_json = [usuario.to_dict() for usuario in usuarios]
    return jsonify(lista_json), 200