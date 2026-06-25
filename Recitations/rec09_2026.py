#
#
# Recitation #9
#
########################################################################
# Q1
# inheritate from the object class 
print("##### Q1 ####")

class Food(object):
    over_all = 888
    #   this is also an attribute to each object created -- unlike JAVA
 
    def __init__(selff, name, nutrition, good_until):
        selff.name = name
        selff.nutrition = nutrition
        selff.good_until = good_until
        selff.age = 0

    def sit_there(self, time): 
        self.age += time

    def eat(self):
        if self.age <= self.good_until:
            return self.nutrition
        else:
            return 0
    def printing(self):
        #return True
        print("something", self.age)

#carrot, draw a frame
FR = Food("Fried_Rice", 50, 40)
Carrot = Food("Carrot", 20, 10)
Carrot.over_all = 20 # this is now local -- nothing to do with the global
print(FR.over_all) # which is the global one
Food.over_all = 80 # this affects what FR see too but not Carrot

print(FR.eat())   # list.append("a") style of calling function
FR.sit_there(10)  # there is a parameter missing? No, self is put in there
print(FR.eat())
FR.sit_there(10)
print(FR.eat())
FR.sit_there(10)
print(FR.eat())
FR.sit_there(10)
print(FR.eat())
FR.sit_there(10)
print(FR.eat())
FR.sit_there(10)
print(FR.eat())
FR.sit_there(10)
print(FR.eat())


####################################################################
#
#   Q2
#
#
print("##### Q2 ####")

class AgedFood(Food):
    def __init__(self, name, nutrition, good_until, good_after):
        # self.name = name
        # self.nutrition = nutrition
        # self.good_until = good_until
        # the above 3 linse are replaced by the following 1 line 
        super().__init__(name, nutrition, good_until) # the naive way is not good,
                                # because duplication is a problem in CS
        self.good_after = good_after

    def sniff(self):
        return self.age >= self.good_after

    def eat(self):
        if self.sniff():
            return super().eat()
        else:
            return 0

cheese = AgedFood("cheese", 20, 40, 15)
print("cheese")
print(cheese.eat())
cheese.sit_there(10)
print(cheese.eat())
cheese.sit_there(10)
print(cheese.eat())
cheese.sit_there(10)
print(cheese.eat())
cheese.sit_there(10)
print(cheese.eat())
cheese.sit_there(10)
print(cheese.eat())
cheese.sit_there(10)
print(cheese.eat())
cheese.sit_there(10)

####################################################################
#
#   Q3
#
#
print("##### Q3 ####")
class VendingMachine(object):
    def __init__(self, name, nutrition, good_until):
        self.name = name
        self.nutrition = nutrition
        self.good_until = good_until
        self.age = 0

    def sit_there(self, time):  
        self.age += time/2

    def sell_food(self):
        f = Food(self.name, self.nutrition, self.good_until)
        f.age = self.age # the age is starting from here for the dispense food
        return f

carrot_machine = VendingMachine("carrot machine", 20, 40)
carrot_machine.sit_there(10)
carrot = carrot_machine.sell_food()
print(carrot.eat(), carrot.age) # 20
carrot.sit_there(10) # time 15
print(carrot.eat()) # 20
carrot.sit_there(10) # time 25
print(carrot.eat())  # 20
carrot.sit_there(10) # time 35
print(carrot.eat(), carrot.age)  # 20
carrot.sit_there(10)  # time 45
print(".....end...")
print(carrot.eat(), carrot.age)  
carrot.sit_there(10)
print(carrot.eat())
carrot.sit_there(10)
print(carrot.eat())
carrot.sit_there(10)

####################################################################
#
#   Q4
#
#
print("##### Q4 ####")

class Food(object):
    created = []   # #1 change
    def __init__(self, name, nutrition, good_until):
        self.name = name
        self.nutrition = nutrition
        self.good_until = good_until
        self.age = 0
        Food.created.append(self)   # #2 change

    @classmethod    # #3 change
    def sit_there(cls, time): 
        for food in cls.created:   #  #3 change
            food.age += time       #  #3 change

    def eat(self):
        if self.age <= self.good_until:
            return self.nutrition
        else:
            return 0
    
    def get_age(self):
        return self.age

FR = Food("Fried_Rice", 50, 40)
Food.sit_there(10)
Carrot = Food("Carrot", 20, 10)
Food.sit_there(20)
print( FR.get_age(), Carrot.get_age())

####################################################################
#
#   Q5
#
#
print("##### Q5 ####")

### version #1 using system map
def mapb(f, lsts):
    if len(lsts)==0  or len(lsts[0])==0: # (  (), (), () )
        return ()
    else:
        item = tuple( map(lambda x:x[0], lsts) )
        rest = tuple( map(lambda x:x[1:], lsts) )
        return ( f(*item), ) + mapb(f, rest)

print("")
print("#3")    
print("own implementation of map with similar behavior to builtin one:", \
       mapb(lambda x,y,z:(z, x+y), ((1,2,3),(4,5,6), ('first', 'second', 'third'))))
print("it works normally:", mapb(lambda x: x+2, ((1,2,3),)))
print("it works till finished first tuple:", mapb(lambda x,y,z:(z, x+y), ((1,2,3),(4,5,6), ('first', 'second', 'third', "fourth"))))
print("another working eg:", mapb(lambda x,y,z,w:(z, x+y, w+x),
                                  ((1,2,3,11),(4,5,6,99), ('first', 'second', 'third', 'fourth'), (7,8,9,10))))

# version #2 not using system map - may need to run with idle as PythonTutor does not work due to memory limit
def mapb(f, lsts):
    if len(lsts)==0 or len(lsts[0])==0: # (  (), (), () )
        return ()
    elif len(lsts)==1:
        return (f(lsts[0][0]),) + mapb(f, (lsts[0][1:],) )
    else:
        item = mapb(lambda x:x[0], (lsts,) )
        rest = mapb(lambda x:x[1:], (lsts,) )
        return ( f(*item), ) + mapb(f, rest)

print("")
print("#4")    
print("own implementation of map with similar behavior to builtin one:", \
       mapb(lambda x,y,z:(z, x+y), ((1,2,3),(4,5,6), ('first', 'second', 'third'))))
print("it works normally:", mapb(lambda x: x+2, ((1,2,3),)))
print("it works till finished first tuple:", mapb(lambda x,y,z:(z, x+y), ((1,2,3),(4,5,6), ('first', 'second', 'third', "fourth"))))
print("another working eg:", mapb(lambda x,y,z,w:(z, x+y, w+x),
                                  ((1,2,3,11),(4,5,6,99), ('first', 'second', 'third', 'fourth'), (7,8,9,10))))



# this is homework
def mapb(f, *lsts):
    pass

print("")
print("#5 -- Homework")    
print("own implementation of map with similar behavior to builtin one:", \
       mapb(lambda x,y,z:(z, x+y), (1,2,3),(4,5,6), ('first', 'second', 'third')))
print("it works normally:", mapb(lambda x: x+2, (1,2,3)))
print("it works till finished first tuple:", mapb(lambda x,y,z:(z, x+y), (1,2,3),(4,5,6), ('first', 'second', 'third', "fourth")))
print("another working eg:", mapb(lambda x,y,z,w:(z, x+y, w+x),
                                  (1,2,3,11),(4,5,6,99), ('first', 'second', 'third', 'fourth'), (7,8,9,10)))






