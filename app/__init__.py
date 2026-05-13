import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from dotenv import load_dotenv
from urllib.parse import quote_plus

# Load environment variables
load_dotenv()

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()

@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__)
    
    # Configure the app
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
    
    # Database configuration - using SQLite for easier setup
    # You can switch to MySQL later by uncommenting the MySQL config below
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///file_storage.db'
    
    # MySQL configuration (uncomment when mysqlclient is installed)
    # password = quote_plus(os.getenv('MYSQL_PASSWORD', ''))
    # username = quote_plus(os.getenv('MYSQL_USER', ''))
    # host = os.getenv('MYSQL_HOST', 'localhost')
    # database = os.getenv('MYSQL_DB', 'file_storage')
    # app.config['SQLALCHEMY_DATABASE_URI'] = (
    #     f"mysql://{username}:{password}@{host}/{database}?charset=utf8mb4"
    # )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
        'pool_size': 10,
        'pool_recycle': 3600,
    }
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    app.config['UPLOAD_FOLDER'] = os.path.join(app.static_folder, 'uploads')

    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # Register blueprints
    from app.routes import main, auth
    app.register_blueprint(main)
    app.register_blueprint(auth)

    # Create upload directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    return app 