from hungry_games import *

# Problem 1 & 2
class Thing:
    def __init__(self, name):
        self.name = name
        self.owner = None
        self.place = None

    def __is_owned(self):
        return self.owner is not None
    
    def get_owner(self):
        return self.owner
    
    def get_name(self):
        return self.name
    
    def get_place(self):
        return self.place


def test1():
    beng = Person("beng", 100, 0)
    stone = Thing('stone')
    print(stone.owner)
    print(stone.get_owner())
    print(stone._Thing__is_owned())
    stone.owner = beng
    print(stone.get_owner())
    print(stone._Thing__is_owned())
test1()

def test2():
    beng = Person("beng", 100, 0)
    base = Place('base')
    stone = Thing('stone')
    stone2 = Thing('Stone')
    stone2.owner = beng
    stone2.place = base # a Place object whose name is 'base'
    print(stone.owner)
    print(stone.get_owner())
    print(stone.is_owned())
    print(stone.get_name())
    print(stone.place)
    print(stone.get_place())
    print(stone2.get_owner())
    print(stone2.is_owned())
    print(stone2.place)
    print(stone2.get_place())
#test2()
