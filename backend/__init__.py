from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__,template_folder='../frontend/templates',static_folder='../frontend/static')

    app.config['SECRET_KEY']='1234'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/notes'

    db.init_app(app)

    from .views import views
    app.register_blueprint(views)

    return app