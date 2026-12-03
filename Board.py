
import pyxel
from Chef import Chef
from Station import create_stations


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

        # Create the kitchen stations
        self.stations = create_stations()

        # Start the game
        pyxel.run(self.update, self.draw)

    def update(self):
        """Update the position of both chefs."""

        self.chef1.update()
        self.chef2.update()

    def draw_kitchen(self):
        """Draw the kitchen using the tilemap."""

        pyxel.bltm(
            0, 32,  # Screen position
            0,  # Tilemap number
            0, 0,  # Starting position in tilemap
            192, 144  # Width and height
        )

    def draw(self):
        """Draw all the game elements."""

        pyxel.cls(0)

        # 1. Draw the background first
        self.draw_kitchen()

        # 2. Draw the stations on top
        for station in self.stations:
            station.draw()

        # 3. Draw both chefs last
        self.chef1.draw()
        self.chef2.draw()



