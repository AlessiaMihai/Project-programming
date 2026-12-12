import constants
import pyxel

class Order:
    """a customer order: a recipe and the time left to deliver it"""
    def __init__(self, recipe):
        self.recipe = recipe
        self.frames_left = recipe.time_limit * constants.fps

    def run_out(self):
        """returns true if there is no more time left"""
        return self.frames_left <= 0

    def update(self):
        """count down one frame"""
        if self.frames_left > 0:
            self.frames_left -= 1
    def matches(self, dish):
        """returns true if the dish has the finished preparation"""
        return dish.preparation == self.recipe.preparation

    def draw(self, x, y):
        pyxel.blt(x, y, *constants.dish_sprites[self.recipe.preparation],
                  colkey=constants.colkey)
        offset = 0
        for name, state in self.recipe.ingredients:
            sprite = constants.ingredient_sprites[name][constants.raw]
            pyxel.blt(x+offset, y+14, *sprite, colkey=constants.colkey)
            offset += 10

        pyxel.text(x + 18, y + 4, str(self.frames_left // constants.fps), 7 )