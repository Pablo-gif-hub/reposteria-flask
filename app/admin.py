from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from app.models import User, productos, categorias
from app.extension import db

# Crear instancia de Admin
admin = Admin(name="Panel de Repostería", template_mode="bootstrap4")


# Clase de seguridad para vistas
class SecurityModelView(ModelView):
    def is_accessible(self):
        # Solo permitir a usuarios con role "admin"
        return current_user.is_authenticated and current_user.role == "admin"

    def inaccessible_callback(self, name, **kwargs):
        # Redirigir o mostrar mensaje si no tiene acceso
        from flask import redirect, url_for
        return redirect(url_for("auth.login"))

# Función para configurar el panel admin
def config_admin():
    # Usuarios
    admin.add_view(SecurityModelView(User, db.session, category="Gestión"))
    # Productos
    admin.add_view(SecurityModelView(productos, db.session, category="Gestión"))
    # Categorías
    admin.add_view(SecurityModelView(categorias, db.session, category="Gestión"))