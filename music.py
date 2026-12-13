import pyxel
import constants


class Music:
    """Chooses the music according to the state of the game.

    Attributes (all private):
        __service_board : ServiceBoard, to know the state of the game
        __current_state : state whose music is playing, or None
    """

    def __init__(self, service_board):
        """Create the music controller linked to the service board."""
        self.__service_board = service_board
        self.__current_state = None

    def update(self):
        """Change the music only when the state of the game changes."""
        if self.__service_board.game_over():
            state = constants.state_game_over
        elif self.__service_board.finish():
            state = constants.state_finished
        else:
            state = constants.state_playing

        if state != self.__current_state:
            self.__current_state = state
            pyxel.stop()# stops every channel before changing music
            if state == constants.state_playing:
                pyxel.playm(constants.music_background, loop=True)
            elif state == constants.state_finished:
                pyxel.play(
                    constants.channel_music, constants.music_level_complete)
            else:
                pyxel.play(constants.channel_music, constants.sound_game_over)