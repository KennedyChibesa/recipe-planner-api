from flask import render_template,Blueprint,redirect,request
from services.PlanMealServices import PlanMealServices

plan_meal_bp = Blueprint("plan_meal" , __name__)

@plan_meal_bp.route("/getallplanmeal", methods=["GET"])
def get_all_plan_meal():
    plan_meal = PlanMealServices.get_all_plan_meal()

    return render_template("", plan_meal=plan_meal)

@plan_meal_bp.route("/<int:plan_meal_id>/deleteplanmeal", methods=["DELETE"])
def delete_plan_meal (plan_meal_id):
    is_deleted = PlanMealServices.delete_plan_meal(plan_meal_id)

    if is_deleted is False :
        return redirect("")
    
    return render_template("")