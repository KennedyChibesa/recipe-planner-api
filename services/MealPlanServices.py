from models.Mealplan import Mealplan 
from extensions import db 
from datetime import datetime

class MealPlanServices:
    @staticmethod
    def get_meal_plan_by_id(meal_plan_id):
        meal_plan = Mealplan.query.get(meal_plan_id)
        
        return meal_plan
    
    @staticmethod
    def get_all_meal_plans():
        mealplans = Mealplan.query.all()

        return mealplans
    
    @staticmethod
    def add_meal_plan(name , description):
        mealplan = Mealplan(
            Name = name,
            Description = description,
            CreatedAt = datetime.utcnow()
        )
        db.session.add(mealplan)
        db.session.commit()
        return mealplan
    

    @staticmethod
    def edit_meal_plan(meal_id,name , description ):
        meal_plan = MealPlanServices.get_meal_plan_by_id(meal_id)

        if meal_plan is None:
            return False
        
        meal_plan.Name = name 
        meal_plan.Description = description

        db.session.commit()
        return True
    
    @staticmethod
    def delete_meal_plan(meal_plan_id):
        meal_plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)

        if meal_plan is None:
            return "NOT_FOUND"

        if meal_plan.subscriptions:
            return "HAS_SUBSCRIBERS"
                
        db.session.delete(meal_plan)
        db.session.commit()
        return True