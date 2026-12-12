
import constants
import random
import pyxel
from order import Order
from recipe import RecipeBook

class ServiceBoard:
    """keeps the waiting orders, the score and the failures"""
    def __init__(self):
        """start with no orders, no points and no failures"""
        self.orders = []
        self.score = 0
        self.failures = 0
        self.time_left = constants.service_seconds * constants.fps
        self.recipes = RecipeBook().recipes
        self.time_passed = 0
        self.orders_to_create = constants.orders_first_level
        self.interval = (constants.service_seconds * constants.fps //
                         self.orders_to_create)
        self.next_order = constants.first_order_delay * constants.fps
        self.level = 1

    def generate_orders(self):
        """creates random orders"""
        if (self.orders_to_create > 0 and self.time_passed >=
                self.next_order and len(self.orders) < constants.max_orders):
            index = random.randint(0, len(self.recipes) - 1)
            self.orders.append(Order(self.recipes[index]))
            print("order created", len(self.orders))
            self.orders_to_create -= 1
            self.next_order += self.interval


    def deliver(self, dish):
        """deliver a dish, it complete the matching order or add a failure"""
        found = False
        for order in self.orders:
            if order.matches(dish) and not found:
                found = True
                self.score += order.recipe.points
                self.orders.remove(order)
        if not found:
            self.failures += 1

    def game_over(self):
        return self.failures >= constants.max_failures

    def finish(self):
        return self.time_left <= 0

    def new_level(self):
        """start the next level and keep the score and failures"""
        self.level += 1
        self.orders = []
        self.time_left = constants.service_seconds * constants.fps
        self.time_passed = 0
        self.orders_to_create = constants.orders_first_level + self.level -1
        self.interval = (constants.service_seconds * constants.fps // self.orders_to_create)
        self.next_order = constants.first_order_delay * constants.fps

    def update(self):
        """update the score"""
        self.time_passed += 1
        self.generate_orders()
        if self.time_left > 0:
            self.time_left -= 1

        out_of_time = []
        for order in self.orders:
            order.update()
            if order.run_out():
                out_of_time.append(order)
        for order in out_of_time:
            self.score -= order.recipe.penalty
            if self.score < 0: #the score can´t be negative
                self.score = 0
            self.failures += 1
            self.orders.remove(order)

    def draw(self):
        """draw the score, the failures and the time left"""
        pyxel.text(100, 4, "Score: " + str(self.score), 7)
        pyxel.text(100, 12, "Failures: " + str(self.failures), 7)
        pyxel.text(100, 20, "Time left: " + str(self.time_left //
                                                constants.fps), 7)
        x = 2
        for order in self.orders:
            order.draw(x, 8)
            x += 32
