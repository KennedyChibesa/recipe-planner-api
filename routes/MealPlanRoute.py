from services.MealPlanServices import MealPlanServices
from services.PlanMealServices import PlanMealServices
from flask import render_template,redirect, Blueprint,request

meal_plan_bp = Blueprint("mealPlan" , __name__)

@meal_plan_bp.route("/getallmealplan" , methods=["GET"])
def get_all_meal_plan():
    meal_plans = MealPlanServices.get_all_meal_plans()
    plan_meal = PlanMealServices.get_all_plan_meal()

    return render_template("",meal_plans=meal_plans,plan_meal = plan_meal)

@meal_plan_bp.route("/addmealplan", methods=["POST"])
def add_meal_plan():
    name = request.form.get("Name")
    description = request.form.get("Description")

    weekly_schedule = [request.form.get("Monday"),request.form.get("Tuesday"),request.form.get("Wednesday"),request.form.get("Thrusday"),request.form.get("Friday")]
    if name is None or description is None :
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