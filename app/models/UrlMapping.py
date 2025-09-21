from ..extensions import db

class UrlMapping(db.Model):
    short_url=db.Column(db.String(10))
    long_url=db.Column(db.String(100))
    creation_date=db.Column(db.DateTime)
    expiration_date=db.Column(db.DateTime)
    user_id=db.Column(db.Integer)
    click_count=db.Column(db.Integer)