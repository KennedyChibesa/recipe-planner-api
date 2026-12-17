
from services.MealPlanServices import MealPlanServices
from services.PlanMealServices import PlanMealServices
from flask import render_template, Blueprint,request,jsonify
from routes.AuthRoute import login_required

admin_meal_plan_bp = Blueprint("adminmealplan" , __name__)


@admin_meal_plan_bp.route("/mealplanpage")
@login_required
def meal_plan_page():
    return render_template("manage_mealplans.html")

@admin_meal_plan_bp.route("/getallmealplanwithschedules" , methods=["GET"])
@login_required
def get_all_meal_plan_with_schedule():
    from services.MealSerivices import MealServices
    plans = MealPlanServices.get_all_meal_plans_with_schedule()
    meals = MealServices.get_all_meals()

    meal_result = []
    meal_plans_result = []

    for meal in meals:
            meal_result.append({
                    "id": meal["id"],
                    "name": meal["name"],
                    "dietary_type": meal["dietary_type"],
            })

    for plan in plans:
        meal_plans_result.append(
                {"id": plan["meal_plan"]["id"],
                "name": plan["meal_plan"]["name"],
                "description": plan["meal_plan"]["description"],
                "schedule": [
                    {
                        "day": item["day"],
                        "meal_id": item["meal_id"]
                    }
                    for item in plan["schedule"]
                ]})
        
    return jsonify({
                "success": True,
                "message":  "MealPlans and Meals  found",
                "meal_plans" : meal_plans_result,
                "meals" : meal_result
                }), 200

@admin_meal_plan_bp.route("/getallmealplan",methods =["GET"])
@login_required
def get_all_meal_plan():
    meal_plans = MealPlanServices.get_all_meal_plans()
    if not meal_plans:
        return jsonify({
                "success": False,
                "message":  "MealPlans not found",
                }), 404
    
    result = []

    for plan in meal_plans:
            result.append({
                "meal_plan": {
                    "id": plan.Id,
                    "name": plan.Name,
                }
            })    
    return jsonify({
            "success": True,
            "message":  "Meal plan retrieved successfully",
            "meal_plans" : result
            }), 200

@admin_meal_plan_bp.route("/addmealplan", methods=["POST"])
@login_required
def add_meal_plan():
    name = request.form.get("Name")
    description = request.form.get("Description")
    if not name or not description:
         return jsonify({
            "success": False,
            "message":  "Name and description are required",
            }), 400
    meal_plan_created = MealPlanServices.add_meal_plan(name,description)
    if not meal_plan_created:
         return jsonify({
            "success": False,
            "message":  "Failed to create meal plan",
            }), 400
    weekly_schedule = {}
    i = 0
    while True:
       day = request.form.get(f"day[{i}]")
       meal_id = request.form.get(f"meal_id[{i}]")
       if not day or not meal_id:
          break
       weekly_schedule[day] = int(meal_id)
       i+= 1
    saving_schedule = PlanMealServices.save_full_week(meal_plan_created.Id,weekly_schedule)
    if saving_schedule["status"] != "MEAL_PLAN_UPDATED":
            # don't leave an empty plan behind when its schedule is invalid
            MealPlanServices.delete_meal_plan(meal_plan_created.Id)
    if saving_schedule["status"] == "MEAL_PLAN_NOT_FOUND":
            return jsonify({
            "success": False,
            "message":  "Meal plan not found",
            }), 404
    if saving_schedule["status"] == "MISSING_DAY":
                return jsonify({
                    "success": False,
                    "message": "Some days are missing"
                }), 400
    if saving_schedule["status"] == "MEAL_NOT_FOUND":
            return jsonify({
            "success": False,
            "message":  "Meal not found",
            }), 400
    if saving_schedule["status"] == "MEAL_PLAN_UPDATED":        
       plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_created.Id)
       return jsonify({
            "success": True,
            "message":  "Meal plan updated successfully",
            "meal_plan" :{
                    "id": plan["meal_plan"]["id"],
                    "name": plan["meal_plan"]["name"],
                    "description": plan["meal_plan"]["description"],
                    "schedule": [
                        {
                            "day": item["day"],
                            "meal_id": item["meal_id"]
                        }
                        for item in plan["schedule"]
                    ]
                }
            }), 200
    return jsonify({
                "success": False,
                "message": "Something went wrong while updating meal plan"
            }), 500
        


   
    
@admin_meal_plan_bp.route("/<int:meal_plan_id>/deletemealplan", methods = ["DELETE"])
@login_required
def delete_meal_plan(meal_plan_id):
    result = MealPlanServices.delete_meal_plan(meal_plan_id)

    if result["status"] == "NOT_FOUND":
        return jsonify({
                "success": False,
                "message": "Meal plan not found"
            }), 404

    if result["status"] == "HAS_SUBSCRIBERS":
        return jsonify({
                "success": False,
                "message": "Cannot delete meal plan because it has subscribers."
            }), 409

    if result["status"] == "Meal_Plan_Deletes":
        return jsonify({
                "success": True,
                "message": "Meal plan deleted successfully"
            }), 200

    return jsonify({
                "success": False,
                "message": "Something went wrong"
            }), 500


@admin_meal_plan_bp.route("/<int:meal_plan_id>/editmealplan" , methods = ["POST"])
@login_required
def edit_meal_plan(meal_plan_id):
        name = request.form.get("Name")
        description = request.form.get("Description")
        if not name or not description:
            return jsonify({
                "success": False,
                "message": "Name and description are required"
            }), 400
        weekly_schedule = {}
        i = 0
        while True:
            day = request.form.get(f"day[{i}]")
            meal_id = request.form.get(f"meal_id[{i}]")
            if not day or not meal_id:
                break
            weekly_schedule[day] = int(meal_id)
            i += 1
        result = MealPlanServices.edit_meal_plan(meal_plan_id,name,description, weekly_schedule)
        if result["status"] == "MEAL_PLAN_NOT_FOUND":
            return jsonify({
                "success": False,
                "message": "Meal plan not found"
            }), 404
        if result["status"] == "MEAL_NOT_FOUND":
            return jsonify({
                "success": False,
                "message": "Meal not found"
            }), 404
        if result["status"] == "MISSING_DAY":
            return jsonify({
                "success": False,
                "message": "Some days are missing"
            }), 400
        if result["status"] == "MEAL_PLAN_UPDATED":
            # get UPDATED data
            plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_id)
            return jsonify({
                "success": True,
                "message": "Meal plan updated successfully",
                "meal_plan": {
                    "id": plan["meal_plan"]["id"],
                    "name": plan["meal_plan"]["name"],
                    "description": plan["meal_plan"]["description"],
                    "schedule": [
                        {
                            "day": item["day"],
                            "meal_id": item["meal_id"]
                        }
                        for item in plan["schedule"]
                    ]
                }
            }), 200
        return jsonify({
                "success": False,
                "message": "Something went wrong while updating meal plan"
            }), 500