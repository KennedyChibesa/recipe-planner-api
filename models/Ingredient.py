from extensions import db

# =========================
# INGREDIENT
# =========================
class Ingredient(db.Model):
    __tablename__ = "Ingredient"

    IngredientId = db.Column(db.Integer, primary_key=True)
    MealId = db.Column(db.Integer, db.ForeignKey("Meal.MealId",ondelete="CASCADE"))

    Name = db.Column(db.String)
    Quantity = db.Column(db.Integer)
    Units = db.Column(db.String)

    def to_dict(self):
        return {
            "id": self.IngredientId,
            "meal_id": self.MealId,
            "name": self.Name,
            "quantity": self.Quantity,
            "units": self.Units
        }