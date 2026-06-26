from models.Recipe import Recipe
from services.MealSerivices import MealServices
from extensions import db 

class RecipeServices:
    @staticmethod
    def get_step_by_id(step_id):
        step = Recipe.query.get(step_id)

        if step is None:
            return None
        
        return step
    
    @staticmethod 
    def get_all_steps(meal_id):
        meal =  MealServices.get_meal_by_id(meal_id)

        if meal is None:
            return None
        
        step = Recipe.query.filter(Recipe.MealId == meal_id)\
                    .order_by(Recipe.StepNumber)\
                    .all()
        return step
    
    @staticmethod 
    def add_step(meal_id, step_no,step_instruction):
        meal = MealServices.get_meal_by_id(meal_id)

        if meal is None:
            return None
        
        recipe = Recipe(
            MealId = meal_id,
            StepNumber = step_no,
            Instruction = step_instruction
        )

        db.session.add(recipe)
        db.session.commit()

        return recipe 
    
    @staticmethod 
    def delete_step(step_id):
        step = RecipeServices.get_step_by_id(step_id)
        if step is None:
            return False
        
        db.session.delete(step)
        db.session.commit()
        return True
    
    @staticmethod
    def edit_step(step_id , step_no,step_instruction):
        step = RecipeServices.get_step_by_id(step_id)

        if step is None:
            return False
        
        step.StepNumber = step_no
        step.Instruction = step_instruction

        db.session.commit()

        return step
    
