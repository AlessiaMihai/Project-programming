
import pyxel
from chef import Chef
from kitchen import Kitchen
from service_board import ServiceBoard
from music import Music


class Board:
    """Class that manages the kitchen and the game."""

    def __init__(self, width: int, height: int):
        """Initialize the board and create the game elements."""

        self.__service_board = ServiceBoard()
        # create the kitchen, it gives the board to the delivery counter
        self.__kitchen = Kitchen(self.__service_board)

        self.__width = width
        self.__height = height

        # Initialize Pyxel
        pyxel.init(self.__width, self.__height,
                   title="Cooking Game", display_scale=4)

        # Load the sprites
        pyxel.load("assets/resources.pyxres")

        self.__music = Music(self.__service_board)
        # Create both chefs
        self.__chef1 = Chef("up", self.__kitchen.stations)
        self.__chef2 = Chef("down", self.__kitchen.stations)

        # Start the game
        pyxel.run(self.update, self.draw)

    def update(self):
        """Update the position of both chefs."""
        self.__music.update()

        if not self.__service_board.game_over() and not self.__service_board.finish():
            self.__chef1.update()
            self.__chef2.update()
            self.__service_board.update()
        elif (self.__service_board.finish() and not
        self.__service_board.game_over()) and pyxel.btnp(pyxel.KEY_RETURN):
            self.next_level()
        #if (not self.__service_board.game_over() and
        #        not self.__service_board.finish()):
                #level finished without game over and waiting for enter
        #       if pyxel.btnp(pyxel.KEY_RETURN):
        #          self.next_level()
        #    else:
        #        self.__chef1.update()
        #        self.__chef2.update()
        #        self.__service_board.update()

    def next_level(self):
        """begin the next level"""
        self.__service_board.new_level()
        self.__kitchen.clear()
        self.__chef1.reset()
        self.__chef2.reset()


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
        self.__kitchen.draw()
        # Draw both chefs
        self.__chef1.draw()
        self.__chef2.draw()
        self.__service_board.draw()

        #message on top if it is game over
        if self.__service_board.game_over():
            pyxel.rect(40, 66, 112, 50, 0) #black box behind game over
            pyxel.rectb(40, 66, 112, 50, 8)
            pyxel.text(80, 72, "GAME OVER",8)
            pyxel.text(60, 84, "Final score: " + str(
                self.__service_board.score), 7)
            pyxel.text(60, 92, "Level reached: " + str(
                self.__service_board.level), 7)
        elif self.__service_board.finish():
            pyxel.rect(40, 66, 112, 50, 0)  # black box behind game over
            pyxel.rectb(40, 66, 112, 50, 10)
            pyxel.text(45, 72, "TIME UP: End of service", 10)
            pyxel.text(60, 84, "Score: " + str(
                self.__service_board.score), 7)
            pyxel.text(60, 92, "Level: " + str(self.__service_board.level), 7)
            pyxel.text(45, 105, "press ENTER : next level", 7)
