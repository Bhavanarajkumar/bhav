"""
Main application file - Entry point for the Task Manager API.
This file:
1. Creates the Flask app
2. Loads configuration
3. Initializes the database
4. Registers all routes (API endpoints)
"""
from flask import Flask
from config import Config
from models.task import db
from routes.tasks import tasks_bp

def create_app():
    """
    Application factory function.
    This pattern allows us to create multiple Flask app instances if needed.
    """
    app = Flask(__name__)
    
    # Load configuration from config.py
    app.config.from_object(Config)
    
    # Initialize database with this app
    db.init_app(app)
    
    # Create database tables (runs once on startup)
    with app.app_context():
        db.create_all()
    
    # Register routes/blueprints
    app.register_blueprint(tasks_bp)
    
    # Optional: Add a simple health check endpoint
    @app.route('/health', methods=['GET'])
    def health_check():
        """Simple endpoint to check if API is running."""
        return {'status': 'API is running!'}, 200
    
    return app

# Create the Flask app instance
app = create_app()

# Run the app if this file is executed directly
if __name__ == '__main__':
    # Debug mode for development (auto-reload on code changes)
    # Set to False in production
    app.run(debug=True, port=5000)
def update_task(id):
    task = Task.query.get_or_404(id)
    data = request.get_json()
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.completed = data.get('completed', task.completed)
    db.session.commit()
    return jsonify(task.to_dict())

@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return '', 204

if __name__ == '__main__':
    app.run(debug=False)
