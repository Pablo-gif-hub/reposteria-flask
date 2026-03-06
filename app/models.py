from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extension import db

# ----------------------------
# Modelo de Usuario
# ----------------------------
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(250), nullable=False)
    role = db.Column(db.String(100), default="user")  # user o admin

    def set_password(self, password):
        """Crea el hash de la contraseña"""
        self.password = generate_password_hash(password)
        
    def check_password(self, password):
        """Verifica la contraseña"""
        return check_password_hash(self.password, password)

# ----------------------------
# Modelo de Productos
# ----------------------------
class Productos(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categorias.id'))
    
    categoria = db.relationship("Categorias", backref="productos")

# ----------------------------
# Modelo de Categorías
# ----------------------------
class Categorias(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)