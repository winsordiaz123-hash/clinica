from flask import Flask, render_template
import flask_sqlalchemy
import flask_migrate
from config import Config

db = flask_sqlalchemy.SQLAlchemy()
migrate = flask_migrate.Migrate()

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Importar y registrar blueprints
    from app.medicos.routes import bp_medicos
    from app.pacientes.routes import bp_pacientes
    from app.citas.routes import bp_citas
    
    app.register_blueprint(bp_medicos, url_prefix='/medicos')
    app.register_blueprint(bp_pacientes, url_prefix='/pacientes')
    app.register_blueprint(bp_citas, url_prefix='/citas')
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    return app

# Importar modelos
from app import models