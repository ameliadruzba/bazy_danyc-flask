from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)           # tworzy glowna aplikacje flask
app.config.from_object(Config)  # flask dodaje ustawienia z pliku config
db = SQLAlchemy(app)            # polacz mnie z baza i pozwol mi pracowac 
migrate = Migrate(app, db)      # latwe zarzadzanie baza danych 

from app import routes, models