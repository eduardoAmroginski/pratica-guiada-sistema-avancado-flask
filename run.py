# Arquivo: run.py na raiz do projeto
from app import create_app

# Chama a fábrica de aplicativos
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
