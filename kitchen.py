import constants
from station import Station
from workstations import (Worktop, DishStack, Drawer, Bin,
                          ChoppingBoard, Blender, Pan, DeliveryCounter)


class Kitchen:
    """this class builds and holds very station of the kitchen
    Attributes:
        __service_board : ServiceBoard given to the delivery counter
        __stations : list with every Station of the kitchen"""
    def __init__(self, service_board):
        """build the kitchen reading the layout of the constants"""
        self.__service_board = service_board
        self.__stations = []
        self.__create_station() #it executes the method

    @property
    def stations(self):
        return self.__stations

    def __create_station(self):
        """read where the station is and it creates it"""
        for row in range(len(constants.layout)):
            for col in range(len(constants.layout[row])):
                name = constants.layout[row][col]
                if name == constants.worktop:
                    self.__stations.append(Worktop(name, col, row))
                elif name == constants.hand_over:
                    self.__stations.append(Worktop(name, col, row))
                elif name == constants.dish_stack:
                    self.__stations.append(DishStack(name, col, row))
                elif name in constants.ingredient_sprites:
                    self.__stations.append(Drawer(name, col, row))
                elif name == constants.bin_shared:
                    self.__stations.append(Bin(name, col, row))
                elif name == constants.chop:
                    self.__stations.append(ChoppingBoard(name, col, row))
                elif name == constants.blender:
                    self.__stations.append(Blender(name, col, row))
                elif name == constants.pan:
                    self.__stations.append(Pan(name, col, row))
                elif name == constants.serve:
                    self.__stations.append(DeliveryCounter(name, col, row,
                                                         self.__service_board))
                elif name in constants.sprites:
                    self.__stations.append(Station(name, col, row))

    def clear(self):
        """empty every station of the kitchen"""
        for station in self.__stations:
            station.clear()

    def draw(self):
        """draw every station"""
        for station in self.__stations:
            station.draw()