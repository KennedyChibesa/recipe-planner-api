from flask import Blueprint,jsonify,request
from services.IngredientServices import IngredientServices
from routes.AuthRoute import login_required

admin_ingredients_bp = Blueprint("adminingrediates",__name__)

@admin_ingredients_bp.route("/<int:meal_id>/addingredient" , methods = ["POST"])
@login_required
def add_ingrediant(meal_id):
    ingredients_details = request.form

    name = ingredients_details.get("Name")
    quantity =ingredients_details.get("Quantity")
    units = ingredients_details.get("Units")

    if not name or not quantity or not units:
        return jsonify({
            "success": False,
            "message": "missing field",
            }), 400
    
    ingredient =  IngredientServices.add_ingredient_to_meal(meal_id,name,int(quantity),units)

    if ingredient is None:
        return jsonify({
            "success": False,
            "message": "Meal not found."
        }), 404

    return jsonify({
            "success": True,
            "message": "Ingredient added successfully.",
            "ingredient": {
                "id": ingredient.IngredientId,
                "meal_id": ingredient.MealId,
                "name": ingredient.Name,
                "quantity":ingredient.Quantity,
                "unit": ingredient.Units
            }
            }), 201

@admin_ingredients_bp.route("/<int:id>/deleteingredient" , methods = ["DELETE"])
@login_required
def delete_ingrediant(id):
    is_deleted = IngredientServices.delete_ingredient(id)

    if is_deleted is False:
         return jsonify({
            "success": False,
            "message": "Ingredient not found",
            }), 404
    
    return jsonify({
            "success": True,
            "message": "Ingredient deleted successfully.",
            }), 200

@admin_ingredients_bp.route("/<int:ingredient_id>/editingredient" , methods = ["POST"])
@login_required
def edit_ingredient(ingredient_id):
    ingredient = IngredientServices.get_ingredient(ingredient_id)
    if ingredient  is None:
         return jsonify({
        "success": False,
        "message": "Ingredient not found",
    }), 404 
    
    if request.method == "POST":
        ingredients_details = request.form
        name = ingredients_details.get("Name")
        quantity =ingredients_details.get("Quantity")
        units = ingredients_details.get("Units")

        if not name or not quantity or not units:
            return jsonify({
                "success": False,
                "message": "Missing field."
                }), 400
        
        ingredient = IngredientServices.edit_ingredient(ingredient_id,name,int(quantity),units)

        if ingredient is None:
            return jsonify({
                "success": False,
                "message": "Meal not found."
            }), 404

        return jsonify({
            "success": True,
            "message": "Ingredient edited successfully.",
            "ingredient": {
                "id": ingredient.IngredientId,
                "meal_id": ingredient.MealId,
                "name": ingredient.Name,
                "quantity":ingredient.Quantity,
                "unit": ingredient.Units
            }
            }), 200
    


