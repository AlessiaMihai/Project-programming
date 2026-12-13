
from station import Station
from dish import Dish
from ingredient import Ingredient
from recipe import RecipeBook
import constants
import pyxel

"""this file will contain all the workstations and are subclasses of Station"""

class Worktop(Station):
    """this is a subclass of station, it is the free worktop
    It picks up, leave or pour a dish depending on what it holds"""
    def interact(self, chef):
        carried = chef.held_dish

        if carried is None:
            if self.content is not None:
                chef.pick_up(self.take())

        elif self.content is None: #i have a dish and the surface has nothing
            self.put(chef.drop())
        else: #i have a dish y and there is another dish on the surface
            if not carried.is_empty():
                carried.put_into(self.content)

class DishStack(Station):
    """unlimited source of empty dishes, only chef 2 can take them"""
    def interact(self, chef):
        """ give a new empty dish to chef 2 if his hands are free"""
        if chef.side == "down" and chef.held_dish is None:
            chef.pick_up(Dish())

class Drawer(Station):
    """unlimited source of one ingredient"""
    def interact(self, chef):
        """this method adds a new ingredient to the dish if the only if the
        chef carries one dish"""
        if chef.held_dish is not None:
            chef.held_dish.add(Ingredient(self.name))

class Bin(Station):
    """this is the class of the bin station which is shared by both chefs"""

    def interact(self, chef):
        """Throws away the contents of the dish."""

        if chef.held_dish is not None:
            # Remove all ingredients from the dish.
            chef.held_dish.empty()

class ChoppingBoard(Station):
    """this is the class of the chopping board station"""
    def interact(self, chef):
        """this method leaves, chops or collect all the ingredients of the
        dish that the chef has"""
        carried = chef.held_dish
        if carried is not None:

            if not carried.is_empty():
                #dish is not empty and the station is empty
                if self.content is None:
                    self.put(Dish())
                    carried.put_into(self.content)
                    self.content.chop_all()
                    pyxel.play(constants.channel_effects, constants.sound_chop)
            elif self.content is not None:
                #dish is empty and the station is not empty
                self.content.put_into(carried)
                self.take()
    def draw(self):
        """draw the contents of the dish only"""
        pyxel.blt(self.x, self.y, *constants.sprites[self.name], colkey =
        constants.colkey)
        if self.content is not None:
            self.content.draw(self.x, self.y, show_plate = False)

class Blender(Station):
    """Blends all ingredients in a dish."""
    def __init__(self, name, col, row):
        super().__init__(name, col, row)
        self.__recipes = RecipeBook()

    def interact(self, chef):
        """leave a dish to blend or to collect the result"""
        # get the dish currently carried by the chef
        carried = chef.held_dish
        # only continue if the chef has a dish containing ingredients
        if carried is not None:
            if not carried.is_empty():
                if self.content is None:
                    self.put(Dish())
                    carried.put_into(self.content)
                    recipe = self.__recipes.find_recipe(
                        self.content.ingredient_and_state(),
                                         constants.blender)
                    # if a matching recipe is found
                    if recipe is not None:
                        self.content.preparation = recipe.preparation
                        pyxel.play(constants.channel_effects,
                                   constants.sound_blend)
                    else:
                        self.content.preparation = constants.blended_mess
                        pyxel.play(constants.channel_effects,
                                   constants.sound_deliver_bad)
            else:
                if self.content is not None:
                    self.content.put_into(carried)
                    self.take()
    def draw(self):
        """draw the equipment full if it holds something"""
        if self.content is None:
            sprite = constants.sprites[self.name]
        else:
            sprite = constants.working_sprites[self.name]
        pyxel.blt(self.x, self.y, *sprite, colkey =constants.colkey)

class Pan(Station):
    """Cooks all ingredients in a dish."""
    def __init__(self, name, col, row):
        super().__init__(name, col, row)
        self.__recipes = RecipeBook()

    def interact(self, chef):
        """leave a dish to cook or collect the result"""
        # get the dish currently carried by the chef
        carried = chef.held_dish
        # only continue if the chef has a dish containing ingredients
        if carried is not None:
            if not carried.is_empty():
                if self.content is None:
                    self.put(Dish())
                    carried.put_into(self.content)
                    recipe=self.__recipes.find_recipe(
                        self.content.ingredient_and_state(),
                                       constants.pan)

                    # if a matching recipe is found
                    if recipe is not None:

                        self.content.preparation = recipe.preparation
                        pyxel.play(constants.channel_effects,
                                   constants.sound_blend)
                    else:
                        self.content.preparation = constants.cooked_mess
                        pyxel.play(constants.channel_effects,
                                   constants.sound_deliver_bad)
            else:
                if self.content is not None:
                    self.content.put_into(carried)
                    self.take()
    def draw(self):
        """draw the equipment full if it holds something"""
        if self.content is None:
            sprite = constants.sprites[self.name]
        else:
            sprite = constants.working_sprites[self.name]
        pyxel.blt(self.x, self.y, *sprite, colkey =constants.colkey)

class DeliveryCounter(Station):
    """this is the class of the delivery counter station"""
    def __init__(self, name, col, row, service_board):
        super().__init__(name, col, row)
        self.__service_board = service_board
    def interact(self, chef):
        """deliver the dish if it is full"""
        if (chef.side == "up" and chef.held_dish is not None and not
        chef.held_dish.is_empty()):
            dish = chef.drop()
            self.__service_board.deliver(dish)
