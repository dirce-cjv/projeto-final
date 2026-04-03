from flask import Flask
from flask_cors import CORS

from config import Config
from routes.categorize_routes import categorize_blueprint
from routes.import_routes import import_blueprint


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/*": {"origins": "*"}})

    @app.get("/teste")
    def health_check():
        return {"message": "Servidor financeiro ativo"}

    app.register_blueprint(import_blueprint)
    app.register_blueprint(categorize_blueprint)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=True)
