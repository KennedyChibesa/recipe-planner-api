from models.Meal import Meal
from extensions import db
from datetime import datetime
from flask import current_app
import os





class MealServices:
    @staticmethod
    def total_meals ():
        meals = MealServices.get_all_meals()
        
        return len(meals) 
    
    @staticmethod
    def get_meal_by_id(id):
        return Meal.query.get(id)
    
    @staticmethod
    def get_all_meals():
        meals = Meal.query.all()
        return MealServices.convert_to_dict(meals)

        
    @staticmethod 
    def filter_by_dietary_type(dietary_type):
        meals = Meal.query.filter_by(DietaryType = dietary_type).all()
        return MealServices.convert_to_dict(meals)
    
    @staticmethod
    def add_meal(name , dietary_type,image_url):
        meal = Meal(
            Name = name,
            DietaryType  = dietary_type,
            ImageURL = image_url,
            CreatedAt = datetime.utcnow(),
        )

        db.session.add(meal)
        db.session.commit()

        return meal
    
    @staticmethod
    def meal_details(meal_id):
        from services.IngredientServices import IngredientServices
        from services.RecipeServices import RecipeServices

        meal = MealServices.get_meal_by_id(meal_id)
        if not meal:
            return None

        ingredients = IngredientServices.get_meal_ingredients(meal_id)
        recipes = RecipeServices.get_all_steps(meal_id)

        return {
            "meal_name": meal.Name,
            "image_url": meal.ImageURL,
            "meal_dietary_type": MealServices.dietary_type(meal.DietaryType),
            "steps": [
                {
                    "recipe_id": recipe.RecipeId,
                    "step_no": recipe.StepNumber,
                    "instruction":recipe.Instruction
                }for recipe in recipes
            ],
            "ingredients": [
                {
                    "id": ingredient.IngredientId,
                    "name": ingredient.Name,
                    "quantity":ingredient.Quantity,
                    "units": ingredient.Units
                }
                for ingredient in ingredients
                ]
        }
    
    @staticmethod
    def all_meal_details():
        from services.IngredientServices import IngredientServices
        from services.RecipeServices import RecipeServices

        meals = Meal.query.all()
        result = []

        for meal in meals:
            ingredients = IngredientServices.get_meal_ingredients(meal.MealId)
            recipes = RecipeServices.get_all_steps(meal.MealId)

            result.append({
                "meal_id":meal.MealId,
                "meal_name": meal.Name,
                "ingredients": [
                    {
                        "id": ingredient.IngredientId,
                        "name": ingredient.Name,
                        "quantity": ingredient.Quantity,
                        "unit": ingredient.Units
                    }
                    for ingredient in ingredients
                ],
                "steps": [
                        {
                            "id": recipe.RecipeId,
                            "step_no": recipe.StepNumber,
                            "description": recipe.Instruction
                        }
                        for recipe in recipes
                    ]
            })

        return result

    @staticmethod
    def convert_to_dict(meals):
        result = []

        for meal in meals:
            result.append({
                    "id": meal.MealId,
                    "name": meal.Name,
                    "image_url": meal.ImageURL,
                    "dietary_type": MealServices.dietary_type(meal.DietaryType),
                    "created_at": meal.CreatedAt,
                    "ingredient_count": len(meal.ingredients),
                     "step_count": len(meal.recipes)
            })

        return result


    @staticmethod 
    def edit_meal (meal_id , name , dietary_type ,image_url ):
        meal = MealServices.get_meal_by_id(meal_id)

        if meal is None :
            return None
        
        meal.Name = name 
        meal.DietaryType = dietary_type
        meal.ImageURL = image_url

        db.session.commit()

        return meal
    

    @staticmethod
    def delete_meal(meal_id):
        from services.PlanMealServices import PlanMealServices

        meal = MealServices.get_meal_by_id(meal_id)

        if meal is None:
            return {
                "status": "NOT_FOUND"
            }

        meal_plans = PlanMealServices.get_meal_meal_plans(meal_id)

        if meal_plans:
            return {
                "status": "IN_USE",
                "meal_plans": meal_plans
            }

        try:
            image_url = meal.ImageURL

            db.session.delete(meal)
            db.session.commit()

            if image_url:
                MealServices.delete_image_file(image_url)

            return {
                "status": "DELETED"
            }

        except Exception as error:
            db.session.rollback()

            print("Delete meal error:", error)

            return {
                "status": "DELETE_FAILED"
            }

    @staticmethod 
    def dietary_type (dietary_type):
        if dietary_type == 0 :
            return "HighProtein"
        if dietary_type == 1 :
            return "Vegetarian"
        if dietary_type == 2 :
            return "Balanced"
        
    @staticmethod 
    def dietary_type_reverse (dietary_type):
        if dietary_type == "HighProtein" :
            return 0
        if dietary_type == "Vegetarian" :
            return  1
        if dietary_type == "Balanced" :
            return 2
        
    @staticmethod
    def delete_image_file(image_url):
        if image_url:
            image_path = os.path.join(current_app.root_path, image_url.lstrip("/"))
            if os.path.exists(image_path):
                os.remove(image_path)
                return True
            
        return False
            
