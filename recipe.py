import constants

class Recipe:
    """Represents a recipe data in the game.
    Attributes (all private, read only):
    __name : name of the recipe
    __ingredients : list of ingredients (name, state)
    __equipment : blender or pan
    __preparation : preparation sprites
    __points : points when delivered
    __time_limit : time limit to deliver it
    __penalty : points lost if the order run out of time"""

    def __init__(self, name, ingredients, equipment,
                 preparation, points, time_limit, penalty):
        """store the data of the recipe"""

        self.__name = name # the name of the recipe
        self.__ingredients = ingredients # a list containing the required
        # ingredients and their states
        self.__equipment = equipment # the workstation needed to make this
        # recipe (blender or pan)
        self.__preparation = preparation # the resulting preparation
        self.__points = points  # points awarded when this recipe is
        # successfully completed
        self.__time_limit = time_limit # time allowed to prepare this recipe
        self.__penalty = penalty  # points deducted if the dish is lost

    @property
    def name(self):
        """name of the recipe, read only"""
        return self.__name
    @property
    def ingredients(self):
        """list of ingredients, read only"""
        return self.__ingredients
    @property
    def equipment(self):
        """equipment, read only"""
        return self.__equipment
    @property
    def preparation(self):
        """preparation sprites, read only"""
        return self.__preparation
    @property
    def points(self):
        """points when delivered, read only"""
        return self.__points
    @property
    def time_limit(self):
        """time limit to deliver it, read only"""
        return self.__time_limit
    @property
    def penalty(self):
        """points lost if the order run out of time, read only"""
        return self.__penalty



    def matches(self, ingredients, equipment):
        """Check whether the ingredients and equipment match exactly."""

        if self.__equipment != equipment: #if the equipment does not math
            return False
        if len(self.__ingredients) != len(ingredients): #if the ingredients
            # quantity is different
            return False
        remaining = list(ingredients)
        for pair in self.__ingredients:
            if pair in remaining:
                remaining.remove(pair)
            else:
                return False
        return True


class RecipeBook:
    """Represents the three recipes and finds the one that matches"""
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
        self.__recipes = [
            gazpacho,
            spanish_omelette,
            broken_eggs_chorizo
        ]
    @property
    def recipes(self):
        return list(self.__recipes)

    def find_recipe(self, ingredients, equipment):
        # check each recipe in the list
        for recipe in self.__recipes:
            if recipe.matches(ingredients, equipment):
                return recipe  # return the recipe as soon as a match is found
        return None # If no recipe matches, return None