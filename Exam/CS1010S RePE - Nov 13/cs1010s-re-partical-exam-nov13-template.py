# CS1010S AY2013/2014 Semester 1
# Solutions for Make Up Practical Exam
#

# Problem 1
# ------------
#
def odd_position_digits(num):
    pass

def reverse_even(num):
    pass


# Problem 2
# ------------
import csv
def read_csv(csvfilename):
    """
    Reads a csv file and returns a list of list
    containing rows in the csv file and its entries.
    """
    rows = []

    with open(csvfilename) as csvfile:
        file_reader = csv.reader(csvfile)
        for row in file_reader:
            rows.append(row)
    return rows

# This is the warm up exercise.
def available_venues(file):
    pass


print("available_venues(\"timetable1.csv\") =>",available_venues("timetable1.csv"))
print("available_venues(\"timetable2.csv\") =>",available_venues("timetable2.csv"))


def venue_occupancy(filename):
    pass

print("venue_occupancy(\"timetable1.csv\") =>",venue_occupancy("timetable1.csv"))
print("venue_occupancy(\"timetable2.csv\") =>",venue_occupancy("timetable2.csv"))



# Problem 3
# ------------
# This is very similar to the polling station question Except that
# there's a need to create a new Person object to keep track of
# who has done what.
class IPPT:
    pass

class Station:
    pass

class Person:
    pass

ippt2013 = IPPT()

chin_up = ippt2013.add_station("chin up",10)
sit_up = ippt2013.add_station("sit up",10)
sbj = ippt2013.add_station("broad jump",10)

print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("chin_up.complete(5)")
chin_up.complete(5)

print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("sit_up.complete(10)")
sit_up.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("sbj.complete(10)")
sbj.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("chin_up.complete(10)")
chin_up.complete(10)

print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("sit_up.complete(10)")
sit_up.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("sbj.complete(10)")
sbj.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("chin_up.complete(10)")
chin_up.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("sit_up.complete(10)")
sit_up.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("sbj.complete(10)")
sbj.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())

print("chin_up.complete(10)")
chin_up.complete(10)
print("ippt2013.left() =>",ippt2013.left())
print("chin_up.count() =>",chin_up.count())
print("sit_up.count() =>",sit_up.count())
print("sbj.count() =>",sbj.count())
