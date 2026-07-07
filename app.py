from flask import Flask, jsonify,render_template
print("Starting...")

from extensions import db
print("db loaded")

from routes.mealRoutes import meals_bp
print("meal routes loaded")

from routes.SubcriptionRoute import subscription_bp
print("subscription loaded")

from routes.IngredientesRoutes import ingredients_bp
print("ingredients loaded")

from routes.RecipeRoutes import recipe_bp
print("recipe loaded")

from routes.MealPlanRoute import meal_plan_bp
print("mealplan loaded")

from routes.AuthRoute import auth_bp
print("auth loaded")

from UI_Routes.user_route.user import user_bp
print("user ui loaded")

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

if __name__ == "__main__":
    app.run(debug=True)