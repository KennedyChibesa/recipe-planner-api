from extensions import db
import bcrypt  


# =========================
# ADMIN USER
# =========================
class AdminUser(db.Model):
    __tablename__ = "AdminUser"

    Id = db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(150), unique=True, nullable=False)
    PasswordHash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.PasswordHash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    def check_password(self , password):
        return bcrypt.checkpw( password.encode("utf-8"), self.PasswordHash.encode("utf-8") )


    def to_dict(self):
        return {
            "id": self.Id,
            "username": self.Username
        }