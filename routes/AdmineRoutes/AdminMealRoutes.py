from flask import Blueprint, jsonify,render_template,request,redirect
from services.MealSerivices import MealServices
from routes.AuthRoute import login_required
from werkzeug.utils import secure_filename
import os

UPLOAD_FOLDER = "static/images/meals"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

admin_meals_bp = Blueprint("adminmeals", __name__)

@admin_meals_bp.route("/meals")
def meals_page():
    return render_template("manage_meals.html")

@admin_meals_bp.route("/gettotalmeals")
def get_total_meals():
    total_meals = MealServices.total_meals()
    return jsonify({"total":total_meals})


@admin_meals_bp.route("/getallmeals",methods=["GET"])
def get_all_meals():
    meals = MealServices.get_all_meals()

    if not meals :
        return jsonify({
                "success": False,
                "message":  "meal not found",
                }), 404
    
    result = []

    for meal in meals:
            result.append({
                    "id": meal["id"],
                    "name": meal["name"],
                    "image_url": meal["image_url"],
                    "dietary_type": meal["dietary_type"]
            })

    return jsonify({
            "success": True,
            "message":  "Meals retrieved successfully",
            "meals" : result
            }), 200
           
@admin_meals_bp.route("/<int:dietary_type>/filterbydietarytype",methods = ["GET"])
def filter_by_dietary_type(dietary_type):
    meals = MealServices.filter_by_dietary_type(dietary_type)    
    return render_template("recipepublic.html",meals = meals, meal_count = len(meals))


@admin_meals_bp.route("/getmealswithingrediante", methods=["GET"])
def get_meals_with_ingrediantes_and_steps():

    meals= MealServices.get_all_meals()
    return jsonify([
        {
            "id": m.MealId,
            "name": m.Name,
            "dietaryType": MealServices.dietary_type(m.DietaryType)
        }
        for m in meals
    ])
@admin_meals_bp.route("/<int:id>/deletemeal", methods=["DELETE"])
def delete_meal(id):
    deleted = MealServices.delete_meal(id)
    

    if deleted["status"] == "NOT_FOUND":
        return jsonify({
            "success": False,
            "message": "Meal not found"
        }), 404
    
    if deleted["status"] == "IN_USE":
        result = []

        for meal_plan in deleted["meal_plans"]:
            result.append({
                "name": meal_plan["name"]
            })
        return jsonify({
            "success": False,
            "message": "Can not delete meal because it is part of a meal plan",
            "meal_plans" : result
        }), 409
    
    return jsonify({
            "success": True,
            "message": "meal deleted successfully"
        }), 200


@admin_meals_bp.route("/<int:meal_id>/editmeal", methods=["POST"])
def edit_meal(meal_id):
    name = request.form.get("MealName")
    dietary_type = request.form.get("DietaryType")
    file = request.files.get("image")

    meal = MealServices.get_meal_by_id(meal_id)

    if not meal:
        return jsonify({
            "success": False,
            "message": "Meal not found"
        }), 404

    if not name or not dietary_type:
        return jsonify({
            "success": False,
            "message": "Meal name and dietary type are required"
        }), 400

    if not file or file.filename == "":
        return jsonify({
            "success": False,
            "message": "Image file is required"
        }), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({
            "success": False,
            "message": "Invalid image filename"
        }), 400

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(path)

    image_url = f"/static/images/meals/{filename}"

    dietarytype = MealServices.dietary_type_reverse(dietary_type)

    saved = MealServices.edit_meal(
        meal_id,
        name,
        dietarytype,
        image_url
    )

    if saved is None:
        MealServices.delete_image_file(image_url)

        return jsonify({
            "success": False,
            "message": "Failed to update meal"
        }), 500

    return jsonify({
        "success": True,
        "message": "Meal edited successfully",
        "meal":{
                    "id": meal.MealId,
                    "name": meal.Name,
                    "image_url": meal.ImageURL,
                    "dietary_type":MealServices.dietary_type(meal.DietaryType)
            }
    }), 200

@admin_meals_bp.route("/createmeal", methods=['POST'])
def create_meal():

    meal_details = request.form
    meal_name = meal_details.get("MealName")
    dietary_type = meal_details.get("DietaryType")
    file = request.files.get("image")

    if not meal_name or not dietary_type or not file:
        return jsonify({
        "success": False,
        "message": "missing field",
        
    }), 404

    image_url = None

    if file and file.filename != "":
        filename = secure_filename(file.filename)

        path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(path)

        image_url = "/" + path.replace("\\", "/") 

        dietarytype = MealServices.dietary_type_reverse(dietary_type)

        m = MealServices.add_meal(meal_name, dietarytype, image_url)

        return jsonify({
            "success": True,
            "message": "Meal added successfully",
            "meal":{
                    "id": m.MealId,
                    "name": m.Name,
                    "image_url": m.ImageURL,
                    "dietary_type":MealServices.dietary_type(m.DietaryType)
            }
        }), 200
    

    if not meal_name or not dietary_type or not file:
        return jsonify({
        "success": False,
        "message": "image field",
        
    }), 404

    
    