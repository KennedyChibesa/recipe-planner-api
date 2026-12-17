from services.MealPlanServices import MealPlanServices
from flask import render_template, Blueprint,abort,jsonify

meal_plan_bp = Blueprint("mealPlan" , __name__)

@meal_plan_bp.route("/getallmealplanwithschedules" , methods=["GET"])
def get_all_meal_plan_with_schedule():
    plans = MealPlanServices.get_all_meal_plans_with_schedule()
    return jsonify([
        {
            "meal_plan": {
                "id": plan["meal_plan"]["id"],
                "name": plan["meal_plan"]["name"],
                "description": plan["meal_plan"]["description"],
                "created_at": plan["meal_plan"]["created_at"]
            },
            "schedule": [
                {
                    "day": item["day"],
                    "meal_id": item["meal_id"]
                }
                for item in plan["schedule"]
            ]
        }
        for plan in plans
    ])

@meal_plan_bp.route("/getallmealplan",methods =["GET"])
def get_all_meal_plan():
    meal_plans = MealPlanServices.get_all_meal_plans()
    return  render_template("Meal Plans.html",meal_plans = meal_plans)

@meal_plan_bp.route("/<int:meal_plan_id>/getmealplanbyidwithschedule" , methods=["GET"])
def get_meal_plan_by_id_withschedule(meal_plan_id):
    meal_plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_id)

    if meal_plan is None:
        abort(404)

    return render_template("Meal Plan Details.html",plan = meal_plan)
