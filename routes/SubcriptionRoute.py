from flask import Blueprint,jsonify,request,render_template,redirect
from services.SubscriptionServices import SubscriptionServices
from services.MealPlanServices import MealPlanServices
from routes.AuthRoute import login_required

subscription_bp = Blueprint("subscription",__name__)

@subscription_bp.route("/subscribeToPlan" , methods = ['GET','POST'])
def subscribe_to_plan():
    from services.MealPlanServices import MealPlanServices

    if request.method == 'GET':
        plans = MealPlanServices.get_all_meal_plans()
        return render_template('Subscribe.html',plans = plans)
    if request.method == 'POST':
        subscriber = request.form
   
        username = subscriber.get("Username")
        phone_number = subscriber.get("Phonenumber")
        meal_plan_id = subscriber.get("Mealplanid")
        if not username or not phone_number or not meal_plan_id:
            return jsonify({"error": "Missing required fields"}), 400 
        
        meal_plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)
        
        meal_plan_id = int(meal_plan_id)


        subscription =SubscriptionServices.subscribe_to_meal_plan(username , phone_number,meal_plan_id)

        if not subscription:
            return render_template("");
        return render_template('subscribesuccess.html',username=username,meal_plan=meal_plan)
    

