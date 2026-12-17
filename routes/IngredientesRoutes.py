from flask import Blueprint,jsonify,render_template,request,redirect
from services.IngredientServices import IngredientServices
from routes.AuthRoute import login_required

ingredients_bp = Blueprint("ingrediates",__name__)

@ingredients_bp.route("/<int:meal_id>/getallingredientes", methods = ["GET"])
def get_meal_ingredients(meal_id):
    ingredients = IngredientServices.get_meal_ingredients(meal_id)

    if ingredients:
        return ([
        {
            "id": ingrediant.IngredientId,
            "MealId": ingrediant.MealId,
            "Name": ingrediant.Name,
            "Quantity":ingrediant.Quantity,
            "Units": ingrediant.Units
        }
        for ingrediant in ingredients
        ])
    
    return {"message":"No ingreadiates found"}

