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



@meals_bp.route("/getmealswithingrediante", methods=["GET"])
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
@meals_bp.route("/<int:id>/deletemeal", methods=["DELETE"])
def delete_meal(id):
    deleted = MealServices.delete_meal(id)

    if deleted["status"] == "NOT_FOUND":
        return jsonify({"message" : "meal not found"})
    
    if deleted["status"] == "IN_USE":
        return jsonify({"message": "meal in use ",
                         "meal_plans " : deleted["meal_plans"]})
    
    if deleted["status"] == "DELETED":
        return jsonify({"message" : "meal deleted successfully"})


@meals_bp.route("/<int:id>/editmeal" , methods=['GET','POST'])

def edit_meal (id):
    meal = MealServices.get_meal_by_id(id)

    if meal is None:
        return jsonify([{"message" : "meal not found"}])

    if request.method=='POST':
        updated_meal_details = request.form 
        name = updated_meal_details.get("MealName")
        dietaryType = updated_meal_details.get("DietaryType")

        if not name or not dietaryType:
             return jsonify([{"message" : "name or dietarytype missing "}])
 
        result = MealServices.edit_meal(id,name,dietaryType)

        if result is None:
            return jsonify([{"message" : "meal not found"}])

        return jsonify([
            {
                "id": meal.MealId,
                "name": meal.Name,
                "dietaryType": MealServices.dietary_type(meal.DietaryType)
            }
        ])
    
    return jsonify([
            {
                "id": meal.MealId,
                "name": meal.Name,
                "dietaryType": MealServices.dietary_type(meal.DietaryType)
            }
        ])
    


@meals_bp.route("/createmeal", methods=['POST'])
def create_meal():

    meal_details = request.form
    meal_name = meal_details.get("MealName")
    dietary_type = meal_details.get("DietaryType")
    file = request.files.get("image")

    if not meal_name or not dietary_type or not file:
        return jsonify({"message": "Missing required fields"})

    image_url = None

    if file and file.filename != "":
        filename = secure_filename(file.filename)

        path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(path)

        image_url = "/" + path.replace("\\", "/") 

    m = MealServices.add_meal(meal_name, dietary_type, image_url)

    return jsonify({
        "id": m.MealId,
        "name": m.Name,
        "dietaryType": m.DietaryType,
        "imageURL": m.ImageURL
    })

@meals_bp.route("/<int:meal_id>/editmealimage", methods=["POST"])
def edit_meal_image(meal_id):
    file = request.files.get("image")

    if not file or file.filename == "":
        return {"message": "No image uploaded"}

    meal = MealServices.get_meal_by_id(meal_id)
    if not meal:
        return {"message": "Meal does not exist"}

    filename = secure_filename(file.filename)
    path = os.path.join(UPLOAD_FOLDER, filename)

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file.save(path)

    image_url = f"/static/images/meals/{filename}"

    saved = MealServices.edit_meal_in_db(meal_id, image_url)

    if not saved:
        MealServices.delete_image_file(image_url)
        return {"message": "Error occurred while saving the file"}

    MealServices.delete_image_file(meal.ImageURL)

    return {"message": "saved", "imageURL": image_url}

    
    