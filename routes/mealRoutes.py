from flask import Blueprint, jsonify,render_template,request,redirect
from services.MealSerivices import MealServices
from routes.AuthRoute import login_required
from werkzeug.utils import secure_filename
import os

UPLOAD_FOLDER = "static/images/meals"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

meals_bp = Blueprint("meals", __name__)

#tested

@meals_bp.route("/gettotalmeals")
def get_total_meals():
    total_meals = MealServices.total_meals()
    return jsonify({"total":total_meals})


@meals_bp.route("/getallmeals",methods=["GET"])
def get_all_meals():
    meals = MealServices.get_all_meals()

    if meals :
       return render_template("recipepublic.html",meals = meals , meal_count =  len(meals))
        
    
    return render_template("home.html")

@meals_bp.route("/<int:meal_id>/mealdetails", methods = {"GET"})
def meal_details (meal_id):
    meal_details = MealServices.meal_details(meal_id)

    if meal_details is None:
        return {"message":"Meal not found"}

    if meal_details:
        return render_template ("recipedetails.html" , meal_details=meal_details)
    

@meals_bp.route("/<int:dietary_type>/filterbydietarytype",methods = ["GET"])
def filter_by_dietary_type(dietary_type):
    meals = MealServices.filter_by_dietary_type(dietary_type)    
    return render_template("recipepublic.html",meals = meals, meal_count = len(meals))



    

    
    