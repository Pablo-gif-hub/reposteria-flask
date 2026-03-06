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

    # Importar blueprints y panel admin
    from .auth import auth_bp
    from .admin import config_admin

    login_manager.login_view = "auth.login"
    config_admin()
    app.register_blueprint(auth_bp)

    return app