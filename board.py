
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
        if not self.service_board.game_over():
            if self.service_board.finish():
                #level finished without game over and waiting for enter
                if pyxel.btn(pyxel.KEY_RETURN):
                    self.next_level()
            else:
                self.chef1.update()
                self.chef2.update()
                self.service_board.update()

    def next_level(self):
        """begin the next level"""
        self.service_board.new_level()
        self.kitchen.clear()
        self.chef1.reset()
        self.chef2.reset()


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

        #message on top if it is game over
        if self.service_board.game_over():
            pyxel.rect(40, 66, 112, 50, 0) #black box behind game over
            pyxel.rectb(40, 66, 112, 50, 8)
            pyxel.text(80, 72, "GAME OVER",8)
            pyxel.text(60, 84, "Final score: " + str(
                self.service_board.score), 7)
            pyxel.text(60, 92, "Level reached: " + str(self.service_board.level), 7)
        elif self.service_board.finish():
            pyxel.rect(40, 66, 112, 50, 0)  # black box behind game over
            pyxel.rectb(40, 66, 112, 50, 10)
            pyxel.text(45, 72, "TIME UP: End of service", 10)
            pyxel.text(60, 84, "Score: " + str(
                self.service_board.score), 7)
            pyxel.text(60, 92, "Level: " + str(self.service_board.level), 7)
            pyxel.text(45, 105, "press ENTER : next level", 7)
