from flask import render_template, redirect, url_for, flash

from shelter import app, db
from shelter.forms import ContactForm
from shelter.models import Cat, Dog, Adopter


@app.route('/')
def main_page():
    return render_template('home.html')

@app.route('/cats')
def cats_page():
    cats = Cat.query.all()
    return render_template('cats.html', cats=cats)

@app.route('/dogs')
def dogs_page():
    dogs = Dog.query.all()
    return render_template('dogs.html', dogs=dogs)

@app.route('/form', methods=['GET', 'POST'])
def form_page():
    form = ContactForm()
    if form.validate_on_submit():
        new_adopter = Adopter(pet=form.pet.data,
                              name=form.name.data,
                              phone=form.phone.data,
                              email=form.email.data)
        db.session.add(new_adopter)
        db.session.commit()
        return redirect(url_for('filled_form_page'))
    if form.errors:
        for err_msg in form.errors.values():
            flash(f"There was an error {err_msg}", category='danger')

    return render_template('form.html', form=form)

@app.route('/filled_form')
def filled_form_page():
    return render_template('filled_form.html')