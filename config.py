import os

class Config:
    SECRET_KEY = "smart_lost_found_secret"

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:Meenakshi%402006@localhost/smart_lost_found"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join("frontend", "static", "assets", "uploads")