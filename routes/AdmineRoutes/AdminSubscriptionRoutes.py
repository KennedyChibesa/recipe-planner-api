from flask import Blueprint,jsonify,request,render_template,redirect
from services.SubscriptionServices import SubscriptionServices
from services.MealPlanServices import MealPlanServices
from routes.AuthRoute import login_required

admin_subscription_bp = Blueprint("adminsubscription",__name__)

@admin_subscription_bp.route("/manage-users-subscriptions")
@login_required
def manage_users_subscriptions():
    return render_template("manage_users_subscription.html")

@admin_subscription_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("Dashboard.html")


@admin_subscription_bp.route("/recent" , methods=["GET"])
@login_required
def recent_activity():
    from services.MealSerivices import MealServices
    subscribers = SubscriptionServices.view_all_subscribers()
    meal_plans = MealPlanServices.get_all_meal_plans()
    total_meals = len(MealServices.get_all_meals())
    total_users = len(subscribers)

    if not subscribers:
        return jsonify({
            "success": False,
            "message": "No subscribers found"
        }), 404

    if not meal_plans:
        return jsonify({
            "success": False,
            "message": "No meal plans found"
        }), 404

    plan_result = []
    recent_activity_result = []

    for subscriber in subscribers:
         
         if subscriber["status"] == "Active":
              action = "Subscribed"
              recent_activity_result.append({
              "id": subscriber["id"],
              "userName": subscriber["name"],
              "action": action,
              "date": subscriber["subscriptionDate"]
         })

    for plan in meal_plans:
        plan_result.append({
            "id": plan.Id,
            "name": plan.Name,
            "duration" : "Weekly"
        })

    return jsonify({
        "success": True,
        "message": "Subscribers found",
        "recentActivity": recent_activity_result,
        "mealPlans": plan_result,
        "totalMeals": total_meals,
        "totalUsers": total_users
    }), 200
@admin_subscription_bp.route("/<int:user_id>/deactivateaccount", methods = ['POST'])
@login_required
def deactivate_subscription(user_id):
       is_deactivated = SubscriptionServices.deactivate_account(user_id)

       if not is_deactivated:
              return jsonify({
                    "success": False,
                     "message":  "user not found",
              }),404
       
       return jsonify({
            "success": True,
            "message":  "Account deactivated ",
            }), 200

@admin_subscription_bp.route("/<int:user_id>/activateaccount", methods = ['POST'])
@login_required
def activate_subscription(user_id):
       is_activated = SubscriptionServices.activate_account(user_id)

       if not is_activated:
              return jsonify({
                    "success": False,
                     "message":  "user not found",
              }),404
       
       return jsonify({
            "success": True,
            "message":  "Account activated ",
            }), 200
       
@admin_subscription_bp.route("/getallsubscribers", methods=["GET"])
@login_required
def get_all_subscribers_and_mealplans():
    meal_plans = MealPlanServices.get_all_meal_plans()
    subscribers = SubscriptionServices.view_all_subscribers()

    if not subscribers:
        return jsonify({
            "success": False,
            "message": "No subscribers found"
        }), 404

    if not meal_plans:
        return jsonify({
            "success": False,
            "message": "No meal plans found"
        }), 404

    plan_result = []

    for plan in meal_plans:
        plan_result.append({
            "id": plan.Id,
            "name": plan.Name
        })

    return jsonify({
        "success": True,
        "message": "Subscribers found",
        "subscribers": subscribers,
        "meal_plans": plan_result
    }), 200


@admin_subscription_bp.route("/<int:id>/deletesubscription",methods = ['POST'])
# @login_required
def delete_subscription(id):
     deleted = SubscriptionServices.delete_subscription(id)

     if not deleted:
            return jsonify({
                "success": False,
                "message":  "failed to delete subscriber ",
                }), 404
     
     return jsonify({
            "success": True,
            "message":  "Subscriber deleted successfully",
            }), 200
