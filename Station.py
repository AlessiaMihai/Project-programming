import pyxel
import constants


class Station:
    """Class representing a workstation."""

    def __init__(self, name: str, col: int, row: int):
        """Initialize a station."""

        self.name = name
        self.col = col
        self.row = row

        # Convert tile coordinates into pixels
        self.x = col * constants.tile
        self.y = constants.service_board_height + row * constants.tile

        self.image = constants.sprites[name]

    def draw(self):
        """Draw the station without its transparent background."""

        pyxel.blt(
            self.x,
            self.y,
            *self.image,
            colkey=0
        )


def create_stations():

    stations = []

    for row in range(len(constants.layout)):
        for col in range(len(constants.layout[row])):

            name = constants.layout[row][col]

            if name in constants.sprites:
                stations.append(Station(name, col, row))

    return stations


