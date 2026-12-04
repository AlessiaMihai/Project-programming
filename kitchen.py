import constants
from station import Station

class Kitchen:
    """this class builds and holds very station of the kitchen"""
    def __init__(self):
        self.stations = []
        self.create_station() #it executes the method

    def create_station(self):
        """read where the station is and it creates it"""
        for row in range(len(constants.layout)):
            for col in range(len(constants.layout[row])):
                name = constants.layout[row][col]
                if name in constants.sprites:
                    self.stations.append(Station(name, col, row))

    def draw(self):
        """draw every station"""
        for station in self.stations:
            station.draw()