"""
In this class we will create the template for the ingredients where the
attribute of name never changes and its state will be changing during the game
"""

import pyxel
import constants


class Ingredient:

    def __init__(self, name, col, row):
        """Initialize an ingredient."""

        self.name = name
        self.state = constants.raw

        # Position in the kitchen
        self.x = col * constants.tile
        self.y = constants.service_board_height + row * constants.tile

        self.width = constants.tile
        self.height = constants.tile

        self.visible = True

    def chop(self):
        """Chop the ingredient if it can be chopped."""

        if self.name in (constants.onion, constants.chorizo,
                         constants.tomato, constants.potato):
            self.state = constants.chopped

    def get_sprite(self):
        """Return the sprite matching the ingredient and its state."""

        return constants.ingredient_sprites[self.name][self.state]

    def draw(self):
        """Draw the ingredient if it is visible."""

        if self.visible:
            pyxel.blt(
                self.x, self.y,
                *self.get_sprite(),
                colkey=0
            )
