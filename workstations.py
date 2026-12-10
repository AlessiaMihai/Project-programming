from station import Station
from dish import Dish
from ingredient import Ingredient
from recipe import find_recipe
import constants

"""this file will contain all the workstations and are subclasses of Station"""
class Wall(Station):
    """this is a subclass of station, it is the wall of the dividing counter so it holds nothing and does nothing"""
    pass
class Worktop(Station):
    """this is a subclass of station, it is the free worktop
    It picks up, leave our pour a dish depending on what it holds"""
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



class HandOver(Worktop):
    """it works like a surface but both chefs can reach it"""
    pass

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

            # Reset the dish to an empty dish.
            chef.held_dish.preparation = constants.dish_empty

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
            elif self.content is not None:
                #dish is empty and the station is not empty
                self.content.put_into(carried)
                self.take()

class Blender(Station):
    """Blends all ingredients in a dish."""

    def interact(self, chef):
        # get the dish currently carried by the chef
        carried = chef.held_dish

        # only continue if the chef has a dish containing ingredients
        if carried is not None and not carried.is_empty():

            # look for a recipe requiring these ingredients and a blender
            recipe = find_recipe(
                carried.get_ingredient_set(),
                constants.blender
            )

            # if a matching recipe is found
            if recipe is not None:
                # change the dish's preparation to the recipe result
                carried.preparation = recipe.preparation
                # Remove the original ingredients
                carried.empty()
                print("Prepared:", recipe.name)

            # if no recipe matches
            else:
                carried.empty()
                # the ingredients become a blended mess
                carried.preparation = constants.blended_mess
                print("Blended mess!")

class Pan(Station):
    """Cooks all ingredients in a dish."""

    def interact(self, chef):
        # get the dish currently carried by the chef
        carried = chef.held_dish

        # only continue if the chef has a dish containing ingredients
        if carried is not None and not carried.is_empty():

            # look for a recipe requiring these ingredients and a blender
            recipe = find_recipe(
                carried.get_ingredient_set(),
                constants.pan
            )

            # if a matching recipe is found
            if recipe is not None:

                # change the dish's preparation to the recipe result
                carried.preparation = recipe.preparation
                # Remove the original ingredients
                carried.empty()
                print("Prepared:", recipe.name)

            # if no recipe matches
            else:

                # Remove the original ingredients
                carried.empty()
                # the ingredients become a blended mess
                carried.preparation = constants.cooked_mess
                print("Cooked mess!")