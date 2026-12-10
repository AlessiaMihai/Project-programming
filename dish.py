import pyxel
import constants

class Dish:
    """this class represents a dish/plate """
    def __init__(self):
        self.ingredients = []
        self.preparation = constants.dish_empty #every new dish starts with the empty-dish sprite

    def is_empty(self):
        if len(self.ingredients) == 0:
            return True
        else:
            return False

    def add(self, ingredient):
        self.ingredients.append(ingredient)

    def empty(self):
        """the empties to the bin"""
        self.ingredients = []

    def put_into(self, other):
        for ingredient in self.ingredients:
            other.add(ingredient)
        self.empty()



    def chop_all(self):
        if not self.is_empty():
            for ingredient in self.ingredients:
                ingredient.chop()

    def get_ingredient_set(self):
        return {
            (ingredient.name, ingredient.state)
            for ingredient in self.ingredients
        }

    def draw(self, x, y):
        # draw the sprite corresponding to the dish's current preparation
        pyxel.blt(
            x, y,
            *constants.dish_sprites[self.preparation],
            colkey=constants.colkey
        )

        # Draw any ingredients currently inside the dish
        offset = 0
        for ingredient in self.ingredients:
            ingredient.draw(x + offset, y)
            offset += constants.ingredient_offset  # move the next ingredient slightly to the right