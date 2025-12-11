from app import db
from datetime import datetime

class User(db.Model):   # ten argument w klasie daje jasny sygnal ze tworzymy baze danych
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), index=True, unique=True)
    # username = nazwa użytkownika
    # String(100) = do 100 znaków
    # index=True = dodaje indexy
    # unique=True = nie może się powtórzyć
    email = db.Column(db.String(200), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    # szyfrowanie hasla

    def __str__(self):
       return f"<User {self.username}>"

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    body = db.Column(db.Text)
    created = db.Column(db.DateTime, index=True, default=datetime)
    # default=datetime.utcnow - w momencie dodawania posta dodaje sie czas, UTC - uniwersalny czas 
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __str__(self):
       return f"<Post {self.id} {self.body[:50]} ...>"