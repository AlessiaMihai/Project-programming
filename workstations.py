from station import Station
"""this file will contain all the workstations and are subclasses of Station"""
class Wall(Station):
    """this is a subclass of station, it is the wall of the dividing counter so it holds nothing and does nothing"""
    pass
class Worktop(Station):
    """this is a subclass of station, it is the free worktop and it can hold one dish"""
    pass

class HandOver(Worktop):
    """it works like a surface but both chefs can reach it"""
    pass
