from flask import Blueprint ,render_template
from services.MealSerivices import MealServices
from services.RecipeServices import RecipeServices
from services.IngredientServices import IngredientServices
from services.MealPlanServices import MealPlanServices

user_bp = Blueprint("user",__name__)

@user_bp.route("/<int:meal_id>/recipe")
def view_recipe(meal_id):
    

    meal = MealServices.get_meal_by_id(meal_id)
    recipe = RecipeServices.get_all_steps(meal_id)
    ingredient = IngredientServices.get_meal_ingredients(meal_id)

    return render_template("",meal=meal,recipe=recipe,ingredient=ingredient)

@user_bp.route("/getallmeals",methods=["GET"])
def get_all_meals ():
    meals = MealServices.get_all_meals()
    return render_template("recipe-public_1.html",meals=meals)
    
