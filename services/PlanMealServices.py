from models.PlanMeal import PlanMeal 
from extensions import db 
from services.MealPlanServices import MealPlanServices
from services.MealSerivices import MealServices

class PlanMealServices:
    @staticmethod
    def save_full_week(meal_plan_id, weekly_schedule):
        plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)
        if not plan:
            return {"status": "MEAL_PLAN_NOT_FOUND"}
        required_days = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ]
        for day in required_days:
            if day not in weekly_schedule:
                return {
                    "status": "MISSING_DAY",
                    "day": day
                }
        for day, meal_id in weekly_schedule.items():

            meal = MealServices.get_meal_by_id(meal_id)

            if meal is None:
                return {
                    "status": "MEAL_NOT_FOUND",
                    "day": day,
                    "meal_id": meal_id
                }
        PlanMeal.query.filter_by( MealPlanId=meal_plan_id).delete()
        for day, meal_id in weekly_schedule.items():
            plan_meal = PlanMeal(
                MealId=meal_id,
                MealPlanId=meal_plan_id,
                DayOfWeek=day
            )
            db.session.add(plan_meal)
        db.session.commit()
        return {
            "status": "MEAL_PLAN_UPDATED"
        }
    @staticmethod
    def get_meal_plans_using_meal(meal_id):

        plan_meals = PlanMeal.query.filter_by(MealId=meal_id).all()

        plans = {}

        for plan_meal in plan_meals:
            plans[plan_meal.mealplan.Id] = {
                "id": plan_meal.mealplan.Id,
                "name": plan_meal.mealplan.Name
            }

        return list(plans.values())
    

    @staticmethod
    def get_schedule(meal_plan_id):
        from services.MealSerivices import MealServices
        schedule_items = PlanMeal.query.filter_by(MealPlanId=meal_plan_id ).all()
        result = []
        for item in schedule_items:
            meal = MealServices.get_meal_by_id(item.MealId)
            result.append({
                "day": item.DayOfWeek,
                "meal_id": item.MealId,
                "meal_name": meal.Name if meal else None,
                "meal_dietarytype": meal.DietaryType if meal else None,
                "image_url" : meal.ImageURL if meal else None
            })
        return result
    
    @staticmethod 
    def get_meal_meal_plans(meal_id):
        plan_meals = PlanMeal.query.filter_by(MealId=meal_id).all()
        plans = []
        for plan_meal in plan_meals:
                plans.append({
                                "id": plan_meal.mealplan.Id,
                                "name": plan_meal.mealplan.Name
                            })
        return plans