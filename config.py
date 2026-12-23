import os

class Config:
    SECRET_KEY = None  # Set a private key before running

    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False