from extensions import db
from datetime import datetime




# =========================
# MEAL
# =========================
class Meal(db.Model):
    __tablename__ = "Meals"

    MealId = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String, nullable=False)
    DietaryType = db.Column(db.Integer , nullable=True)
    Description = db.Column(db.String) # remove from db
    CreatedAt = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    ingredients = db.relationship("Ingredient",cascade="all, delete-orphan", backref="meal")
    recipes = db.relationship("Recipe",cascade="all, delete-orphan", backref="meal")
    plan_meals = db.relationship("PlanMeal", cascade="all, delete-orphan", backref="meal")

    def to_dict(self):
        return {
            "id": self.MealId,
            "name": self.Name,
            "dietaryType": self.DietaryType
        }


