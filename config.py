"""
Configuration file for the task manager application.
This file handles all config settings like database connection.
"""
import os

class Config:
    """Base configuration - Database setup (SQLite)"""
    # SQLite database location (stored in instance folder)
    # Use absolute path to avoid issues with relative paths
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(basedir, "instance", "database.db")}'
    
    # This prevents Flask-SQLAlchemy from tracking object modifications
    # (saves memory, we don't need it for this app)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
