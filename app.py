import os
from datetime import timedelta

import click
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template

from extensions import db

from routes.mealRoutes import meals_bp
from routes.SubcriptionRoute import subscription_bp
from routes.IngredientesRoutes import ingredients_bp
from routes.MealPlanRoute import meal_plan_bp
from routes.AuthRoute import auth_bp
from routes.FooterRoutes import footer_bp
from routes.AdmineRoutes.AdminRecipeRoutes import admin_recipe_bp
from routes.AdmineRoutes.AdminIngredientRoutes import admin_ingredients_bp
from routes.AdmineRoutes.AdminMealRoutes import admin_meals_bp
from routes.AdmineRoutes.AdminSubscriptionRoutes import admin_subscription_bp
from routes.AdmineRoutes.AdminMealPlanRoutes import admin_meal_plan_bp

# Import all models so SQLAlchemy knows about them
from models.Ingredient import Ingredient
from models.Meal import Meal
from models.Mealplan import Mealplan
from models.PlanMeal import PlanMeal
from models.Recipe import Recipe
from models.Subscription import Subscription
from models.AdminUser import AdminUser


# --------------------------------------------------
# CONFIGURATION
# Settings come from the environment (or a local .env file), never from the code
# --------------------------------------------------

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.permanent_session_lifetime = timedelta(hours=2)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


# --------------------------------------------------
# PUBLIC ROUTES
# --------------------------------------------------

app.register_blueprint(meals_bp, url_prefix="/meals")
app.register_blueprint(subscription_bp, url_prefix="/subscription")
app.register_blueprint(ingredients_bp, url_prefix="/ingrediates")
app.register_blueprint(meal_plan_bp, url_prefix="/mealplan")
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(footer_bp, url_prefix="/footer")


# --------------------------------------------------
# ADMIN ROUTES
# --------------------------------------------------

app.register_blueprint(admin_subscription_bp, url_prefix="/admin/subscription")
app.register_blueprint(admin_ingredients_bp, url_prefix="/admin/ingrediantes")
app.register_blueprint(admin_recipe_bp, url_prefix="/admin/recipe")
app.register_blueprint(admin_meals_bp, url_prefix="/admin/meals")
app.register_blueprint(admin_meal_plan_bp, url_prefix="/admin/mealplan")


@app.route("/")
def index():
    return render_template("home.html")


# --------------------------------------------------
# ERRORS
# --------------------------------------------------

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


# int("abc") in a route means the client sent bad data, so answer 400 and not 500
@app.errorhandler(ValueError)
def invalid_value(error):
    return jsonify({
        "success": False,
        "message": "A number field has an invalid value."
    }), 400


# --------------------------------------------------
# SETUP COMMANDS
# --------------------------------------------------

@app.cli.command("init-db")
def init_db():
    """Create the database tables."""
    db.create_all()
    click.echo("Tables created.")


@app.cli.command("create-admin")
@click.option("--username", prompt=True)
@click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
def create_admin(username, password):
    """Create an admin user."""
    if AdminUser.query.filter_by(Username=username).first():
        raise click.ClickException("That username already exists.")

    admin = AdminUser(Username=username)
    admin.set_password(password)
    db.session.add(admin)
    db.session.commit()
    click.echo("Admin created.")


@app.cli.command("seed-demo")
def seed_demo():
    """Add sample meals, recipes and plans to an empty database."""
    from demo_data import add_demo_data

    if Meal.query.first():
        raise click.ClickException("The database already has meals, so nothing was added.")

    add_demo_data()
    click.echo("Demo data added.")


if __name__ == "__main__":
    app.run()
