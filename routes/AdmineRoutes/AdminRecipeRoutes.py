from services.RecipeServices import RecipeServices
from flask import Blueprint,jsonify,render_template,request,redirect
from routes.AuthRoute import login_required


admin_recipe_bp = Blueprint("adminrecipe",__name__)
@admin_recipe_bp.route("/manage", methods=["GET"])
@login_required
def manage_recipes():
    from services.MealSerivices import MealServices

    meals = MealServices.get_all_meals()

    meal_list = [
        {
            "meal_id": meal["id"],
             "meal_name": meal["name"]
        }
        for meal in meals
        ]
    return render_template(
        "manage_recipe.html",
        meal_list=meal_list
    )


@admin_recipe_bp.route("/<int:meal_id>/addrecipe" , methods=["POST"])
@login_required
def add_recipe (meal_id):
    recipe_details = request.form

    meal__id = meal_id
    step_number = recipe_details.get("StepNumber")
    instruction = recipe_details.get("Instruction")

    if meal__id is None or step_number is None or instruction is None:
        return jsonify({
            "success": False,
            "message":  "empty field ...... input required",
            }), 400

    result = RecipeServices.add_step(meal__id , step_number,instruction)

    if result is  None:
        return jsonify({
            "success": False,
            "message":  "meal not found",
            }), 404
    
    return jsonify({
            "success": True,
            "message":  "Step added successfully",
            "step" : {
                "id" : result.RecipeId,
                "step_no": result.StepNumber,
                "description" : result.Instruction
                }
            }), 200
        

@admin_recipe_bp.route("/<int:step_id>/editrecipe" , methods=["POST"])
@login_required
# @login_required
def edit_recipe(step_id):
    recipe = RecipeServices.get_step_by_id(step_id)

    if recipe is None:
        return jsonify({
            "success": False,
            "message":  "Step not found",
            }), 404


  
         
    recipe_details = request.form
    step_number = recipe_details.get("StepNumber")
    instruction = recipe_details.get("Instruction")

    if step_number is None or instruction is None:
        return jsonify({
        "success": False,
        "message":  "empty field ...... input required",
        }), 400
         
    result = RecipeServices.edit_step(step_id, step_number,instruction)

    if result is False:
        return jsonify({
                "success": False,
                "message":  "step not found",
                }), 404
         
    return jsonify({
            "success": True,
            "message":  "Step added successfully",
            "step" : {
                "id" : result.RecipeId,
                "step_no": result.StepNumber,
                "description" : result.Instruction
                }
            }), 200
    
@admin_recipe_bp.route("/<int:meal_id>/getmealrecipe",methods = ["GET"])
@login_required
def meal_recipe(meal_id):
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

@admin_recipe_bp.route("/<int:recipe_id>/deleterecipe",methods = ["DELETE"])
@login_required
def delelte_recipe(recipe_id):
    is_deleted = RecipeServices.delete_step(recipe_id)

    if is_deleted is False:
        return jsonify({
                "success": False,
                "message":  "failed to delete step ",
                }), 404
    
    return jsonify({
            "success": True,
            "message":  "Step deleted successfully",
            }), 200

@admin_recipe_bp.route("/getallmealsrecipes", methods = ["GET"])
@login_required
def get_all_recipes():
    from services.MealSerivices import MealServices

    recipes = MealServices.all_meal_details()

    if not recipes:
        return jsonify(
            {
                "success": False,
                "message" : "Recipes not founds ",
            }, 400
        )
    

    return jsonify(
            {
                "success": True,
                "message" : "Recipes  founds ",
                "recipes" : recipes
            }, 400
        )
    
