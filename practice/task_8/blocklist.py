from application import db, jwt


class TokenBlockList(db.Model):
    id = db.Column(db.String(10), primary_key=True)
    jti = db.Column(db.String(36))
    created_at = db.Column(db.DateTime)


@jwt.token_in_blocklist_loader
def check_if_token_blocked(jwt_header, jwt_payload):
    jti = jwt_payload['jti']
    token = db.session.query(TokenBlockList.id).filter_by(jti=jti).scalar()
    return token is not None
