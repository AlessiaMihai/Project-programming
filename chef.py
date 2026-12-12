import pyxel
import constants



class Chef:
    """Class representing the two chefs in the game."""

    def __init__(self, side: str):
        """Initialize a chef depending on its side."""

        self.side = side # identifies which side of the kitchen the chef belongs to
        self.speed = 2  # speed of the chefs

        # dimensions of the chef's sprite
        self.width = 16
        self.height = 16

        self.held_dish = None # stores the dish carried by the chef (None if empty-handed)

        if side == "up":
            # chef 1: upper side of the kitchen
            self.x = 120 # initial horizontal position
            self.y = 50 # initial vertical position

            # minimum and maximum vertical positions allowed
            self.min_y = constants.upper_min_y  # 48
            self.max_y = constants.upper_max_y  # 80

            # initial sprite coordinates in the image bank
            self.x_image = 0
            self.y_image = 0

        elif side == "down":
            # chef 2: lower side of the kitchen
            self.x = 120
            self.y = constants.lower_max_y

            self.min_y = constants.lower_min_y  # 112
            self.max_y = constants.lower_max_y  # 144

            self.x_image = 128
            self.y_image = 0

        else:
            raise ValueError("Side must be 'up' or 'down'")

        # Variables used to control the walking animation
        self.frame_index = 0
        self.animation_timer = 0

        self.facing_left = False  # in order to mirror the sprite

        self.facing_direction = "right" # initial facing direction of the chefs

        if side == "up":
            self.walk_frames = [(16, 0), (32, 0)]
            self.x_image = 0 # initial sprite position of the chef
            self.carrying_sprite = (48, 0)

        elif side == "down":
            self.walk_frames = [(144, 0), (160, 0)]
            self.x_image = 128
            self.carrying_sprite = (176, 0)

        self.start_x = self.x  # initial x
        self.start_y = self.y  # initial y

    def reset(self):
        """go back to the starting position"""
        self.held_dish = None
        self.x = self.start_x
        self.y = self.start_y
        self.facing_direction = "right"

    def update(self):
        """Move the chef using the keyboard."""

        moving_horizontally = False # tracks whether the chef is moving left or right

        if self.side == "up":

            # chef 1: controlled using WASD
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

            # chef 2: controlled using the arrow keys
            if pyxel.btn(pyxel.KEY_UP):
                self.y -= self.speed
                self.facing_direction = "up"
            if pyxel.btn(pyxel.KEY_DOWN):
                self.y += self.speed
                self.facing_direction = "down"

            if pyxel.btn(pyxel.KEY_LEFT):
                self.x -= self.speed
                self.facing_left = True
                moving_horizontally = True

            if pyxel.btn(pyxel.KEY_RIGHT):
                self.x += self.speed
                self.facing_left = False
                moving_horizontally = True

        # walking animation when the chef moves horizontally
        if moving_horizontally:
            self.animation_timer += 1 # count the number of frames spent moving

            if self.animation_timer >= 8:
                # switch between the two walking frames
                self.frame_index = (self.frame_index + 1) % 2
                self.animation_timer = 0

            # select the current walking sprite
            self.x_image = self.walk_frames[self.frame_index][0]

        else:
            # return to the idle sprite when the chef stops moving horizontally
            self.frame_index = 0
            self.animation_timer = 0

            if self.side == "up":
                self.x_image = 0
            else:
                self.x_image = 128

        # keep the chef inside its own half of the kitchen
        self.y = max(self.min_y, min(self.y, self.max_y))

        # prevent the chef from leaving the screen horizontally
        self.x = max(0, min(self.x, 192 - self.width))

        # each chef has a different interaction key
        if self.side == "up":
            interact = pyxel.btnp(pyxel.KEY_LSHIFT)
        else:
            interact = pyxel.btnp(pyxel.KEY_RSHIFT)

        # check whether the chef has pressed the interaction key
        if interact:
            station = self.get_facing_station()
            # interact only if there is a station in front
            if station is not None:
                station.interact(self)


    def get_facing_position(self):
        """Top-left corner of the tile in front, measured from the chef's centre."""
        # calculate the position of the adjacent tile according to the direction the chef is facing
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

        # return the coordinates of the tile in front
        return target_x, target_y

    def get_facing_station(self):
        # get the coordinates of the tile in front
        target_x, target_y = self.get_facing_position()

        # calculate the centre of the chef
        centre_x = target_x + self.width // 2
        centre_y = target_y + self.height // 2

        # check every station in the kitchen
        for station in self.stations:
            # check whether the centre of the target tile is inside the station's boundaries
            if (station.x <= centre_x < station.x + constants.tile
                    and station.y <= centre_y < station.y + constants.tile):
                return station # return the station if a match is found
        return None

    def pick_up(self, dish):
        """ takes a dish in hands, false if the hands are not free"""
        # a chef cannot pick up another dish if already carrying one
        if self.held_dish is not None:
            return False

        self.held_dish = dish # store the dish in the chef's hands
        return True

    def drop(self):
        """drops the carried dish, none if there was none"""
        dish = self.held_dish # save the dish before emptying the hands
        self.held_dish = None
        return dish

    def draw(self):
        """Draw the chef."""
        # if the chef is carrying a dish, draw the carrying sprite
        if self.held_dish is not None:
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
            # draw the normal sprite, mirrored if the chef faces left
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
        # draw the carried dish above the chef's sprite
        if self.held_dish is not None:
            self.held_dish.draw(self.x, self.y - 12)