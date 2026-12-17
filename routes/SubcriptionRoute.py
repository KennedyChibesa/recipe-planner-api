from flask import Blueprint,render_template,request
from services.SubscriptionServices import SubscriptionServices
from services.MealPlanServices import MealPlanServices

subscription_bp = Blueprint("subscription",__name__)


def subscribe_form(error=None, status=200):
    plans = MealPlanServices.get_all_meal_plans()
    return render_template('Subscribe.html',plans = plans,error = error), status


@subscription_bp.route("/subscribeToPlan" , methods = ['GET','POST'])
def subscribe_to_plan():
    if request.method == 'GET':
        return subscribe_form()

    username = request.form.get("Username", "").strip()
    phone_number = request.form.get("Phonenumber", "").strip()
    meal_plan_id = request.form.get("Mealplanid", "")

    if not username or not phone_number or not meal_plan_id.isdigit():
        return subscribe_form("Please fill in every field.", 400)

    meal_plan = MealPlanServices.get_meal_plan_by_id(int(meal_plan_id))

    if meal_plan is None:
        return subscribe_form("That meal plan doesn't exist any more. Please choose another.", 404)

    SubscriptionServices.subscribe_to_meal_plan(username , phone_number,meal_plan.Id)
    return render_template('subscribesuccess.html',username=username,phone_number=phone_number,meal_plan=meal_plan)
