from extensions import db


# =========================
# PLAN MEAL (JOIN TABLE)
# =========================
class PlanMeal(db.Model):
    __tablename__ = "PlanMeals"

    PlanMealId = db.Column(db.Integer, primary_key=True)
    MealPlanId = db.Column(db.Integer, db.ForeignKey("MealPlans.Id",ondelete="CASCADE"))
    MealId = db.Column(db.Integer, db.ForeignKey("Meals.MealId",ondelete="CASCADE"))

    DayOfWeek = db.Column(db.String)
