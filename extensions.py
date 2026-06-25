from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
from flask import Flask
from extensions import db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

from models import Institution

@app.route("/")
def home():
    return "AI CRM Running Successfully"

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)