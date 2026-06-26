from models.Ingredient import Ingredient
from models.Meal import Meal
from extensions import db 

class IngredientServices:
    @staticmethod
    def get_ingredient(id):
        ingredient = Ingredient.query.get(id)

        if ingredient is None:
            return None
        
        return ingredient

    @staticmethod
    def get_meal_ingredients(mealid):
        from services.MealSerivices import MealServices

        meal = MealServices.get_meal_by_id(mealid)

        if meal is None:
            return None

        ingrediates = Ingredient.query.filter_by(MealId=mealid).all()

        if ingrediates is None:
            return None
        
        return ingrediates
    
    @staticmethod
    def add_ingredient_to_meal(meal_id,name,quantity,units):
        mealExist = Meal.query.get(meal_id)

        if mealExist is None:
            return None

        ingredient = Ingredient(
            MealId = meal_id,
            Name = name,
            Quantity = quantity,
            Units = units
        )
        db.session.add(ingredient)
        db.session.commit()

        return ingredient
    
    @staticmethod
    def edit_ingredient(id, name,quantity,units):
        ingredient = IngredientServices.get_ingredient(id)

        if ingredient is None:
            return None
        
        ingredient.Name = name 
        ingredient.Quantity = quantity
        ingredient.Units = units

        db.session.commit()

        return ingredient 
    
    @staticmethod
    def delete_ingredient(id):
        ingredient = IngredientServices.get_ingredient(id)

        if ingredient is None:
            return False
        
        db.session.delete(ingredient)
        db.session.commit()

        return True
    