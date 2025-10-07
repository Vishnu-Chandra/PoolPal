# app/__init__.py
from flask import Flask
import os
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
 # Uncomment if using Flask-Bootstrap
from flask_migrate import Migrate # Optional

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login' # Redirect to login page if user is not logged in
login_manager.login_message_category = 'info' # Bootstrap class for flash message
 # Uncomment if using Flask-Bootstrap
migrate = Migrate() # Optional

def create_app():
    app = Flask(__name__)
    from dotenv import load_dotenv

# Optional: Load environment variables from a .env file
    basedir = os.path.abspath(os.path.dirname(__file__))
    load_dotenv(os.path.join(basedir, '.env'))
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'ilovepoolpal'
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


    db.init_app(app)
    login_manager.init_app(app)
    
    migrate.init_app(app, db) # Optional

    # Register Blueprints
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.routes import bp as main_bp
    app.register_blueprint(main_bp)

    # You can add more blueprints here if needed (e.g., for API)

    # Optional: Error handlers
    # from app import errors
    # app.register_blueprint(errors.bp)

    return app

# Import models at the bottom to avoid circular imports
from app import models