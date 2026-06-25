from services.RecipeServices import RecipeServices
from flask import Blueprint,jsonify,render_template,request,redirect


recipe_bp = Blueprint("recipe",__name__)




@recipe_bp.route("/int:meal_id/addrecipe" , method=["POST"])
def add_recipe (meal_id):
    recipe_details = request.form

    meal_id = meal_id
    step_number = recipe_details.get("StepNumber")
    instruction = recipe_details.get("Instructions")


    result = RecipeServices.add_step(meal_id , step_number,instruction)

    if result is not None:
        return redirect
    
    return render_template("")

@recipe_bp.route("/int:step_id/addrecipe" , method=["POST" ,"GET"])
def edit_recipe(step_id):
    recipe = RecipeServices.get_step_by_id(step_id)

    if recipe is None:
        return render_template("")


    if request.method == "POST":
         
         recipe_details = request.form
         step_number = recipe_details.get("StepNumber")
         instruction = recipe_details.get("Instructions")

         if step_number is None or instruction is None:
             return render_template("")
         
         result = RecipeServices.edit_step(step_id, step_number,instruction)

         if result is False:
             return render_template("")
         
         return render_template("")
    
    



    