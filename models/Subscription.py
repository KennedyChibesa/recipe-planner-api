from extensions import db
from enums.Status import Status
from datetime import datetime 

# =========================
# SUBSCRIPTION
# =========================
class Subscription(db.Model):
    __tablename__ = "Subscriptions"

    SubscriptionId = db.Column(db.Integer, primary_key=True)
    UserName = db.Column(db.String)
    PhoneNumber = db.Column(db.String)
    MealPlanId = db.Column(db.Integer, db.ForeignKey("MealPlans.Id"))

    Status = db.Column(db.Integer)
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow)