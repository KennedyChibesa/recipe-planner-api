from models.Mealplan import Mealplan 
from extensions import db 
from datetime import datetime

class MealPlanServices:

    @staticmethod
    def get_total_plans():
        return len(MealPlanServices.get_meal_plan)
    @staticmethod
    def get_meal_plan_by_id(meal_plan_id):
        return Mealplan.query.get(meal_plan_id)
    
    @staticmethod
    def get_all_meal_plans():
        meal_plan = Mealplan.query.all()
        return meal_plan
    
    @staticmethod
    def get_all_meal_plans_with_schedule():
        from services.PlanMealServices import PlanMealServices

        meal_plans = Mealplan.query.all()

        result = []

        for plan in meal_plans:
            schedule = PlanMealServices.get_schedule(plan.Id)

            result.append({
                "meal_plan": {
                    "id": plan.Id,
                    "name": plan.Name,
                    "description": plan.Description,
                    "created_at": plan.CreatedAt
                },
                "schedule": [
                    {
                        "day": item["day"],
                        "meal_id": item["meal_id"]
                    }
                    for item in schedule
                ]
            })

        return result
    
    @staticmethod
    def get_meal_plan_with_schedule(meal_plan_id):
        from  services.MealSerivices import MealServices
        from services.PlanMealServices import PlanMealServices

        meal_plan = Mealplan.query.get(meal_plan_id)

        if not meal_plan:
            return None

        schedule = PlanMealServices.get_schedule(meal_plan_id)

        return {
            "meal_plan": {
                "id": meal_plan.Id,
                "name": meal_plan.Name,
                "description": meal_plan.Description,
                "created_at": meal_plan.CreatedAt
            },
            "schedule": [
                {
                    "day": item["day"],
                    "meal_id": item["meal_id"],
                     "meal_name": item["meal_name"] ,
                    "meal_dietarytype": MealServices.dietary_type(item['meal_dietarytype']),
                     "image_url" : item["image_url"]
                }
                for item in schedule
            ]
        } 
    @staticmethod
    def add_meal_plan(name , description):
        mealplan = Mealplan(
            Name = name,
            Description = description,
            PlanType= "Weekly",
            CreatedAt = datetime.utcnow()
        )
        db.session.add(mealplan)
        db.session.commit()
        return mealplan
    

    @staticmethod
    def edit_meal_plan(meal_plan_id,name , description, weekly_schedule ):
        from services.PlanMealServices import PlanMealServices

        meal_plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)

        if meal_plan is None:
            return {"status" : "MEAL_NOT_FOUND"}
        
        meal_plan.Name = name 
        meal_plan.Description = description

        schedule_saved = PlanMealServices.save_full_week(meal_plan.Id,weekly_schedule)

        if schedule_saved["status"] == "MEAL_PLAN_NOT_FOUND":
            return {"status" : "MEAL_PLAN_NOT_FOUND"}
        
        if schedule_saved["status"] == "MISSING_FIELD_OR_MEAL_FOUND":
            return {"status" : "MISSING_FIELD_OR_MEAL_FOUND"}
        
        if schedule_saved["status"] == "SCHEDULE_SAVED":
            return {"status" : "SCHEDULE_SAVED"}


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