from app.extensions import db


class Produto(db.Model):
    __tablename__ = "produtos"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    preco = db.Column(db.Float, nullable=False)
    
    # Chave estrangeira (Foreign Key) ligando fisicamente o Produto à Categoria
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'), nullable=False)

    def to_dict(self):
        """Transforma o objeto em dicionário para facilitar a entrega em JSON na API"""
        return {
            "id": self.id, 
            "nome": self.nome, 
            "preco": self.preco, 
            "categoria": self.categoria.nome
        }