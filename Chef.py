import pyxel


class Chef:
    """Class representing the two chefs in the game."""

    def __init__(self, side: str):
        """Initialize a chef depending on its side."""

        self.side = side
        self.speed = 2 #speed of the chefs

        self.width = 16
        self.height = 16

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

        if side == "up":
            self.walk_frames = [(16, 0), (32, 0)]

        elif side == "down":
            self.walk_frames = [(144, 0), (160, 0)]

        self.x_image = 0 if side == "up" else 128
        self.y_image = 0

    def update(self):
        """Move the chef using the keyboard."""

        moving_horizontally = False

        if self.side == "up":

            # Chef 1: WASD
            if pyxel.btn(pyxel.KEY_W):
                self.y -= self.speed
            if pyxel.btn(pyxel.KEY_S):
                self.y += self.speed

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
            if pyxel.btn(pyxel.KEY_DOWN):
                self.y += self.speed

            if pyxel.btn(pyxel.KEY_LEFT):
                self.x -= self.speed
                self.facing_left = True
                moving_horizontally = True

            if pyxel.btn(pyxel.KEY_RIGHT):
                self.x += self.speed
                self.facing_left = False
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

    def draw(self):
        """Draw the chef."""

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