from shelter import db


class Adopter(db.Model):
    id = db.Column(db.Integer(), primary_key=True)
    pet = db.Column(db.String(length=30), nullable=False)
    name = db.Column(db.String(length=50), nullable=False)
    phone = db.Column(db.String(length=17), nullable=False)
    email = db.Column(db.String(length=50), nullable=False)

class Cat(db.Model):
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(length=30), nullable=False)
    age = db.Column(db.String(length=10), nullable=False)
    gender = db.Column(db.String(length=4), nullable=False)
    pic = db.Column(db.String(length=100), nullable=False)

    def __repr__(self):
        return f"Cat {self.name}"

class Dog(db.Model):
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(length=30), nullable=False)
    age = db.Column(db.String(length=10), nullable=False)
    gender = db.Column(db.String(length=4), nullable=False)
    pic = db.Column(db.String(length=100), nullable=False)

    def __repr__(self):
        return f"Dog {self.name}"