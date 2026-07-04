from models.Meal import Meal
from extensions import db
from datetime import datetime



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
        return Meal.query.all()
    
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
    def edit_meal (id , name , dietary_type ):
        meal = MealServices.get_meal_by_id(id)

        if meal is None :
            return None
        
        meal.Name = name 
        meal.DietaryType = dietary_type

        db.session.commit()

        return meal
    

    @staticmethod 
    def delete_meal (meal_id):
        from services.PlanMealServices import PlanMealServices
        meal = MealServices.get_meal_by_id(meal_id)

        if meal is None:
            return {"status": "NOT_FOUND"}
        
        meal_plans = PlanMealServices.get_meal_plans_using_meal(meal_id)

        if meal_plans:
            return {
                        "status": "IN_USE",
                        "meal_plans": meal_plans
                    }
        
        db.session.delete(meal)
        db.session.commit()

        return{ "status": "DELETED"}

