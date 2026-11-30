
import pyxel
from Chef import Chef
from Station import create_stations
from Board import Board



class Game:

    def __init__(self):

        pyxel.init(192, 176, title="Cooking Game", display_scale=4)

        # Load the sprites
        pyxel.load("assets/resources.pyxres")

        # Create the two chefs
        self.chef1 = Chef("up")
        self.chef2 = Chef("down")
        self.stations = create_stations()

        pyxel.run(self.update, self.draw)

    def update(self):

        self.chef1.update()
        self.chef2.update()

    def draw(self):

        pyxel.cls(7)

        for station in self.stations:
            station.draw()

        # Draw both chefs
        self.chef1.draw()
        self.chef2.draw()


Game()
