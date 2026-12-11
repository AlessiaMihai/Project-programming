import constants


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