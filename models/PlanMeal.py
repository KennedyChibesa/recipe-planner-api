from extensions import db


# =========================
# PLAN MEAL (JOIN TABLE)
# =========================
class PlanMeal(db.Model):
    __tablename__ = "PlanMeal"

    PlanMealId = db.Column(db.Integer, primary_key=True)
    MealPlanId = db.Column(db.Integer, db.ForeignKey("Mealplan.Id",ondelete="CASCADE"))
    MealId = db.Column(db.Integer, db.ForeignKey("Meal.MealId",ondelete="CASCADE"))

    DayOfWeek = db.Column(db.String)
