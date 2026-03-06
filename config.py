import os

class Config:
    SECRET_KEY = "mi_clave_secreta"
    SQLALCHEMY_DATABASE_URI = "sqlite:///reposteria.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False