from extensions import db
from datetime import datetime


# =========================
# MEAL PLAN
# =========================
class Mealplan(db.Model):
    __tablename__ = "MealPlans"

    Id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String)
    Description = db.Column(db.String)
    PlanType = db.Column(db.String) # remove from db
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    plan_meals = db.relationship("PlanMeal", backref="mealplan",cascade="all,delete-orphan",passive_deletes=True)
    subscriptions = db.relationship("Subscription", backref="mealplan")

