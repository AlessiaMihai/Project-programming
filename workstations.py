from station import Station
from dish import Dish
from ingredient import Ingredient
"""this file will contain all the workstations and are subclasses of Station"""
class Wall(Station):
    """this is a subclass of station, it is the wall of the dividing counter so it holds nothing and does nothing"""
    pass
class Worktop(Station):
    """this is a subclass of station, it is the free worktop
    It picks up, leave our pour a dish depending on what it holds"""
    def interact (self, chef):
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
    def interact (self, chef):
        """ give a new empty dish to chef 2 if his hands are free"""
        if chef.side == "down" and chef.held_dish is None:
            chef.pick_up(Dish())

class Drawer(Station):
    """unlimited source of one ingredient"""
    def interact (self, chef):
        """this method adds a new ingredient to the dish if the only if the
        chef carries one dish"""
        if chef.held_dish is not None:
            chef.held_dish.add(Ingredient(self.name))

class Bin(Station):
    """empties the dish the chef carries"""
    def interact (self, chef):
        if chef.held_dish is not None:
            chef.held_dish.empty()