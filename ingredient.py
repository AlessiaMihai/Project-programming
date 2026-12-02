"""
In this class we will create the template for the ingredients where the
attribute of name never changes and its state will be changing during the game
"""
import constants
class Ingredient:
    def __init__(self, name):
        self.name = name
        self.state = "raw"