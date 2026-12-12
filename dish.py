import pyxel
import constants

class Dish:
    """this class represents a dish/plate
    Attributes (all private):
        __ingredients : list of ingredient objects it carries
            __preparation : key of the finished dish sprite or none"""
    def __init__(self):
        """initialize an empty dish"""
        self.__ingredients = []
        self.__preparation = None

    @property
    def ingredients(self):
        """read only ingredients"""
        return self.__ingredients
    @property
    def preparation(self):
        """finished preparation"""
        return self.__preparation
    @preparation.setter
    def preparation(self, value):
        """set the preparation and it must be None or a known dish sprite"""
        if value is not None and value not in constants.dish_sprites:
            raise ValueError("unknown preparation: " + str(value))
        self.__preparation = value

    def is_empty(self):
        """True if the dish has no ingredients and no preparation"""
        if len(self.__ingredients) == 0 and self.__preparation is None:
            return True
        else:
            return False

    def add(self, ingredient):
        """add one ingredient to the dish"""
        self.__ingredients.append(ingredient)

    def empty(self):
        """removes the ingredients and the preparation"""
        self.__ingredients = []
        self.__preparation = None

    def put_into(self, other):
        """put everything into another dish"""
        for ingredient in self.__ingredients:
            other.add(ingredient)
        if self.__preparation is not None:
            other.preparation = self.__preparation
        self.empty()

    def chop_all(self):
        """chop every ingredient that can be chopped"""
        for ingredient in self.__ingredients:
            ingredient.chop()

    def ingredient_and_state(self):
        """return the (name, state) pair of the ingredients"""
        pairs = []
        for ingredient in self.__ingredients:
            pairs.append((ingredient.name, ingredient.state))
        return pairs

    def draw(self, x, y, show_plate = True):
        """draw the dish(optional) and its ingredients"""
        if show_plate:
            if self.__preparation is not None:
                sprite = constants.dish_sprites[self.__preparation]
            else:
                sprite = constants.dish_sprites[constants.dish_empty]
            pyxel.blt(
                x, y,
                *sprite,
                colkey=constants.colkey
            )

        # ingredients only when there is no preparation
        if self.__preparation is None:
            offset = 0
            for ingredient in self.__ingredients:
                ingredient.draw(x + offset, y)
                offset += constants.ingredient_offset  # move the next ingredient slightly to the right