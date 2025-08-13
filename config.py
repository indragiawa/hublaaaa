import os
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'ganti-dengan-secret-key-yang-aman'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'osis.sqlite')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
