"""Sample data for trying the app. Run it with: flask --app app seed-demo"""
from extensions import db
from models.Ingredient import Ingredient
from models.Meal import Meal
from models.Mealplan import Mealplan
from models.PlanMeal import PlanMeal
from models.Recipe import Recipe

IMAGES = "/static/images/meals/"
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# name, dietary type (0 high protein, 1 vegetarian, 2 balanced), image, ingredients, steps
MEALS = [
    ("Grilled Chicken Salad", 0, "Grilledchickesalad.jpeg",
     [("Chicken breast", 300, "g"), ("Lettuce", 1, "head"), ("Tomatoes", 2, "pcs"), ("Olive oil", 2, "tbsp")],
     ["Season and grill the chicken until cooked through.", "Chop the lettuce and tomatoes.",
      "Slice the chicken, toss everything together and drizzle with oil."]),
    ("Vegetarian Pasta Primavera", 1, "vegetarianpastaprimavera.jpeg",
     [("Pasta", 250, "g"), ("Mixed vegetables", 300, "g"), ("Garlic", 2, "cloves")],
     ["Boil the pasta until tender.", "Fry the garlic and vegetables.", "Stir the pasta into the vegetables and serve."]),
    ("Salmon Rice Bowl", 0, "salmonricebowl.jpeg",
     [("Salmon", 300, "g"), ("Rice", 200, "g"), ("Soy sauce", 2, "tbsp")],
     ["Cook the rice.", "Pan-fry the salmon until it flakes.", "Serve the salmon over the rice with soy sauce."]),
    ("Nshima with Relish", 2, "nshima.webp",
     [("Mealie meal", 500, "g"), ("Water", 1, "l"), ("Vegetables", 300, "g")],
     ["Boil the water and stir in some mealie meal to make a smooth porridge.",
      "Add the rest of the mealie meal, stirring until thick.", "Cook the vegetables and serve together."]),
]

PLANS = [
    ("Weekly Healthy Plan", "A balanced week with plenty of variety.", [0, 1, 3, 2, 1, 0, 3]),
    ("High Protein Plan", "Chicken and salmon through the week.", [0, 2, 0, 2, 0, 2, 3]),
]


def add_demo_data():
    meals = []
    for name, dietary_type, image, ingredients, steps in MEALS:
        meal = Meal(Name=name, DietaryType=dietary_type, ImageURL=IMAGES + image)
        meal.ingredients = [Ingredient(Name=n, Quantity=q, Units=u) for n, q, u in ingredients]
        meal.recipes = [Recipe(StepNumber=i, Instruction=s) for i, s in enumerate(steps, start=1)]
        db.session.add(meal)
        meals.append(meal)
    db.session.flush()

    for name, description, week in PLANS:
        plan = Mealplan(Name=name, Description=description, PlanType="Weekly")
        plan.plan_meals = [PlanMeal(MealId=meals[m].MealId, DayOfWeek=day) for day, m in zip(DAYS, week)]
        db.session.add(plan)

    db.session.commit()
