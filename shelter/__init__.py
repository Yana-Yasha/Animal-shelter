from flask import Flask, render_template
from shelter.forms import ContactForm
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SECRET_KEY'] = '989tertwetwt23'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///../instance/shelter.db'
db = SQLAlchemy(app)

from shelter import routes
from shelter.models import Cat, Dog

with app.app_context():
    db.create_all()