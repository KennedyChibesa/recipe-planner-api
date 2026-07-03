from services.MealPlanServices import MealPlanServices
from flask import render_template,redirect, Blueprint,request

meal_plan_bp = Blueprint("mealPlan" , __name__)

@meal_plan_bp.route("/getallmealplan" , methods=["GET"])
def get_all_meal_plan():
    meal_plans = MealPlanServices.get_all_meal_plans()

    return render_template("",meal_plans=meal_plans)

@meal_plan_bp.route("/<int:meal_plan_id>/getallmealplan" , methods=["GET"])
def get_meal_plan_by_id(meal_plan_id):
    meal_plans = MealPlanServices.get_all_meal_plans()

    return render_template("",meal_plans=meal_plans)

@meal_plan_bp.route("/addmealplan", methods=["POST"])
def add_meal_plan():
    name = request.form.get("Name")
    description = request.form.get("Description")
    if name is None or description is None:
        return redirect("")
    
    meal_plan = MealPlanServices.add_meal_plan(name,description)

    if meal_plan :
        return render_template("")
    
@meal_plan_bp.route("/<int:meal_plan_id>/deletemealplan", methods = ["POST"])
def delete_meal_plan(meal_plan_id):
    result = MealPlanServices.delete_meal_plan(meal_plan_id)

    if result == "NOT_FOUND":
     return render_template("",
        message="Meal plan not found."
    )

    if result == "HAS_SUBSCRIBERS":
        return render_template("", message="Cannot delete meal plan because it has subscribers."
        )
        
    
    return render_template()


@meal_plan_bp.route("<int:meal_plan_id>/editmealplan" , methods = ["POST","GET"])
def edit_meal_plan(meal_plan_id):
    meal_plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)
    if request.method == "Post":
        name = request.form.get("Name")
        description = request.form.get("Descrition")

        result = MealPlanServices.edit_meal_plan(meal_plan,name , description)

        if result is False:
            return redirect("")
        
        return render_template("")
    

    return render_template("",meal_plan = meal_plan)