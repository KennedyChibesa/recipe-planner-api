from services.MealPlanServices import MealPlanServices
from services.PlanMealServices import PlanMealServices
from flask import render_template,redirect, Blueprint,request,jsonify
from routes.AuthRoute import login_required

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

@meal_plan_bp.route("/getallmealplan",methods =["Get"])
def get_all_meal_plan():
    meal_plans = MealPlanServices.get_all_meal_plans()
    if not meal_plans:
        return jsonify({"message" : "list empty"})

    return  render_template("Meal Plans.html",meal_plans = meal_plans)

@meal_plan_bp.route("/<int:meal_plan_id>/getmealplanbyidwithschedule" , methods=["GET"])
def get_meal_plan_by_id_withschedule(meal_plan_id):
    meal_plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_id)

    return render_template("Meal Plan Details.html",plan = meal_plan)
