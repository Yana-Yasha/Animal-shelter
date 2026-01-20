from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Email


class ContactForm(FlaskForm):
    pet = StringField('Animal of interest', validators=[DataRequired(), Length(2)])
    name = StringField('Your name', validators=[DataRequired(), Length(2)])
    phone = StringField('Your phone number', validators=[DataRequired(), Length(15)])
    email = StringField('Your email', validators=[DataRequired(), Email()])
    submit = SubmitField('Submit')