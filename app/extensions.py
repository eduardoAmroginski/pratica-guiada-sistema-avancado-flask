from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

# Instanciamos os objetos vazios. Eles serão preenchidos depois na Fábrica de Aplicativos.
db = SQLAlchemy()
cors = CORS()