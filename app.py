from flask import Flask, jsonify, render_template
from extensions import db
from config import db_password, secret_key
from datetime import timedelta
import bcrypt

from routes.mealRoutes import meals_bp
from routes.SubcriptionRoute import subscription_bp
from routes.IngredientesRoutes import ingredients_bp
from routes.AdmineRoutes.AdminRecipeRoutes import admin_recipe_bp
from routes.MealPlanRoute import meal_plan_bp
from routes.AuthRoute import auth_bp
from UI_Routes.user_route.user import user_bp
from routes.AdmineRoutes.AdminIngredientRoutes import admin_ingredients_bp
from routes.AdmineRoutes.AdminMealRoutes import admin_meals_bp
from routes.AdmineRoutes.AdminSubscriptionRoutes import admin_subscription_bp
from routes.AdmineRoutes.AdminMealPlanRoutes import admin_meal_plan_bp
from routes.FooterRoutes import footer_bp



# --------------------------------------------------
# Import all models so SQLAlchemy knows about them
# --------------------------------------------------
from models.Ingredient import Ingredient
from models.Meal import Meal
from models.Mealplan import Mealplan
from models.PlanMeal import PlanMeal
from models.Recipe import Recipe
from models.Subscription import Subscription
from models.AdminUser import AdminUser


import os


app = Flask(__name__)


# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"postgresql://postgres:<password>@localhost/Recipe-Planner"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# Connect SQLAlchemy to Flask
db.init_app(app)


# --------------------------------------------------
# CREATE TABLES IF THEY DON'T EXIST AND DEFAULT ADMIN
# --------------------------------------------------

with app.app_context():

    # Create all database tables if they do not already exist
    db.create_all()

    # Check whether the default admin already exists
    admin = AdminUser.query.filter_by(
        Username="admin"
    ).first()

    # Create the admin only if it does not already exist
    if admin is None:

        hashed_password = bcrypt.hashpw(
            "1234".encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        admin = AdminUser(
            Username="admin",
            PasswordHash=hashed_password
        )

        db.session.add(admin)
        db.session.commit()

        print("Default admin account created.")


# --------------------------------------------------
# SESSION CONFIGURATION
# --------------------------------------------------

app.secret_key = secret_key
app.permanent_session_lifetime = timedelta(hours=2)


# --------------------------------------------------
# REGISTER BLUEPRINTS
# --------------------------------------------------

app.register_blueprint(meals_bp, url_prefix="/meals")
app.register_blueprint(subscription_bp, url_prefix="/subscription")
app.register_blueprint(ingredients_bp, url_prefix="/ingrediates")
app.register_blueprint(meal_plan_bp, url_prefix="/mealplan")
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(user_bp, url_prefix="/user")
app.register_blueprint(footer_bp, url_prefix="/footer")

app.register_blueprint(
    admin_subscription_bp,
    url_prefix="/admin/subscription"
)

app.register_blueprint(
    admin_ingredients_bp,
    url_prefix="/admin/ingrediantes"
)

app.register_blueprint(
    admin_recipe_bp,
    url_prefix="/admin/recipe"
)

app.register_blueprint(
    admin_meals_bp,
    url_prefix="/admin/meals"
)

app.register_blueprint(
    admin_meal_plan_bp,
    url_prefix="/admin/mealplan"
)


# --------------------------------------------------
# HOME ROUTE
# --------------------------------------------------

@app.route("/")
def index():
    return render_template("home.html")


# --------------------------------------------------
# RUN APP
# --------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)