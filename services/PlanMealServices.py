from models.PlanMeal import PlanMeal 
from extensions import db 
from services.MealPlanServices import MealPlanServices
from services.MealSerivices import MealServices


class PlanMealServices:

    @staticmethod
    def get_all_plan_meal():
        return PlanMeal.query.all()

    @staticmethod
    def get_plan_meal_by_id(id):
        return PlanMeal.query.get(id)

    
    @staticmethod
    def add_full_week(meal_plan_id, weekly_schedule):

        plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)

        if not plan:
            return False

        PlanMeal.query.filter_by(MealPlanId=meal_plan_id).delete()

        for day, meal_id in weekly_schedule.items():

            meal = MealServices.get_meal_by_id(meal_id)
            if meal is None:
                return False

            plan_meal = PlanMeal(
                MealId=meal_id,
                MealPlanId=meal_plan_id,
                DayOfWeek=day
            )

            db.session.add(plan_meal)

        db.session.commit()
        return True

    
    @staticmethod
    def replace_full_week(meal_plan_id, weekly_schedule):

        plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)

        if not plan:
            return False

        PlanMeal.query.filter_by(MealPlanId=meal_plan_id).delete()

        for day, meal_id in weekly_schedule.items():

            meal = MealServices.get_meal_by_id(meal_id)
            if meal is None:
                return False

            plan_meal = PlanMeal(
                MealId=meal_id,
                MealPlanId=meal_plan_id,
                DayOfWeek=day
            )

            db.session.add(plan_meal)

        db.session.commit()
        return True
    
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