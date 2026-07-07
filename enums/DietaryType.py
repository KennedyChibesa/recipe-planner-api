import enum


# =========================
# specifys the the Dietary type for a meal
#  0 = "HighProtein"
#  1 = "Vegetarian"
#  2 = "Vegan"
# =========================
class DietaryType(enum.Enum):
    HighProtein = 0
    Vegetarian = 1
    Balanced = 2