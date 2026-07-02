from flask import Blueprint,jsonify,render_template,request,redirect
from services.IngredientServices import IngredientServices
from routes.AuthRoute import login_required

ingredients_bp = Blueprint("ingrediates",__name__)

#Tested
@ingredients_bp.route("/<int:meal_id>/getallingredientes", methods = ["GET"])
def get_meal_ingredients(meal_id):
    ingredients = IngredientServices.get_meal_ingredients(meal_id)

    if ingredients:
        return jsonify([
        {
            "id": ingrediant.IngredientId,
            "MealId": ingrediant.MealId,
            "Name": ingrediant.Name,
            "Quantity":ingrediant.Quantity,
            "Units": ingrediant.Units
        }
        for ingrediant in ingredients
        ])
    
    return jsonify([{"message" : "list empty or meal does not exist"}])

@ingredients_bp.route("/<int:meal_id>/addingredient" , methods = ["POST"])
@login_required
def add_ingrediant(meal_id):
    ingredients_details = request.form

    name = ingredients_details.get("Name")
    quantity =ingredients_details.get("Quantity")
    units = ingredients_details.get("Units")

    if not name or not quantity or not units:
        return jsonify([{"message" : "name quantity or unismissing"}])
    
    ingredient =  IngredientServices.add_ingredient_to_meal(meal_id,name,quantity,units)
    return jsonify([
        {
            "id": ingredient.IngredientId,
            "MealId": ingredient.MealId,
            "Name": ingredient.Name,
            "Quantity":ingredient.Quantity,
            "Units": ingredient.Units
        }
        ])

@ingredients_bp.route("/<int:id>/deleteingredient" , methods = ["DELETE"])
@login_required
def delete_ingrediant(id):
    is_deleted = IngredientServices.delete_ingredient(id)

    if is_deleted is False:
        return jsonify([{"message" : "deleted failed"}])
    
    return jsonify([{"message" : "deleted successfully"}])

@ingredients_bp.route("/<int:ingredient_id>/editingredient" , methods = ["POST", "GET"])
@login_required
def edit_ingredient(ingredient_id):
    ingredients = IngredientServices.get_ingredient(ingredient_id)
    if ingredients  is None:
        return redirect()
    
    if request.method == "POST":
        ingredients_details = request.form
        name = ingredients_details.get("Name")
        quantity =ingredients_details.get("Quantity")
        units = ingredients_details.get("Units")

        if not name or not quantity or not units:
            return jsonify([{"message" : "missing field"}])
        
        ingredient = IngredientServices.edit_ingredient(ingredient_id,name,quantity,units)
        return jsonify([
        {
            "id": ingredient.IngredientId,
            "MealId": ingredient.MealId,
            "Name": ingredient.Name,
            "Quantity":ingredient.Quantity,
            "Units": ingredient.Units
        }
        ])
    
    return jsonify([
        {
            "id": ingredient.IngredientId,
            "MealId": ingredient.MealId,
            "Name": ingredient.Name,
            "Quantity":ingredient.Quantity,
            "Units": ingredient.Units
        }
        ])


