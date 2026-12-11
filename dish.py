import pyxel
import constants

class Dish:
    """this class represents a dish/plate """
    def __init__(self):
        self.ingredients = []
        self.preparation = None

    def is_empty(self):
        if len(self.ingredients) == 0 and self.preparation is None:
            return True
        else:
            return False

    def add(self, ingredient):
        self.ingredients.append(ingredient)

    def empty(self):
        """the empties to the bin"""
        self.ingredients = []
        self.preparation = None

    def put_into(self, other):
        for ingredient in self.ingredients:
            other.add(ingredient)
        if self.preparation is not None:
            other.preparation = self.preparation
        self.empty()



    def chop_all(self):
        """chop every ingredient that can be chopped"""
        for ingredient in self.ingredients:
            ingredient.chop()

    def ingredient_and_state(self):
        """return the (name, state) pair of the ingredients"""
        pairs = []
        for ingredient in self.ingredients:
            pairs.append((ingredient.name, ingredient.state))
        return pairs

    def draw(self, x, y, show_plate = True):
        """draw the dish(optional) and its ingredients"""
        if show_plate:
            if self.preparation is not None:
                sprite = constants.dish_sprites[self.preparation]
            else:
                sprite = constants.dish_sprites[constants.dish_empty]
            pyxel.blt(
                x, y,
                *sprite,
                colkey=constants.colkey
            )

        # ingredients only when there is no preparation
        if self.preparation is None:
            offset = 0
            for ingredient in self.ingredients:
                ingredient.draw(x + offset, y)
                offset += constants.ingredient_offset  # move the next ingredient slightly to the right