import pyxel
import constants

class Chef:
    """Class representing the two chefs in the game.
    Attributes:
        __side : "up" for chef1 or "down" for chef2
        __stations : stations of the kitchen
        __held_dish : dish held or none
        __x : position x in pixels
        __y : position y in pixels
        __start_x : starting position
        __start_y : starting position
        __facing direction : up , down, left or right
        __frame_index : animation
        __animation_timer : animation
        __walk_frames : walking animation
        __x_image : animation
        __y_image : animation
        __carrying_sprite : animation
        """

    def __init__(self, side: str, stations):
        """Initialize a chef depending on its side."""

        self.__side = side # identifies which side of the kitchen the chef
        # belongs to
        self.__stations = stations
        self.__speed = 2  # speed of the chefs

        # dimensions of the chef's sprite
        self.__width = 16
        self.__height = 16
        self.__held_dish = None # stores the dish carried by the chef (None
        # if empty-handed)

        if side == "up":
            # chef 1: upper side of the kitchen
            self.__x = 120 # initial horizontal position
            self.__y = 50 # initial vertical position

            # minimum and maximum vertical positions allowed
            self.__min_y = constants.upper_min_y  # 48
            self.__max_y = constants.upper_max_y  # 80

            # initial sprite coordinates in the image bank
            self.__x_image = 0
            self.__y_image = 0

        elif side == "down":
            # chef 2: lower side of the kitchen
            self.__x = 120
            self.__y = constants.lower_max_y

            self.__min_y = constants.lower_min_y  # 112
            self.__max_y = constants.lower_max_y  # 144

            self.__x_image = 128
            self.__y_image = 0
        else:
            raise ValueError("Side must be 'up' or 'down'")

        # Variables used to control the walking animation
        self.__frame_index = 0
        self.__animation_timer = 0
        self.__facing_left = False  # in order to mirror the sprite
        self.__facing_direction = "right" # initial facing direction of the
        # chefs

        if side == "up":
            self.__walk_frames = [(16, 0), (32, 0)]
            self.__x_image = 0 # initial sprite position of the chef
            self.__carrying_sprite = (48, 0)

        elif side == "down":
            self.__walk_frames = [(144, 0), (160, 0)]
            self.__x_image = 128
            self.__carrying_sprite = (176, 0)

        self.__start_x = self.__x  # initial x
        self.__start_y = self.__y  # initial y

    @property
    def side(self):
        return self.__side
    @property
    def held_dish(self):
        return self.__held_dish


    def reset(self):
        """go back to the starting position"""
        self.__held_dish = None
        self.__x = self.__start_x
        self.__y = self.__start_y
        self.__facing_direction = "right"

    def update(self):
        """Move the chef using the keyboard."""
        moving_horizontally = False # tracks whether the chef is moving left or right
        if self.__side == "up":
            # chef 1: controlled using WASD
            if pyxel.btn(pyxel.KEY_W):
                self.__y -= self.__speed
                self.__facing_direction = "up"
            if pyxel.btn(pyxel.KEY_S):
                self.__y += self.__speed
                self.__facing_direction = "down"

            if pyxel.btn(pyxel.KEY_A):
                self.__x -= self.__speed
                self.__facing_left = True
                moving_horizontally = True

            if pyxel.btn(pyxel.KEY_D):
                self.__x += self.__speed
                self.__facing_left = False
                moving_horizontally = True

        elif self.__side == "down":
            # chef 2: controlled using the arrow keys
            if pyxel.btn(pyxel.KEY_UP):
                self.__y -= self.__speed
                self.__facing_direction = "up"
            if pyxel.btn(pyxel.KEY_DOWN):
                self.__y += self.__speed
                self.__facing_direction = "down"
            if pyxel.btn(pyxel.KEY_LEFT):
                self.__x -= self.__speed
                self.__facing_left = True
                moving_horizontally = True
            if pyxel.btn(pyxel.KEY_RIGHT):
                self.__x += self.__speed
                self.__facing_left = False
                moving_horizontally = True

        # walking animation when the chef moves horizontally
        if moving_horizontally:
            self.__animation_timer += 1 # count the number of frames spent
            # moving
            if self.__animation_timer >= 8:
                # switch between the two walking frames
                self.__frame_index = (self.__frame_index + 1) % 2
                self.__animation_timer = 0
            # select the current walking sprite
            self.__x_image = self.__walk_frames[self.__frame_index][0]

        else:
            # return to the idle sprite when the chef stops moving horizontally
            self.__frame_index = 0
            self.__animation_timer = 0

            if self.__side == "up":
                self.__x_image = 0
            else:
                self.__x_image = 128
        # keep the chef inside its own half of the kitchen
        self.__y = max(self.__min_y, min(self.__y, self.__max_y))
        # prevent the chef from leaving the screen horizontally
        self.__x = max(0, min(self.__x, 192 - self.__width))

        # each chef has a different interaction key
        if self.__side == "up":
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
        if self.__facing_direction == "up":
            target_x = self.__x
            target_y = self.__y - self.__height

        elif self.__facing_direction == "down":
            target_x = self.__x
            target_y = self.__y + self.__height

        elif self.__facing_direction == "left":
            target_x = self.__x - self.__width
            target_y = self.__y

        elif self.__facing_direction == "right":
            target_x = self.__x + self.__width
            target_y = self.__y

        # return the coordinates of the tile in front
        return target_x, target_y

    def get_facing_station(self):
        # get the coordinates of the tile in front
        target_x, target_y = self.get_facing_position()

        # calculate the centre of the chef
        centre_x = target_x + self.__width // 2
        centre_y = target_y + self.__height // 2

        # check every station in the kitchen
        for station in self.__stations:
            # check whether the centre of the target tile is inside the station's boundaries
            if (station.x <= centre_x < station.x + constants.tile
                    and station.y <= centre_y < station.y + constants.tile):
                return station # return the station if a match is found
        return None

    def pick_up(self, dish):
        """ takes a dish in hands, false if the hands are not free"""
        # a chef cannot pick up another dish if already carrying one
        if self.__held_dish is not None:
            return False

        self.__held_dish = dish # store the dish in the chef's hands
        return True

    def drop(self):
        """drops the carried dish, none if there was none"""
        dish = self.__held_dish # save the dish before emptying the hands
        self.__held_dish = None
        return dish

    def draw(self):
        """Draw the chef."""
        # if the chef is carrying a dish, draw the carrying sprite
        if self.__held_dish is not None:
            pyxel.blt(
                self.__x, self.__y,
                0,
                self.__carrying_sprite[0],
                self.__carrying_sprite[1],
                self.__width,
                self.__height,
                0
            )

        else:
            # draw the normal sprite, mirrored if the chef faces left
            if self.__facing_left:
                pyxel.blt(
                    self.__x, self.__y,
                    0,
                    self.__x_image, self.__y_image,
                    -self.__width, self.__height,
                    0
                )
            else:
                pyxel.blt(
                    self.__x, self.__y,
                    0,
                    self.__x_image, self.__y_image,
                    self.__width, self.__height,
                    0
                )
        # draw the carried dish above the chef's sprite
        if self.__held_dish is not None:
            self.__held_dish.draw(self.__x, self.__y - 12)