from station import Station
"""this file will contain all the workstations and are subclasses of Station"""
class Wall(Station):
    """this is a subclass of station, it is the wall of the dividing counter so it holds nothing and does nothing"""
    pass
class Worktop(Station):
    """this is a subclass of station, it is the free worktop
    It picks up, leave our pour a dish depending on what it holds"""
    def interact (self, chef):
        carried = chef.held_dish

        if carried is None:
            if self.content is not None:
                chef.pick_up(self.take())

        elif self.content is None: #i have a dish and the surface has nothing
            self.put(chef.drop())
        else: #i have a dish y and there is another dish on the surface
            if not carried.is_empty():
                carried.put_into(self.content)






class HandOver(Worktop):
    """it works like a surface but both chefs can reach it"""
    pass
