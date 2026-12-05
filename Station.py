import pyxel
import constants


class Station:
    """Class representing a workstation."""

    def __init__(self, name: str, col: int, row: int):
        """Initialize a station."""

        self.name = name
        self.col = col
        self.row = row

        self.width = constants.tile
        self.height = constants.tile

        # Convert tile coordinates into pixels
        self.x = col * constants.tile
        self.y = constants.service_board_height + row * constants.tile

        self.image = constants.sprites[name]

        self.held_ingredient = None
        self.ingredients = [] #empty list in which to store ingredients

    def draw(self):
        """Draw the station"""

        if self.name in (constants.blender, constants.pan):
            if self.ingredients:
                sprite = constants.equipment_sprites[self.name]["full"]
            else:
                sprite = constants.equipment_sprites[self.name]["empty"]

            pyxel.blt(
                self.x,
                self.y,
                *sprite,
                colkey=0
            )

        else:
            pyxel.blt(
                self.x,
                self.y,
                *self.image,
                colkey=0
            )

        if self.held_ingredient is not None:
            pyxel.blt(
                self.x,
                self.y,
                *self.held_ingredient.get_sprite(),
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