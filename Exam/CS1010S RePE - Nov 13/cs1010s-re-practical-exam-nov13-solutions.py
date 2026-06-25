# CS1010S AY2013/2014 Semester 1 
# Solutions for Make Up Practical Exam
#

# Problem 1
# ------------
#
def odd_position_digits(num):
    chars = str(num)
    result = ""
    for i in range(len(chars)):
        if i%2==0:
            result +=chars[i]
    return int(result)
        
print("odd_position_digits(123456789) =>",odd_position_digits(123456789))
print("odd_position_digits(1234567890) =>",odd_position_digits(1234567890))
print("odd_position_digits(1122334455) =>",odd_position_digits(1122334455))
print("odd_position_digits(183654729) =>",odd_position_digits(183654729))
print("odd_position_digits(987654321) =>",odd_position_digits(987654321))
print("odd_position_digits(123) =>",odd_position_digits(123))

def reverse_even(num):
    chars = str(num)
    result = ""
    for i in range(len(chars)):
        if i%2==0:
            result +=chars[i]
        elif len(chars)%2 ==0:
            result +=chars[len(chars)-i]
        else:
            result +=chars[len(chars)-i-1]
    return int(result)
    
print("reverse_even(123456789) =>",reverse_even(123456789))
print("reverse_even(1234567890) =>",reverse_even(1234567890))
print("reverse_even(1122334455) =>",reverse_even(1122334455))
print("reverse_even(183654729) =>",reverse_even(183654729))
print("reverse_even(987654321) =>",reverse_even(987654321))
print("reverse_even(123) =>",reverse_even(123))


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
    venues = read_csv(file)
#['ModuleCode', 'ClassNo', 'LessonType', 'DayCode', 'DayText', 'StartTime', 'EndTime', 'Venue', 'AcadYear', 'Semester', 'LastModified', 'LastModified_js', 'isDelete']
#4 DayText
#5 StartTime
#6 EndTime
#7 Venue
    del venues[0] # Remove header
    venue_list = []
    for row in venues:
        if row[7] not in venue_list:
            venue_list.append(row[7])
    return len(venue_list)


print("available_venues(\"timetable1.csv\") =>",available_venues("timetable1.csv"))
print("available_venues(\"timetable2.csv\") =>",available_venues("timetable2.csv"))
#print("available_venues(\"timetable-full.csv\") =>",available_venues("timetable-full.csv"))

# Computing the occupancy.
#def venue_occupancy(file):
#    def return_hours(startTime,endTime):
#        s_hours = startTime//100
#        s_min = startTime%100
#        e_hours = endTime//100
#        e_min = endTime%100
#        return (e_hours*60+e_min-s_hours*60-s_min)/60
    
#    venues = read_csv(file)
#['ModuleCode', 'ClassNo', 'LessonType', 'DayCode', 'DayText', 'StartTime', 'EndTime', 'Venue', 'AcadYear', 'Semester', 'LastModified', 'LastModified_js', 'isDelete']
#4 DayText
#5 StartTime
#6 EndTime
#7 Venue

#    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

    # Count total number of occupancy hours during weekdays between 800 and 1700.
#    del venues[0] # Remove header

#    venue_dict = {}
#    for row in venues: 
#        if row[7] not in venue_dict:
#            venue_dict[row[7]] = 0
#        startTime = int(row[5])
#        endTime = int(row[6])
#        if row[4] in days and startTime >=800 and endTime <=1700:
#            venue_dict[row[7]] += return_hours(startTime,endTime)

    # Compute average occupancy
#    maxOccupancy = 5*(17-8)
#    for venue in venue_dict:
#        venue_dict[venue] /= maxOccupancy
#    return sum(venue_dict.values())/len(venue_dict)

def venue_occupancy(filename):
    """Assume datafile has no overlap"""
    def make_hrs(time):
        hrs = time // 100
        mins = (time % 100) / 60
        return hrs + mins
    
    # data file indices
    DAY = 3
    START = 5
    END = 6
    VENUE = 7
    # 800-1700 dat
    DAY_START = 8
    DAY_END = 17
    
    data_rows = read_csv(filename)[1:]
    venue_hours_dict = {}
    for r in data_rows:
        venue = r[VENUE]
        start = make_hrs(int(r[START]))
        end = make_hrs(int(r[END]))
        day = int(r[DAY])
        if venue not in venue_hours_dict:
            venue_hours_dict[venue] = 0
        if day > 5 or start > DAY_END or end < DAY_START:
            continue
        start = max(start, DAY_START)
        end = min(end, DAY_END)
        venue_hours_dict[venue] += end - start
    total_hours = 5 * (DAY_END - DAY_START)  * len(venue_hours_dict)
    occupied_hours = sum(venue_hours_dict.values())
    return occupied_hours / total_hours

print("venue_occupancy(\"timetable1.csv\") =>",venue_occupancy("timetable1.csv"))
print("venue_occupancy(\"timetable2.csv\") =>",venue_occupancy("timetable2.csv"))
#print("venue_occupancy(\"timetable-full.csv\") =>",venue_occupancy("timetable-full.csv"))
#print("venue_occupancy(\"timetable-zero.csv\") =>",venue_occupancy("timetable-zero.csv"))
#print("venue_occupancy(\"timetable-one.csv\") =>",venue_occupancy("timetable-one.csv"))



# Problem 3
# ------------
# This is very similar to the polling station question Except that
# there's a need to create a new Person object to keep track of 
# who has done what. 
class IPPT:
    def __init__(self):
        self.stations = []

    def add_station(self,name,num):
        station = Station(name,self,num)
        self.stations.append(station)
        return station

    def left(self):
        count = 0
        for station in self.stations:
            count += station.count()
        return count

    def num_station(self): # Helper
        return len(self.stations)

    def next_station(self,station): # Helper
        index = 0
        for i in range(len(self.stations)):
            if self.stations[i] == station:
                index = i+1
                break
        index = index%len(self.stations)
        return self.stations[index]

class Station:
    def __init__(self, name, ippt, num):
        self.ippt = ippt
        self.name = name
        self.people = []
        for i in range(num):
            self.people.append(Person())
        
    def complete(self,num):
        finish = num
        doneGroup = []
        nextGroup = []
        if num > len(self.people):
            finish = len(self.people)
        for i in range(finish):
            self.people[i].do(self.name)
            doneGroup.append(self.people[i])
            if not self.people[i].is_done(self.ippt.num_station()):
                nextGroup.append(self.people[i])
                
        for person in doneGroup: # Remove those who completed.
            self.people.remove(person)
        self.ippt.next_station(self).send(nextGroup)

    def count(self):
        return len(self.people)

    def send(self,people):
        self.people.extend(people)

class Person:
    def __init__(self):
        self.done = []

    def do(self,station):
        self.done.append(station)

    def is_done(self,num):
        return num == len(self.done)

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
