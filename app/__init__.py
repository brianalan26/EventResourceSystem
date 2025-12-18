import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///app.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    with app.app_context():
        # Import parts of our application
        from .routes import events, resources, allocations, reports, main
        
        # Register Blueprints
        app.register_blueprint(main.bp)
        app.register_blueprint(events.bp)
        app.register_blueprint(resources.bp)
        app.register_blueprint(allocations.bp)
        app.register_blueprint(reports.bp)

        # Create database tables for our data models
        db.create_all()

    return app
