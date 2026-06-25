from flask import Blueprint,jsonify,render_template,request,redirect
from services.IngredientServices import IngredientServices

ingredients_bp = Blueprint("ingrediates",__name__)


@ingredients_bp.route("/getallingredientes", methods = ["GET"])
def get_all_ingredients():
    ingredients = IngredientServices.get_meal_ingredients()
    return render_template("" , ingredients)

@ingredients_bp.route("/<int:id>/addingredient" , methods = ["POST"])
def add_ingrediant(meal_id):
    ingredients_details = request.form

    name = ingredients_details("Name")
    quantity =ingredients_details("Quantity")
    units = ingredients_details("Units")

    if not name or not quantity or not units:
        return redirect("")
    

    IngredientServices.add_ingredient_to_meal(meal_id,name,quantity,units)
    return render_template()

@ingredients_bp.route("/<int:id>/deleteingredient" , methods = ["POST"])
def delete_ingrediant(id):
    is_deleted = IngredientServices.delete_ingredient(id)

    if is_deleted is True:
        return redirect()

    if is_deleted is False:
        return redirect()
    
    return render_template("")

@ingredients_bp.route("/<int:id>/editingredient" , methods = ["POST"])
def edit_ingredient(ingredient_id):
    ingredients = IngredientServices.get_ingredient(id)
    if ingredients  is None:
        return redirect()
    
    if request.method == "POST":
        ingredients_details = request.form
        name = ingredients_details("Name")
        quantity =ingredients_details("Quantity")
        units = ingredients_details("Units")

        if not name or not quantity or not units:
         return redirect("")
        
        IngredientServices.edit_ingredient(ingredient_id,name,quantity,units)
        return redirect("")
    
    return render_template("" , ingredients = ingredients)



