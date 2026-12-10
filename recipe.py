
import constants


class Recipe:
    """Represents a recipe in the game."""

    def __init__(self, name, ingredients, equipment,
                 preparation, points, time_limit, penalty):

        self.name = name
        self.ingredients = ingredients
        self.equipment = equipment
        self.preparation = preparation
        self.points = points
        self.time_limit = time_limit
        self.penalty = penalty

    def matches(self, ingredients, equipment):
        """Check whether the ingredients and equipment match exactly."""

        return (self.ingredients == ingredients
                and self.equipment == equipment)


gazpacho = Recipe(
    "Gazpacho",
    {
        (constants.tomato, constants.chopped),
        (constants.onion, constants.chopped)
    },
    constants.blender,
    constants.gazpacho,
    10,
    48,
    5
)

spanish_omelette = Recipe(
    "Spanish omelette",
    {
        (constants.potato, constants.chopped),
        (constants.onion, constants.chopped),
        (constants.egg, constants.raw)
    },
    constants.pan,
    constants.omelette,
    12,
    60,
    6
)

broken_eggs_chorizo = Recipe(
    "Broken eggs with chorizo",
    {
        (constants.potato, constants.chopped),
        (constants.egg, constants.raw),
        (constants.chorizo, constants.chopped)
    },
    constants.pan,
    constants.broken_eggs,
    12,
    60,
    6
)

recipes = [
    gazpacho,
    spanish_omelette,
    broken_eggs_chorizo
]

def find_recipe(ingredients, equipment):
    for recipe in recipes:
        if recipe.matches(ingredients, equipment):
            return recipe
    return None