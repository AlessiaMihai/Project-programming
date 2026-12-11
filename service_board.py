
import constants
class ServiceBoard:
    """keeps the waiting orders, the score and the failures"""
    def __init__(self):
        """start with no orders, no points and no failures"""
        self.orders = []
        self.score = 0
        self.failures = 0
        self.time_left = constants.service_seconds * constants.fps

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

    def lose(self, order):
        """remove an order that run out of time"""
        pass

    def update(self):
        """update the score"""
        if self.time_left > 0:
            self.time_left -= 1

        out_of_time = []
        for order in self.orders:
            order.update()
            if order.run_out():
                out_of_time.append(order)
        for order in out_of_time:
            self.lose(order)


