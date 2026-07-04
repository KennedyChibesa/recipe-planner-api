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


        SubscriptionServices.subscribe_to_meal_plan(username , phone_number,meal_plan_id)
        return render_template('subscribesuccess.html',username=username,meal_plan=meal_plan)
    
@subscription_bp.route("/getallsubscribers", methods = ['GET'])
@login_required
def get_all_subscribers():
        subscribers = SubscriptionServices.view_all_subscribers()
        stats = SubscriptionServices.subscription_information()
        return render_template("", subscribers = subscribers,stats = stats )

@subscription_bp.route("/<int:id>/getsubscriber",methods = ['POST'])
@login_required
def get_subsriber(id):
     subscriber = SubscriptionServices.get_subscriber_by_id(id)
     return render_template("", subscriber = subscriber)

@subscription_bp.route("/<int:id>/deletesubscription",methods = ['POST'])
@login_required
def delete_subscription(id):
     deleted = SubscriptionServices.delete_subscription(id)
     return render_template("")

