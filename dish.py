import pyxel
import constants

class Dish:
    """this class represents a dish/plate """
    def __init__(self):
        self.ingredients = []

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



    def draw(self, x, y):
        """draw the ingredients side by side"""
        pyxel.blt(x, y,*constants.dish_sprites[constants.dish_empty], colkey =
        constants.colkey)
        offset = 0
        for ingredient in self.ingredients:
            ingredient.draw(x+offset, y)
            offset += constants.ingredient_offset