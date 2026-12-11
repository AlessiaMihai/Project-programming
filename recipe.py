import constants

class Recipe:
    """Represents a recipe in the game."""

    def __init__(self, name, ingredients, equipment,
                 preparation, points, time_limit, penalty):

        self.name = name # the name of the recipe
        self.ingredients = ingredients # a list containing the required ingredients and their states
        self.equipment = equipment # the workstation needed to make this recipe (blender or pan)
        self.preparation = preparation # the resulting preparation
        self.points = points  # points awarded when this recipe is successfully completed
        self.time_limit = time_limit # time allowed to prepare this recipe
        self.penalty = penalty  # points deducted if the dish is lost

    def matches(self, ingredients, equipment):
        """Check whether the ingredients and equipment match exactly."""

        if self.equipment != equipment: #if the equipment does not math
            return False
        if len(self.ingredients) != len(ingredients): #if the ingredients
            # quantity is different
            return False
        remaining = list(ingredients)
        for pair in self.ingredients:
            if pair in remaining:
                remaining.remove(pair)
            else:
                return False
        return True


class RecipeBook:
    """Represents a recipe in the game."""
    def __init__(self):
        # creating the three recipe objects
        gazpacho = Recipe(
            "Gazpacho",
            [
                (constants.tomato, constants.chopped),
                (constants.onion, constants.chopped)
            ],
            constants.blender,
            constants.gazpacho,
            10,
            48,
            5
        )

        spanish_omelette = Recipe(
            "Spanish omelette",
            [
                (constants.potato, constants.chopped),
                (constants.onion, constants.chopped),
                (constants.egg, constants.raw)
            ],
            constants.pan,
            constants.omelette,
            12,
            60,
            6
        )

        broken_eggs_chorizo = Recipe(
            "Broken eggs with chorizo",
            [
                (constants.potato, constants.chopped),
                (constants.egg, constants.raw),
                (constants.chorizo, constants.chopped)
            ],
            constants.pan,
            constants.broken_eggs,
            12,
            60,
            6
        )
        # a list containing all available recipes
        self.recipes = [
            gazpacho,
            spanish_omelette,
            broken_eggs_chorizo
        ]

    def find_recipe(self, ingredients, equipment):
        # check each recipe in the list
        for recipe in self.recipes:
            if recipe.matches(ingredients, equipment):
                return recipe  # return the recipe as soon as a match is found
        return None # If no recipe matches, return None