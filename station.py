import pyxel
import constants


class Station:
    """Class representing a workstation.
    It knows its position, name(look up the sprite) and the item it holds.
    Subclasses override interact() to define what happens when a chef uses the action key facing this station."""

    def __init__(self, name: str, col: int, row: int):
        """Initialize a empty station at the given position """

        self.name = name
        self.col = col
        self.row = row
        self.content = None #what it holds or none

        self.width = constants.tile
        self.height = constants.tile

    @property
    def x(self):
        """pixel x of the station"""
        return self.col * constants.tile

    @property
    def y(self):
        """pixel y of the station"""
        return constants.service_board_height + self.row * constants.tile

    def put(self, item) -> bool:
        """It places an item on the station and returns true if it was placed,
        false if the station was already
        occupied"""

        if self.content is not None:
            return False #because there is already something in the station
            # so we cannot put the item so it returns false
        else:
            self.content = item
            return True #as the station is empty we can put the item

    def take(self):
        """this method  takes or returns the item"""
        item = self.content
        self.content = None
        return item

    def interact(self, chef):
        """action done by the chef facing this station, it does nothing by
        default but subclasses override it"""
        pass

    def clear(self):
        """reset"""
        self.content = None

    def draw(self):
        """Draw the station without its transparent background and on top
        what item it holds if there is any"""
        #coordinates
        x = self.col * constants.tile
        y = constants.service_board_height + self.row * constants.tile

        pyxel.blt(
            x,
            y,
            *constants.sprites[self.name],
            colkey=constants.colkey
        )

        if self.content is not None:
            self.content.draw(x, y)

"""
i have put this is the kitchen file
def create_stations():

    stations = []

    for row in range(len(constants.layout)):
        for col in range(len(constants.layout[row])):

            name = constants.layout[row][col]

            if name in constants.sprites:
                stations.append(Station(name, col, row))

    return stations
"""