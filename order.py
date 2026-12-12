import constants
import pyxel

class Order:
    """a customer order: a recipe and the time left to deliver it
    Attributes:
        __recipe: the recipe the customer asked for
        __frames_left: frames left before the order is lost
        """
    def __init__(self, recipe):
        self.__recipe = recipe
        self.__frames_left = recipe.time_limit * constants.fps

    @property
    def recipe(self):
        """returns the recipe the customer asked for"""
        return self.__recipe
    @property
    def frames_left(self):
        """returns the frames left before the order is lost"""
        return self.__frames_left

    def run_out(self):
        """returns true if there is no more time left"""
        return self.__frames_left <= 0

    def update(self):
        """count down one frame"""
        if self.__frames_left > 0:
            self.__frames_left -= 1
    def matches(self, dish):
        """returns true if the dish has the finished preparation"""
        return dish.preparation == self.__recipe.preparation

    def draw(self, x, y):
        """draw the order: dish, raw ingredients and seconds left"""
        pyxel.blt(x, y, *constants.dish_sprites[self.__recipe.preparation],
                  colkey=constants.colkey)
        offset = 0
        for name, state in self.__recipe.ingredients:
            sprite = constants.ingredient_sprites[name][constants.raw]
            pyxel.blt(x+offset, y+14, *sprite, colkey=constants.colkey)
            offset += 10

        pyxel.text(x + 18, y + 4, str(self.__frames_left // constants.fps), 7 )