from services.RecipeServices import RecipeServices
from flask import Blueprint,jsonify,render_template,request,redirect
from routes.AuthRoute import login_required


recipe_bp = Blueprint("recipe",__name__)




@recipe_bp.route("/<int:meal_id>/addrecipe" , methods=["POST"])
# @login_required
def add_recipe (meal_id):
    recipe_details = request.form

    meal__id = meal_id
    step_number = recipe_details.get("StepNumber")
    instruction = recipe_details.get("Instructions")

    if meal__id is None or step_number is None or instruction is None:
        return jsonify([{"message " : "empty field ...... input required"}])


    result = RecipeServices.add_step(meal__id , step_number,instruction)

    if result is  None:
        return jsonify([{"message" : "meal not found"}])
    
    return jsonify([{
        "RecipeId" : result.RecipeId,
        "MealId" : result.MealId,
        "StepNumber": result.StepNumber,
        "Instruction" : result.Instruction
    }
    ])

@recipe_bp.route("/<int:step_id>/editrecipe" , methods=["POST" ,"GET"])
# @login_required
def edit_recipe(step_id):
    recipe = RecipeServices.get_step_by_id(step_id)

    if recipe is None:
        return jsonify([{"message ":"recipe not found"}])


    if request.method == "POST":
         
         recipe_details = request.form
         step_number = recipe_details.get("StepNumber")
         instruction = recipe_details.get("Instructions")

         if step_number is None or instruction is None:
             return jsonify([{"message ":"empty field inputed ........ all input fields must contain data"}])
         
         result = RecipeServices.edit_step(step_id, step_number,instruction)

         if result is False:
             return jsonify([{"message ":"step not found"}])
         
         return jsonify([{
            "RecipeId" : result.RecipeId,
            "MealId" : result.MealId,
            "StepNumber": result.StepNumber,
            "Instruction" : result.Instruction
            }
            ])
    
@recipe_bp.route("/<int:meal_id>/getmealrecipes",methods = ["GET"])
def get_all_recipe(meal_id):
    recipes = RecipeServices.get_all_steps(meal_id)

    if recipes is None:
        return jsonify([{"message " : "meal not found"}])
    
    if recipes :
         return jsonify([{
        "RecipeId" : recipe.RecipeId,
        "MealId" : recipe.MealId,
        "StepNumber": recipe.StepNumber,
        "Instruction" : recipe.Instruction
    }for recipe in recipes
    ])

    return jsonify([{"message " : "No recipe found"}])

@recipe_bp.route("/<int:recipe_id>/deleterecipe",methods = ["DELETE"])
# @login_required
def delelte_recipe(recipe_id):
    is_deleted = RecipeServices.delete_step(recipe_id)

    if is_deleted is False:
        return jsonify([{"message":"delete failed"}])
    
    return jsonify([{"message": "delete successful"}])

