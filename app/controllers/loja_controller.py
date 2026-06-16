# Arquivo: app/controllers/loja_ctrl.py
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import Categoria, Produto, Usuario


# ==========================================
# 👤 CRUD DE USUÁRIOS
# ==========================================
def listar_todos_usuarios():
    return Usuario.query.order_by(Usuario.id.desc()).all()

def obter_usuario(usuario_id):
    return Usuario.query.get_or_404(usuario_id)

def salvar_usuario(nome, email, senha=None, usuario_id=None):
    if not nome or not email:
        return False, "Nome e E-mail são campos obrigatórios."
        
    try:
        if usuario_id:  # Modo Edição
            usuario = obter_usuario(usuario_id)
            usuario.nome = nome
            usuario.email = email
            if senha and senha.strip():  # Senha só muda se for preenchida
                usuario.set_senha(senha) 
            mensagem = "Usuário atualizado com sucesso!"
        else:  # Modo Cadastro
            if not senha:
                return False, "A senha é obrigatória para novos usuários."
            usuario = Usuario(nome=nome, email=email)
            usuario.set_senha(senha)
            db.session.add(usuario) 
            mensagem = "Usuário cadastrado com sucesso!"
            
        db.session.commit() 
        return True, mensagem
    except IntegrityError:
        db.session.rollback()
        return False, "Erro: Este e-mail já está cadastrado."
    except Exception as e:
        db.session.rollback()
        return False, f"Erro interno: {str(e)}"

def excluir_usuario(usuario_id):
    usuario = obter_usuario(usuario_id)
    try:
        db.session.delete(usuario)
        db.session.commit()
        return True, "Usuário excluído com sucesso!"
    except Exception as e:
        db.session.rollback()
        return False, f"Erro ao excluir usuário: {str(e)}"

# ==========================================
# 🏷️ CRUD DE CATEGORIAS
# ==========================================
def listar_todas_categorias():
    return Categoria.query.order_by(Categoria.id.desc()).all()

def obter_categoria(categoria_id):
    return Categoria.query.get_or_404(categoria_id)

def salvar_categoria(nome, categoria_id=None):
    if not nome or not nome.strip():
        return False, "O nome da categoria é obrigatório."
        
    try:
        if categoria_id:  # Modo Edição
            categoria = obter_categoria(categoria_id)
            categoria.nome = nome.strip()
            mensagem = "Categoria atualizada com sucesso!"
        else:  # Modo Cadastro
            categoria = Categoria(nome=nome.strip())
            db.session.add(categoria)
            mensagem = "Categoria adicionada com sucesso!"
            
        db.session.commit()
        return True, mensagem
    except Exception as e:
        db.session.rollback()
        return False, f"Erro interno: {str(e)}"

def excluir_categoria(categoria_id):
    categoria = obter_categoria(categoria_id)
    # Validação de integridade: impede exclusão se houver produtos órfãos
    if categoria.produtos: 
        return False, "Não é possível excluir uma categoria que possui produtos vinculados."
        
    try:
        db.session.delete(categoria)
        db.session.commit()
        return True, "Categoria excluída com sucesso!"
    except Exception as e:
        db.session.rollback()
        return False, f"Erro ao excluir categoria: {str(e)}"

# ==========================================
# 📦 CRUD DE PRODUTOS
# ==========================================
def listar_todos_produtos():
    return Produto.query.order_by(Produto.id.desc()).all()

def obter_produto(produto_id):
    return Produto.query.get_or_404(produto_id)

def salvar_produto(nome, preco, categoria_id, produto_id=None):
    if not nome or not nome.strip():
        return False, "O nome do produto é obrigatório."
    if preco <= 0:
        return False, "O preço deve ser maior que zero."
        
    categoria = Categoria.query.get(categoria_id)
    if not categoria:
        return False, "Categoria inválida."

    try:
        if produto_id:  # Modo Edição
            produto = obter_produto(produto_id)
            produto.nome = nome.strip()
            produto.preco = preco
            produto.categoria_id = categoria_id
            mensagem = "Produto atualizado com sucesso!"
        else:  # Modo Cadastro
            produto = Produto(nome=nome.strip(), preco=preco, categoria_id=categoria.id)
            db.session.add(produto)
            mensagem = "Produto cadastrado com sucesso!"

        db.session.commit()
        return True, mensagem
    except Exception as e:
        db.session.rollback()
        return False, f"Erro interno: {str(e)}"

def excluir_produto(produto_id):
    produto = obter_produto(produto_id)
    try:
        db.session.delete(produto)
        db.session.commit()
        return True, "Produto excluído com sucesso!"
    except Exception as e:
        db.session.rollback()
        return False, f"Erro ao excluir produto: {str(e)}"