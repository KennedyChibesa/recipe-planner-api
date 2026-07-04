from flask import Flask, jsonify,render_template
from extensions import db 
from routes.mealRoutes import meals_bp
from routes.SubcriptionRoute import subscription_bp
from routes.IngredientesRoutes import ingredients_bp
from routes.RecipeRoutes import recipe_bp
from routes.MealPlanRoute import meal_plan_bp
from routes.AuthRoute import auth_bp
from UI_Routes.user_route.user import user_bp

# Register models for SQLAlchemy
from models.Ingredient import Ingredient
from models.Meal import Meal
from models.Mealplan import Mealplan
from models.PlanMeal import PlanMeal
from models.Recipe import Recipe
from models.Subscription import Subscription
import os
app = Flask(__name__)

app.register_blueprint(meals_bp, url_prefix="/meals")
app.register_blueprint(subscription_bp, url_prefix="/subscription")
app.register_blueprint(ingredients_bp , url_prefix="/ingrediates" )
app.register_blueprint(recipe_bp, url_prefix="/recipe")
app.register_blueprint(meal_plan_bp , url_prefix = "/mealplan")
app.register_blueprint(auth_bp , url_prefix="/auth")
app.register_blueprint(user_bp,url_prefix="/user")

app.secret_key = os.urandom(24)

# 1. configure database
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:<password>@localhost/Recipe-Planner"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)



@app.route("/")
def index ():
    return render_template("home.html")

# testing db connection to the meal tablecls
# @app.route("/meals")
# def get_meals():
#     meals = Meal.query.all()

#     result = []
#     for meal in meals:
#         result.append({
#             "id": meal.MealId,
#             "name": meal.Name,
#             "diet": str(meal.DietaryType),
#             "created": meal.CreatedAt
#         })

#     return jsonify(result)

# Testing db connection to the Ingredintes table 
# @app.route("/ingredients/debug")
# def debug_ingredients():
#     ingredients = Ingredient.query.all()

#     return jsonify([
#         {
#             "id": i.IngredientId,
#             "mealId": i.MealId,
#             "name": i.Name,
#             "quantity": i.Quantity,
#             "units": i.Units
#         }
#         for i in ingredients
#     ])

 # testing the meal plan teble 
# @app.route("/mealplans/debug")
# def debug_mealplans():
#     mealplans = Mealplan.query.all()

#     return jsonify([
#         {
#             "id": mp.Id,
#             "name": mp.Name,
#             "description": mp.Description,
#             "planType": mp.PlanType,
#             "createdAt": mp.CreatedAt,

#             # 🔥 PLANMEAL (relationship table)
#             "planMeals": [
#                 {
#                     "planMealId": pm.PlanMealId,
#                     "mealId": pm.MealId,
#                     "dayOfWeek": pm.DayOfWeek,

#                     # optional deep relationship (if Meal is loaded)
#                     "mealName": pm.meal.Name if pm.meal else None
#                 }
#                 for pm in mp.plan_meals
#             ],

#             # 🔥 SUBSCRIPTIONS (relationship table)
#             "subscriptions": [
#                 {
#                     "subscriptionId": s.SubscriptionId,
#                     "userName": s.UserName,
#                     "phone": s.PhoneNumber,
#                     "status": str(s.Status)
#                 }
#                 for s in mp.subscriptions
#             ]
#         }
#         for mp in mealplans
#     ])

# @app.route("/debug/meals/ingredients")
# def test_meal_ingredients():
#     meals = Meal.query.all()

#     return [
#         {
#             "mealId": m.MealId,
#             "mealName": m.Name,
#             "ingredients": [
#                 {
#                     "name": i.Name,
#                     "quantity": i.Quantity,
#                     "units": i.Units
#                 }
#                 for i in m.ingredients
#             ]
#         }
#         for m in meals
#     ]

# @app.route("/debug/meals/recipes")
# def test_meal_recipes():
#     meals = Meal.query.all()

#     return [
#         {
#             "mealId": m.MealId,
#             "mealName": m.Name,
#             "recipes": [
#                 {
#                     "step": r.StepNumber,
#                     "instruction": r.Instruction
#                 }
#                 for r in sorted(m.recipes, key=lambda x: x.StepNumber)
#             ]
#         }
#         for m in meals
#     ]
# @app.route("/debug/planmeals")
# def test_planmeals():
#     plan_meals = PlanMeal.query.all()

#     return [
#         {
#             "planMealId": pm.PlanMealId,
#             "mealPlanId": pm.MealPlanId,
#             "dayOfWeek": pm.DayOfWeek,
#             "mealId": pm.MealId,

#             # 🔥 critical relationship test
#             "mealName": pm.meal.Name if pm.meal else None
#         }
#         for pm in plan_meals
#     ]

if __name__ == "__main__":
    app.run(debug=True)