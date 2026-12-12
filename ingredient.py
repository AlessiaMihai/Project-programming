"""
In this class we will create the template for the ingredients where the
attribute of name never changes and its state will be changing during the game
"""

import pyxel
import constants


class Ingredient:

    def __init__(self, name):
        """Initialize an ingredient and its raw by default."""

        self.__name = name
        self.__state = constants.raw

    @property
    def name(self):
        """name of the ingredient, read only"""
        return self.__name
    @property
    def state(self):
        """state of the ingredient, read only"""
        return self.__state


    def chop(self):
        """Chop the ingredient if it can be chopped."""

        if self.__name in (constants.onion, constants.chorizo,
                         constants.tomato, constants.potato):
            self.__state = constants.chopped


    def draw(self, x, y):
        """Draw the ingredient at the given position."""

        pyxel.blt(x, y, *constants.ingredient_sprites[self.name][
            self.state], colkey=constants.colkey)