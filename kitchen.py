import constants
from station import Station
from workstations import (Wall, Worktop, HandOver, DishStack, Drawer, Bin,
                          ChoppingBoard, Blender, Pan, DeliveryCounter)


class Kitchen:
    """this class builds and holds very station of the kitchen"""
    def __init__(self, service_board):
        self.service_board = service_board
        self.stations = []
        self.create_station() #it executes the method

    def create_station(self):
        """read where the station is and it creates it"""
        for row in range(len(constants.layout)):
            for col in range(len(constants.layout[row])):
                name = constants.layout[row][col]
                if name == constants.wall:
                    self.stations.append(Wall(name, col, row))
                elif name == constants.worktop:
                    self.stations.append(Worktop(name, col, row))
                elif name == constants.hand_over:
                    self.stations.append(HandOver(name, col, row))
                elif name == constants.dish_stack:
                    self.stations.append(DishStack(name, col, row))
                elif name in constants.ingredient_sprites:
                    self.stations.append(Drawer(name, col, row))
                elif name == constants.bin_shared:
                    self.stations.append(Bin(name, col, row))
                elif name == constants.chop:
                    self.stations.append(ChoppingBoard(name, col, row))
                elif name == constants.blender:
                    self.stations.append(Blender(name, col, row))
                elif name == constants.pan:
                    self.stations.append(Pan(name, col, row))
                elif name == constants.serve:
                    self.stations.append(DeliveryCounter(name, col, row,
                                                         self.service_board))
                elif name in constants.sprites:
                    self.stations.append(Station(name, col, row))

                print(type(self.stations[-1])) ###temprary to see it works

    def clear(self):
        """reset"""
        for station in self.stations:
            station.clear()

    def draw(self):
        """draw every station"""
        for station in self.stations:
            station.draw()