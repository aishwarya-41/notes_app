from . import db

class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    reason = db.Column(db.String(100),nullable=False)
    description = db.Column(db.String(200),nullable=False)

    