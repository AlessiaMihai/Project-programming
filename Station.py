
import pyxel


class Station:
    """Class representing a workstation in the kitchen."""

    def __init__(self, name: str, col: int, row: int,
                 x_image: int, y_image: int):

        self.name = name

        # Position on the kitchen grid
        self.col = col
        self.row = row

        # Position on the screen
        self.x = col * 16
        self.y = 32 + row * 16

        # Position in the sprite sheet
        self.x_image = x_image
        self.y_image = y_image

        self.width = 16
        self.height = 16

    def draw(self):
        """Draw the station."""

        pyxel.blt(
            self.x, self.y,
            0,
            self.x_image, self.y_image,
            self.width, self.height,
            0
        )


def create_stations():
    """Create all the stations in the kitchen."""

    stations = [

        Station("Onion", 0, 0, 32, 16),
        Station("Egg", 1, 0, 64, 16),
        Station("Chorizo", 2, 0, 48, 16),
        Station("Board", 4, 0, 80, 64),
        Station("Blender", 6, 0, 96, 64)

    ]

    return stations
