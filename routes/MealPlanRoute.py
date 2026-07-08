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

@meal_plan_bp.route("/<int:meal_plan_id>/getbyidmealplan" , methods=["GET"])
def get_meal_plan_by_id(meal_plan_id):
    meal_plans = MealPlanServices.get_all_meal_plans()

    return render_template("",meal_plans=meal_plans)

@meal_plan_bp.route("/<int:meal_plan_id>/getmealplanbyidwithschedule" , methods=["GET"])
def get_meal_plan_by_id_withschedule(meal_plan_id):
    meal_plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_id)

    return render_template("Meal Plan Details.html",plan = meal_plan)

@meal_plan_bp.route("/addmealplan", methods=["POST"])
# @login_required
def add_meal_plan():

    name = request.form.get("Name")
    description = request.form.get("Description")

    if name is None or description is None :
        return redirect("")
    
    meal_plan_created = MealPlanServices.add_meal_plan(name,description)

    if not meal_plan_created:
        return jsonify({"message": "Failed to create meal plan"})
    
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

    if saving_schedule["status"] == "MEAL_PLAN_NOT_FOUND":
            return jsonify ({"message" : "MEAL_PLAN_NOT_FOUND"})
            
    if saving_schedule["status"] == "MISSING_FIELD_OR_MEAL_FOUND":
            return jsonify({"message" : "MISSING_FIELD_OR_MEAL_FOUND"})
            
    if saving_schedule["status"] == "SCHEDULE_SAVED":        
       plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_created.Id)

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
         ])
    


   
    
@meal_plan_bp.route("/<int:meal_plan_id>/deletemealplan", methods = ["DELETE"])
# @login_required
def delete_meal_plan(meal_plan_id):
    result = MealPlanServices.delete_meal_plan(meal_plan_id)

    if result == "NOT_FOUND":
     return jsonify({"message" :"Meal plan not found."})

    if result == "HAS_SUBSCRIBERS":
        return jsonify ({"message":"Cannot delete meal plan because it has subscribers."})
        
    
    return jsonify({"message" :"Meal plan DELETED."})


@meal_plan_bp.route("<int:meal_plan_id>/editmealplan" , methods = ["POST","GET"])
# @login_required
def edit_meal_plan(meal_plan_id):
    plan = MealPlanServices.get_meal_plan_with_schedule(meal_plan_id)

    if request.method == "POST":
        name = request.form.get("Name")
        description = request.form.get("Description")

    
        weekly_schedule = {}

        i = 0
        while True:
            day = request.form.get(f"day[{i}]")
            meal_id = request.form.get(f"meal_id[{i}]")

            if not day or not meal_id:
                break

            weekly_schedule[day] = int(meal_id)
            i += 1

        result = MealPlanServices.edit_meal_plan(meal_plan_id,name , description, weekly_schedule)

        if result["status"] == "MEAL_NOT_FOUND":
            return jsonify({"message" : "MEAL_PLAN_NOT_FOUND"})
        
        if result["status"] == "MEAL_PLAN_NOT_FOUND":
            return jsonify ({"message" : "MEAL_PLAN_NOT_FOUND"})
        
        if result["status"] == "MISSING_FIELD_OR_MEAL_FOUND":
            return jsonify({"message" : "MISSING_FIELD_OR_MEAL_FOUND"})
        
        if result["status"] == "SCHEDULE_SAVED":
            return jsonify({"message" : "SCHEDULE_SAVED"})
            
    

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
         ])