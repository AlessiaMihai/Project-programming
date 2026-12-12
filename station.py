import pyxel
import constants


class Station:
    """Class representing a workstation.
    It knows its position, name(look up the sprite) and the item it holds.
    Subclasses override interact() to define what happens when a chef uses the action key facing this station.
    Attributes (all private):
            __name : used to find the sprite
            __col : tile column
            __row : tile row
            __content : the dish it holds or none"""

    def __init__(self, name: str, col: int, row: int):
        """Initialize an empty station at the given tile position
        """

        self.__name = name
        self.__col = col
        self.__row = row
        self.__content = None #what it holds or none

        #self.width = constants.tile
        #self.height = constants.tile

    @property
    def name(self) -> str:
        """the station"""
        return self.__name
    @property
    def col(self) -> int:
        """tile column, read only"""
        return self.__col
    @property
    def row(self) -> int:
        """tile row, read only"""
        return self.__row
    @property
    def content(self):
        """what the station holds or none"""
        return self.__content

    @property
    def x(self):
        """pixel x of the station"""
        return self.__col * constants.tile

    @property
    def y(self):
        """pixel y of the station"""
        return constants.service_board_height + self.__row * constants.tile

    def put(self, item) -> bool:
        """It places an item on the station and returns true if it was placed,
        false if the station was already
        occupied"""

        if self.__content is not None:
            return False #because there is already something in the station
            # so we cannot put the item so it returns false
        else:
            self.__content = item
            return True #as the station is empty we can put the item

    def take(self):
        """this method  takes or returns the item"""
        item = self.__content
        self.__content = None
        return item

    def clear(self):
        """remove whatever the station holds"""
        self.__content = None

    def interact(self, chef):
        """action done by the chef facing this station, it does nothing by
        default but subclasses override it"""
        pass



    def draw(self):
        """Draw the station without its transparent background and on top
        what item it holds if there is any"""

        pyxel.blt(
            self.x,
            self.y,
            *constants.sprites[self.__name],
            colkey=constants.colkey
        )

        if self.__content is not None:
            self.__content.draw(self.x, self.y)