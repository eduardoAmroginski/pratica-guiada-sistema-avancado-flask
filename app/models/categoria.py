from app.extensions import db


class Categoria(db.Model):
    __tablename__ = "categorias"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    
    # O relationship cria uma lista virtual de produtos para esta categoria (Navegação Python)
    produtos = db.relationship('Produto', backref='categoria', lazy=True)

    def to_dict(self):
        """Transforma o objeto em dicionário para facilitar a entrega em JSON na API"""
        return {
            "id": self.id, 
            "nome": self.nome
        }