
import constants
import random
import pyxel
from order import Order
from recipe import RecipeBook

class ServiceBoard:
    """keeps the waiting orders, the score and the failures
    Attributes:
        __orders : Order objects waiting to be delivered
        __score : points of the team , is a int and never below 0
        __failures : mistakes so far
        __level : current level, starts at 1
        __recipes : recipes to choose from ar random
        __time_left : frames left in the current level
        __time_passed : frames since the game started
        __orders_to_create : orders still to be generated in the game
        __interval : frames between each order
        __next_order : frame at which the next order is due
        """
    def __init__(self):
        """start with no orders, no points and no failures"""
        self.__orders = []
        self.__score = 0
        self.__failures = 0
        self.__time_left = constants.service_seconds * constants.fps
        self.__recipes = RecipeBook().recipes
        self.__time_passed = 0
        self.__orders_to_create = constants.orders_first_level
        self.__interval = (constants.service_seconds * constants.fps //
                         self.__orders_to_create)
        self.__next_order = constants.first_order_delay * constants.fps
        self.__level = 1

    @property
    def score(self):
        """return the score"""
        return self.__score
    @property
    def level(self):
        """return the level"""
        return self.__level


    def generate_orders(self):
        """creates random orders"""
        if (self.__orders_to_create > 0 and self.__time_passed >=
                self.__next_order and len(self.__orders) <
                constants.max_orders):
            index = random.randint(0, len(self.__recipes) - 1)
            self.__orders.append(Order(self.__recipes[index]))
            print("order created", len(self.__orders))
            self.__orders_to_create -= 1
            self.__next_order += self.__interval


    def deliver(self, dish):
        """deliver a dish, complete the matching order or add a failure"""
        found = False
        for order in self.__orders:
            if order.matches(dish) and not found:
                found = True
                self.__score += order.recipe.points
                self.__orders.remove(order)
                pyxel.play(constants.channel_effects,
                           constants.sound_deliver_ok)
        if not found:
            self.__failures += 1
            pyxel.play(constants.channel_effects, constants.sound_deliver_bad)

    def game_over(self):
        """true if the team has reached the maximum number of failures"""
        return self.__failures >= constants.max_failures

    def finish(self):
        """true if the time has run out"""
        return self.__time_left <= 0

    def new_level(self):
        """start the next level or new game and keep the score and failures"""
        self.__level += 1
        self.__orders = []
        self.__time_left = constants.service_seconds * constants.fps
        self.__time_passed = 0
        self.__orders_to_create = (constants.orders_first_level +
                                   self.__level -1)
        self.__interval = (constants.service_seconds * constants.fps //
                          self.__orders_to_create)
        self.__next_order = constants.first_order_delay * constants.fps

    def update(self):
        """count down the time, run out of time orders and create new ones"""
        self.__time_passed += 1
        self.generate_orders()
        if self.__time_left > 0:
            self.__time_left -= 1

        #first collect the expired orders and remove them
        out_of_time = []
        for order in self.__orders:
            order.update()
            if order.run_out():
                out_of_time.append(order)
        for order in out_of_time:
            self.__score -= order.recipe.penalty
            if self.score < 0: #the score cannot be negative
                self.__score = 0
            self.__failures += 1
            self.__orders.remove(order)
            pyxel.play(constants.channel_effects, constants.sound_deliver_bad)

    def draw(self):
        """draw the score, the failures, the level and the time left"""
        pyxel.text(130, 4, "Score: " + str(self.__score), 7)
        pyxel.text(130, 12, "Failures: " + str(self.__failures), 7)
        pyxel.text(130, 20, "Time left: " + str(self.__time_left //
                                                constants.fps), 7)
        x = 2
        for order in self.__orders:
            order.draw(x, 0)
            x += 38
