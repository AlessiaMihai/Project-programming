
import pyxel
import constants
from Ingredient import Ingredient
from Station import Station

class Chef:
    """Class representing the two chefs in the game."""

    def __init__(self, side: str):
        """Initialize a chef depending on its side."""

        self.side = side
        self.speed = 2 #speed of the chefs

        self.width = 16
        self.height = 16

        self.held_ingredient = None

        if side == "up":
            # Chef 1: upper side
            self.x = 120
            self.y = 50

            self.min_y = 48
            self.max_y = 96 - self.height

            self.x_image = 0
            self.y_image = 0

        elif side == "down":
            # Chef 2: lower side
            self.x = 120
            self.y = 178

            self.min_y = 104
            self.max_y = 160 - self.height

            self.x_image = 128
            self.y_image = 0

        else:
            raise ValueError("Side must be 'up' or 'down'")

        self.frame_index = 0
        self.animation_timer = 0
        self.facing_left = False #in order to mirror the sprite

        self.facing_direction = "right"

        if side == "up":
            self.walk_frames = [(16, 0), (32, 0)]

        elif side == "down":
            self.walk_frames = [(144, 0), (160, 0)]

        self.x_image = 0 if side == "up" else 128
        self.y_image = 0

        if side == "up":
            self.carrying_sprite = (48, 0)
        else:
            self.carrying_sprite = (176, 0)

    def update(self):
        """Move the chef using the keyboard."""

        moving_horizontally = False

        if self.side == "up":

            # Chef 1: WASD
            if pyxel.btn(pyxel.KEY_W):
                self.y -= self.speed
                self.facing_direction = "up"
            if pyxel.btn(pyxel.KEY_S):
                self.y += self.speed
                self.facing_direction = "down"

            if pyxel.btn(pyxel.KEY_A):
                self.x -= self.speed

                self.facing_left = True
                moving_horizontally = True

            if pyxel.btn(pyxel.KEY_D):
                self.x += self.speed

                self.facing_left = False
                moving_horizontally = True

        elif self.side == "down":

            # Chef 2: Arrow keys
            if pyxel.btn(pyxel.KEY_UP):
                self.y -= self.speed
                self.facing_direction = "up"
            if pyxel.btn(pyxel.KEY_DOWN):
                self.y += self.speed
                self.facing_direction = "down"

            if pyxel.btn(pyxel.KEY_LEFT):
                self.x -= self.speed
                self.facing_left = True
                self.facing_direction = "left"
                moving_horizontally = True

            if pyxel.btn(pyxel.KEY_RIGHT):
                self.x += self.speed
                self.facing_left = False
                self.facing_direction = "right"
                moving_horizontally = True

        # Walking animation when moving horizontally
        if moving_horizontally:
            self.animation_timer += 1

            if self.animation_timer >= 8:
                self.frame_index = (self.frame_index + 1) % 2
                self.animation_timer = 0

            self.x_image = self.walk_frames[self.frame_index][0]

        else:
            # Return to idle sprite
            self.frame_index = 0
            self.animation_timer = 0

            if self.side == "up":
                self.x_image = 0
            else:
                self.x_image = 128

        # Keep the chef inside its own half
        self.y = max(self.min_y, min(self.y, self.max_y))

        # Keep the chef inside the screen horizontally
        self.x = max(0, min(self.x, 192 - self.width))

        if self.side == "up":
            interact = pyxel.btnp(pyxel.KEY_LSHIFT)
        else:
            interact = pyxel.btnp(pyxel.KEY_RSHIFT)

        if interact:
            if self.held_ingredient is None:
                self.pick_up_ingredient()
            else:
                station = self.get_facing_station()

                if station is not None and station.name == constants.chop:
                    self.chop_ingredient()
                else:
                    self.place_ingredient()

        if pyxel.btnp(pyxel.KEY_SPACE):
            station = self.get_facing_station()

            if station is not None:
                print("Facing:", station.name)
            else:
                print("No station in front")


    def get_facing_position(self):
        if self.facing_direction == "up":
            target_x = self.x
            target_y = self.y - self.height

        elif self.facing_direction == "down":
            target_x = self.x
            target_y = self.y + self.height

        elif self.facing_direction == "left":
            target_x = self.x - self.width
            target_y = self.y

        elif self.facing_direction == "right":
            target_x = self.x + self.width
            target_y = self.y

        return target_x, target_y

    def get_facing_station(self):
        target_x, target_y = self.get_facing_position()

        for station in self.stations:
            if (target_x < station.x + station.width
                    and target_x + self.width > station.x
                    and target_y < station.y + station.height
                    and target_y + self.height > station.y):
                return station

        return None

    def pick_up_ingredient(self):
        station = self.get_facing_station()

        if station is not None:

            if station.name in (constants.onion, constants.egg, constants.chorizo,
                                constants.tomato, constants.potato):

                if self.held_ingredient is None:
                    self.held_ingredient = Ingredient(station.name, 0, 0)
                    print("Picked up:", station.name)

            elif station.name == constants.worktop:
                if station.held_ingredient is not None:
                    self.held_ingredient = station.held_ingredient
                    station.held_ingredient = None
                    print("Picked up from worktop!")

    def place_ingredient(self):
        station = self.get_facing_station()

        if station is not None:

            # Worktop
            if station.name == constants.worktop:
                if self.held_ingredient is not None:
                    if station.held_ingredient is None:
                        station.held_ingredient = self.held_ingredient
                        self.held_ingredient = None
                        print("Ingredient placed!")

                else:
                    if station.held_ingredient is not None:
                        self.held_ingredient = station.held_ingredient
                        station.held_ingredient = None
                        print("PICKING UP FROM WORKTOP")

            # Blender and pan
            elif station.name in (constants.blender, constants.pan):
                if self.held_ingredient is not None:
                    station.ingredients.append(self.held_ingredient)
                    self.held_ingredient = None
                    print("Ingredient added to equipment!")

    def chop_ingredient(self):
        station = self.get_facing_station()

        if station is not None:
            if station.name == constants.chop:
                if self.held_ingredient is not None:
                    self.held_ingredient.chop()


    def draw(self):
        """Draw the chef."""

        if self.held_ingredient is not None:
            pyxel.blt(
                self.x, self.y,
                0,
                self.carrying_sprite[0],
                self.carrying_sprite[1],
                self.width,
                self.height,
                0
            )

        else:
            if self.facing_left:
                pyxel.blt(
                    self.x, self.y,
                    0,
                    self.x_image, self.y_image,
                    -self.width, self.height,
                    0
                )
            else:
                pyxel.blt(
                    self.x, self.y,
                    0,
                    self.x_image, self.y_image,
                    self.width, self.height,
                    0
                )
        if self.held_ingredient is not None:
            pyxel.blt(
                self.x,
                self.y - 12,
                *self.held_ingredient.get_sprite(),
                colkey=0
            )