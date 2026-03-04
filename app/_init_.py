import pymysql
pymysql.install_as_MySQLdb()

from flask import Flask
from config import Config
from .extension import db, login_manager, admin


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)
    admin.init_app(app)

    # Importaciones internas
    from .models import User
    from .admin import config_admin
    from .auth import auth_bp

    # Configurar panel admin
    config_admin()

    # Registrar blueprint
    app.register_blueprint(auth_bp)

    return app