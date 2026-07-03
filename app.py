from flask import Flask, jsonify,render_template
from extensions import db 
from routes.mealRoutes import meals_bp
from routes.SubcriptionRoute import subscription_bp
from routes.IngredientesRoutes import ingredients_bp
from routes.PlanMealRoutes import plan_meal_bp
from routes.RecipeRoutes import recipe_bp
from routes.MealPlanRoute import meal_plan_bp

# Register models for SQLAlchemy
from models.Ingredient import Ingredient
from models.Meal import Meal
from models.Mealplan import Mealplan
from models.PlanMeal import PlanMeal
from models.Recipe import Recipe
from models.Subscription import Subscription

app = Flask(__name__)

app.register_blueprint(meals_bp, url_prefix="/meals")
app.register_blueprint(subscription_bp, url_prefix="/subscription")
app.register_blueprint(ingredients_bp , url_prefix="/ingrediates" )
app.register_blueprint(plan_meal_bp, url_prefix = "/plan_meal")
app.register_blueprint(recipe_bp, url_prefix="/recipe")
app.register_blueprint(meal_plan_bp , url_prefix = "/mealplan")
# 1. configure database
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:<password>@localhost/Recipe-Planner"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def index ():
    return render_template("index.html")

@app.route("/meal_plan")
def meal_plan ():
    return render_template("Meal Plans.html")

@app.route("/meal_plan_details")
def meal_plan_details ():
    return render_template("Meal Plan Details.html")

@app.route("/admin_login")
def admin_login ():
    return render_template("Admin Login.html")

@app.route("/subscribe")
def subscribe ():
    return render_template("Subscribe.html")

@app.route("/Dashboard")
def dashboard ():
    return render_template("Dashboard.html")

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