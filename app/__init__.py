from flask import Flask, render_template
from flask_cors import CORS

def create_app():
    """Factory function to create the Flask application."""
    app = Flask(__name__, template_folder='templates', instance_relative_config=True)
    CORS(app)

    from . import routes
    app.register_blueprint(routes.api_bp)

    @app.route('/')
    def index():
        return render_template('index.html')

    return app