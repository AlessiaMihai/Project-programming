
import pyxel
from chef import Chef
from kitchen import Kitchen
from service_board import ServiceBoard


class Board:
    """Class that manages the kitchen and the game."""

    def __init__(self, width: int, height: int):
        """Initialize the board and create the game elements."""

        self.width = width
        self.height = height

        # Initialize Pyxel
        pyxel.init(self.width, self.height,
                   title="Cooking Game", display_scale=4)

        # Load the sprites
        pyxel.load("assets/resources.pyxres")

        # Create both chefs
        self.chef1 = Chef("up")
        self.chef2 = Chef("down")


        self.service_board = ServiceBoard()

        #create the kitchen, it gives the board to the delivery counter
        self.kitchen = Kitchen(self.service_board)



        self.stations = self.kitchen.stations
        self.chef1.stations = self.stations
        self.chef2.stations = self.stations

        # Start the game
        pyxel.run(self.update, self.draw)

    def update(self):
        """Update the position of both chefs."""

        self.chef1.update()
        self.chef2.update()
        self.service_board.update()

    def draw(self):
        """Draw all the game elements."""

        pyxel.cls(0)

        # 1. Draw the background first
        pyxel.bltm(
            0, 32,  # Screen position
            0,  # Tilemap number
            0, 0,  # Starting position in tilemap
            192, 144  # Width and height
        )

        # Draw the stations on top
        self.kitchen.draw()
        # Draw both chefs
        self.chef1.draw()
        self.chef2.draw()

        self.service_board.draw()