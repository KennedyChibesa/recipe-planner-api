from flask import Blueprint, current_app,jsonify,render_template,request
from services.MealSerivices import MealServices
from routes.AuthRoute import login_required
from werkzeug.utils import secure_filename
import os
import uuid

UPLOAD_FOLDER = "static/images/meals"
ALLOWED_IMAGES = {".jpg", ".jpeg", ".png", ".webp"}

admin_meals_bp = Blueprint("adminmeals", __name__)


def save_image(file):
    """Save an uploaded image and return its URL, or None if it isn't an allowed type."""
    filename = secure_filename(file.filename)

    if os.path.splitext(filename)[1].lower() not in ALLOWED_IMAGES:
        return None

    # a unique prefix stops two meals from overwriting each other's image
    filename = f"{uuid.uuid4().hex}_{filename}"
    folder = os.path.join(current_app.root_path, UPLOAD_FOLDER)
    os.makedirs(folder, exist_ok=True)
    file.save(os.path.join(folder, filename))

    return f"/{UPLOAD_FOLDER}/{filename}"


def meal_to_dict(meal):
    return {
        "id": meal.MealId,
        "name": meal.Name,
        "image_url": meal.ImageURL,
        "dietary_type": MealServices.dietary_type(meal.DietaryType)
    }


@admin_meals_bp.route("/meals")
@login_required
def meals_page():
    return render_template("manage_meals.html")
@admin_meals_bp.route("/getallmeals",methods=["GET"])
@login_required
def get_all_meals():
    meals = MealServices.get_all_meals()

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
           
@admin_meals_bp.route("/<int:id>/deletemeal", methods=["DELETE"])
@login_required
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
    
    if deleted["status"] != "DELETED":
        return jsonify({
            "success": False,
            "message": "Could not delete the meal"
        }), 500

    return jsonify({
            "success": True,
            "message": "meal deleted successfully"
        }), 200


@admin_meals_bp.route("/<int:meal_id>/editmeal", methods=["POST"])
@login_required
def edit_meal(meal_id):
    name = request.form.get("MealName")
    dietary_type = MealServices.dietary_type_reverse(request.form.get("DietaryType"))
    file = request.files.get("image")

    meal = MealServices.get_meal_by_id(meal_id)

    if not meal:
        return jsonify({
            "success": False,
            "message": "Meal not found"
        }), 404

    if not name or dietary_type is None:
        return jsonify({
            "success": False,
            "message": "Meal name and dietary type are required"
        }), 400

    # A new image is optional when editing: without one the meal keeps its image
    old_image_url = meal.ImageURL
    image_url = old_image_url

    if file and file.filename:
        image_url = save_image(file)

        if image_url is None:
            return jsonify({
                "success": False,
                "message": "The image must be a jpg, png or webp file"
            }), 400

    meal = MealServices.edit_meal(meal_id, name, dietary_type, image_url)

    if image_url != old_image_url:
        MealServices.delete_image_file(old_image_url)

    return jsonify({
        "success": True,
        "message": "Meal edited successfully",
        "meal": meal_to_dict(meal)
    }), 200


@admin_meals_bp.route("/createmeal", methods=["POST"])
@login_required
def create_meal():
    name = request.form.get("MealName")
    dietary_type = MealServices.dietary_type_reverse(request.form.get("DietaryType"))
    file = request.files.get("image")

    if not name or dietary_type is None or not file or not file.filename:
        return jsonify({
            "success": False,
            "message": "Name, dietary type and image are required"
        }), 400

    image_url = save_image(file)

    if image_url is None:
        return jsonify({
            "success": False,
            "message": "The image must be a jpg, png or webp file"
        }), 400

    meal = MealServices.add_meal(name, dietary_type, image_url)

    return jsonify({
        "success": True,
        "message": "Meal added successfully",
        "meal": meal_to_dict(meal)
    }), 201
