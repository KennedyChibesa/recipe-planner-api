from extensions import db


# =========================
# RECIPE
# =========================
class Recipe(db.Model):
    __tablename__ = "Recipe"

    RecipeId = db.Column(db.Integer, primary_key=True)
    MealId = db.Column(db.Integer, db.ForeignKey("Meals.MealId",ondelete="CASCADE"))

    StepNumber = db.Column(db.Integer)
    Instruction = db.Column(db.String)