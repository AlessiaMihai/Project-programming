import constants

class Recipe:
    def __init__(self, name, ingredients, equipment, points, time_limit, penalty):
        self.name = name
        self.ingredients = ingredients
        self.equipment = equipment
        self.points = points
        self.time_limit = time_limit
        self.penalty = penalty

    gazpacho = Recipe(
        "Gazpacho",
        {
            (constants.tomato, constants.chopped),
            (constants.onion, constants.chopped)
        },
        constants.blender,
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
        12,
        60,
        6
    )

    recipes = [gazpacho, spanish_omelette, broken_eggs_chorizo]
