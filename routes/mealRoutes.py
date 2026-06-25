from flask import Blueprint, jsonify,render_template,request,redirect
from services.MealSerivices import MealServices

meals_bp = Blueprint("meals", __name__)

@meals_bp.route("/getallmeals", methods=["GET"])
def get_all():
    meals= MealServices.get_all_meals()
    return render_template("",meals = meals )
   
@meals_bp.route("/<int:id>/deletemeal", methods=["DELETE"])
def delete_meal(id):
    deleted = MealServices.delete_meal(id)

    if deleted is True:
        return render_template("")
    
    if deleted is False:
        return render_template()
    
    
    return render_template("", meal_plan = deleted ) 

@meals_bp.route("/<int:id>/editmeal" , methods=['GET','POST'])
def edit_meal (id):
    meal = MealServices.get_meal_by_id(id)

    if meal is None:
        return redirect("")

    if request.method=='POST':
        updated_meal_details = request.form 
        name = updated_meal_details.get("name")
        dietaryType = updated_meal_details.get("dietarytype")

        if not name or not dietaryType:
            return render_template("")
        
        result = MealServices.edit_meal(id,name,dietaryType)

        if result is False:
            return render_template("")
        
        
        return redirect("")

    return render_template("", meal = meal)

@meals_bp.route("/createmeal", methonds=['POST'])
def create_meal():
    meal_details = request.form
    meal_name = meal_details.get("MealName")
    dietary_type = meal_details.get("DietaryType")

    if not meal_name or not dietary_type :
        return redirect("")
    
    MealServices.add_meal(meal_name,dietary_type)

    return render_template("")
    