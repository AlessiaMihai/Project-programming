"""
this file contains evry fixed value of the game such as screen sizes,
the kitchen layout, stations, movement, times, points and penalties of the
recipes in order to agree on names and positions.

IMPORTANT:
-positions are tile coordinates (col, row), not pixels
-col goes from left to right and row goes from top to bottom
-to convert a tile to screen pixels:
    x=col*tile
    y=board height + row*tile
"""

#SIZES
tile = 16 #the side of one tile is 16 pixels
cols = 12 #there are 12 columns on screen
rows = 9 #there are 9 rows on screen
service_board_height = 32 #height in pixels of the service board

screen_width = cols * tile
screen_height = service_board_height + rows * tile
colkey = 0
ingredient_offset = 4 #pixels between ingredients drawn on a dish
fps = 30 #frames per second
#KITCHEN LAYOUT
floor = "floor" #walkable floor
wall = "wall" #wall dividing the counter
worktop = "worktop" #free worktop
hand_over = "hand_over" #hand over surface
bin_shared = "bin" #shared bin
chop = "chop" #cutting board
blender = "blender"
pan ="pan"
dish_stack = "plates"
serve = "serve"
onion = "onion"
egg = "egg"
chorizo = "chorizo"
tomato = "tomato"
potato = "potato"

dish_empty = "empty"
gazpacho = "gazpacho"
omelette = "omelette"
broken_eggs = "broken_eggs"
blended_mess = "blended_mess" # blender with a wrong recipe
cooked_mess = "cooked_mess"

# chef movement
chef_speed = 2

upper_min_y = service_board_height + tile
upper_max_y = service_board_height + 3 * tile

lower_min_y = service_board_height + 5 * tile
lower_max_y = service_board_height + 7 * tile

#ingredient states
raw = "raw"
chopped = "chopped"
blended = "blended"
cooked = "cooked"


layout = [
    [onion, egg, chorizo, worktop, chop, worktop, blender, worktop, worktop,
     worktop, worktop, serve], #row 0 in the upper zone
    [floor, floor, floor, floor, floor, floor, floor, floor, floor, floor,
     floor, floor, ], #row1 row of floors
    [floor, floor, floor, floor, floor, floor, floor, floor, floor, floor,
    floor, floor,],  # row2 row of floors
    [floor, floor, floor, floor, floor, floor, floor, floor, floor, floor,
     floor, floor, ], #row3 row of floors
    [wall, hand_over, wall, hand_over, wall, bin_shared, wall, hand_over,
     wall, wall, hand_over, wall], #row4 the middle
    [floor, floor, floor, floor, floor, floor, floor, floor, floor, floor,
     floor, floor, ], #row5 row of floors
    [floor, floor, floor, floor, floor, floor, floor, floor, floor, floor,
     floor, floor, ], #row6 row of floors
    [floor, floor, floor, floor, floor, floor, floor, floor, floor, floor,
     floor, floor, ], #row7 row of floors
    [tomato, potato, worktop, worktop, worktop, chop, worktop, pan, worktop,
     dish_stack, worktop, worktop] #row8 last row

]
# Sprite coordonates
# Format: (image_bank, x_image, y_image, width, height)

sprites = {
    onion: (0, 32, 16, 16, 16),
    egg: (0, 64, 16, 16, 16),
    chorizo: (0, 48, 16, 16, 16),
    chop: (0, 80, 64, 16, 16),
    blender: (0, 96, 64, 16, 16),
    serve:(0, 144, 64, 16, 16),
    hand_over:(0,48, 64 ,16, 16),
    bin_shared:(0, 160 , 64, 16, 16),
    tomato:(0, 0, 16, 16, 16),
    potato:(0, 16, 16, 16, 16),
    pan:(0, 112, 64, 16, 16),
    dish_stack:(0, 128 , 64 , 16, 16),
    worktop:(0, 16, 64, 16, 16),
    wall:(0,32, 64, 16, 16 )

}

ingredient_sprites = {
    onion: {
        raw: (0, 32, 16, 16, 16),
        chopped: (0, 32, 32, 16, 16)
    },

    chorizo: {
        raw: (0, 48, 16, 16, 16),
        chopped: (0, 48, 32, 16, 16)
    },

    egg: {
        raw: (0, 64, 16, 16, 16)
    },
    tomato: {
        raw: (0, 0, 16, 16, 16),
        chopped:(0, 0 , 32, 16, 16)
    },
    potato: {
        raw: (0, 16, 16, 16, 16),
        chopped:(0, 16, 32, 16, 16)
    }
}

dish_sprites = {
     dish_empty:(0, 0, 48, 16, 16),
     gazpacho:(0, 16, 48, 16, 16),
     omelette: (0, 32, 48, 16, 16),
     broken_eggs:(0, 48, 48, 16, 16),
     blended_mess:(0, 64, 48, 16, 16),   # blender with a wrong recipe
     cooked_mess:(0, 80, 48, 16, 16),  #pan with a wrong recipe
}

working_sprites = {

    blender: (0, 0, 80, 16, 16),
    pan: (0, 16, 80, 16, 16),
}

#service board constants
service_seconds = 130
max_orders = 3
max_failures = 3
first_order_delay = 3 #seconds until the first order
orders_first_level = 4


# sounds: channels, sound slots and music slots
channel_music = 0
channel_effects = 2 # the music uses channels 0 and 1
sound_chop = 2
sound_pan = 1
sound_blend = 3
sound_deliver_ok = 5
sound_deliver_bad = 6
sound_game_over = 7
music_background = 0
music_level_complete = 8

state_playing = "playing"
state_finished = "finished"
state_game_over = "game_over"