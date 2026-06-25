# CS1010S AY2014/2015 Semester 1 
# Solutions for Practical Exam
#

# Problem 1
# ------------
def count_digits(n):
    digits = {}
    for digit in str(n):
        if int(digit) not in digits:
            digits[int(digit)] = 0
        digits[int(digit)] += 1
    return digits

def fib(n):
    a,b = 0,1
    for i in range(n):
        a,b = b,a+b
    return a

print("count_digits(1212121):"+str(count_digits(1212121)))
print("count_digits(1212333):"+str(count_digits(1212333)))
print("count_digits(12345):"+str(count_digits(12345))) 

def most_common_digit(n):
    digits = count_digits(n)
    highest = max(digits.values())
    result = []
    for digit in digits:
        if  digits[digit] == highest:
            result.append(digit)
    return result

print("fib(50):"+str(fib(50)))
print("most_common_digit(fib(50)):"+str(most_common_digit(fib(50))))
print("fib(60):"+str(fib(60)))
print("most_common_digit(fib(60)):"+str(most_common_digit(fib(60))))
print("fib(70):"+str(fib(70)))
print("most_common_digit(fib(70)):"+str(most_common_digit(fib(70))))
print("most_common_digit(1212121):"+str(most_common_digit(1212121)))
print("most_common_digit(12345):"+str(most_common_digit(12345)))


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


def count_high_psi(fname, n):
    def daily_avg_psi(fname):
        rows = read_csv(fname)
    
        # map header to index
        header = {}
        for i in range(len(rows[0])):
            header[rows[0][i]] = i
        
        del rows[0] # remove header
    
        NORTH = header['North']
    
        days = {}
    
        for row in rows:
            hourly_avg = sum(map(int,row[NORTH:NORTH+5]))/5
            day = (row[0], row[1], row[2])
            if day not in days:
                days[day] = []
            days[day].append(hourly_avg)
    
        for (day, readings) in days.items():
            days[day] = sum(readings)/len(readings)
        return days

    high_days = filter(lambda x:x > n, daily_avg_psi(fname).values())
    return len(tuple(high_days))

def avg_psi_naive(fname):
    rows = read_csv(fname)

    # map header to index
    header = {}
    for i in range(len(rows[0])):
        header[rows[0][i]] = i
    
    del rows[0] # remove header

    # accumulate readings for each location
    readings = ([], [], [], [], [])

    NORTH = header['North']

    for row in rows:
        for i in range(5):
            readings[i].append(row[NORTH+i])

    avg = []
    for r in readings:
        avg.append(sum(map(int, r))/len(r))

    return {'North': avg[0], 'South': avg[1], 'East': avg[2],
            'West': avg[3], 'Central': avg[3]}


def avg_psi(fname):
    rows = read_csv(fname)

    # map header to index
    header = {}
    for i in range(len(rows[0])):
        header[rows[0][i]] = i
    
    del rows[0] # remove header

    # each day contains a list of 4 entries
    # for each location.
    days = {}

    NORTH = header['North']
    SOUTH = header['South']
    EAST  = header['East']
    WEST  = header['West']
    CENTRAL = header['Central']

    for row in rows:
        day = (row[0], row[1], row[2])
        if day not in days:
            days[day] = [[], [], [], [], []]

        days[day][0].append(row[NORTH])
        days[day][1].append(row[SOUTH])
        days[day][2].append(row[EAST])
        days[day][3].append(row[WEST])
        days[day][4].append(row[CENTRAL])

    # compute daily average
    for loc in days.values():
        for i in range(len(loc)):
            loc[i] = sum(map(int, loc[i]))/len(loc[i])
    
    # compute average over history
    avg = [0]*5
    for i in range(5):
        avg[i] = sum(map(lambda x:x[i], days.values()))/len(days)

    return {'North': avg[0], 'South': avg[1], 'East': avg[2],
            'West': avg[3], 'Central': avg[4]}

print("count_high_psi('psi-2013.csv', 50):", count_high_psi('psi-2013.csv', 50))
#print("count_high_psi('psi-full.csv', 50):", count_high_psi('psi-full.csv', 50))
print("avg_psi('psi-2013.csv')", avg_psi('psi-2013.csv'))
print("avg_psi_naive('psi.csv')", avg_psi_naive('psi.csv'))
#print("avg_psi('psi-full.csv')", avg_psi('psi-full.csv'))
#print("avg_psi_naive('psi-full.csv')", avg_psi_naive('psi-full.csv'))

def rnd(d):
    for k in d:
        d[k] = float("%0.3f" % d[k])
    return d

# Problem 3
# ------------

class PowerSuit:
    def __init__(self, name, sockets):
        self.name = name
        self.mount_points = {}
        for part in sockets:
            self.mount_points[part] = None

    def mount(self, equipment, *sockets):
        for socket in sockets:
            if socket not in self.mount_points:
                return "No such mount point"
        
        if not type(equipment) == Equipment:
            return "Not mountable"
        
        if equipment.mounted != None:
            return "Already mounted on "+equipment.mounted.name

        for socket in sockets:
            if self.mount_points[socket] != None:
                return "Mount point occupied"
        
        if len(sockets) != equipment.size:
            return "Wrong number of mount points"

        for socket in sockets:
            self.mount_points[socket] = equipment
        equipment.mount(self)
        return equipment.name +" mounted on "+self.name

    def remove(self, socket):
        if socket not in self.mount_points:
            return "No such mount point"
        else:
            equipment = self.mount_points[socket]
            if equipment == None:
                return "Nothing to remove"
            for socket in self.mount_points:
                if self.mount_points[socket] == equipment:
                    self.mount_points[socket] = None
            equipment.unmount()
            return equipment.name +" removed"

    def activate(self, socket):
        if socket not in self.mount_points:
            return "No such mount point"
        else:
            equipment = self.mount_points[socket]
            if equipment == None:
                return "Nothing to activate"
            return equipment.name + " activated!"

    def sockets(self):
        result = {}
        for socket,equipment in self.mount_points.items():
            if equipment == None:
                result[socket] = "Empty"
            else:
                result[socket] = equipment.name
        return result

class Equipment:
    def __init__(self, name,*size):
        self.name = name
        self.mounted = None
        if size == ():
            self.size = 1
        else:
            self.size = size[0]

    def mount(self, suit):
        self.mounted = suit

    def unmount(self):
        self.mounted = None

# Ironman Mark II Armour
mark2 = PowerSuit("Mark 2", ["Left Arm", "Right Arm", "Boots"])
repulsor = Equipment("Repulsor Beam")

print("mark2.mount(Equipment(\"Flight Jet\",\"Boots\")):"+mark2.mount(Equipment("Flight Jet"),"Boots"))
print("mark2.mount(repulsor, \"Shoulder\"):"+mark2.mount(repulsor,"Shoulder"))
print("mark2.mount(repulsor, \"Left Arm\"):"+mark2.mount(repulsor, "Left Arm"))
print("mark2.mount(repulsor, \"Right Arm\"):"+mark2.mount(repulsor,"Right Arm"))
print("mark2.mount(Equipment(\"Repulsor Beam\"), \"Right Arm\"):"+mark2.mount(Equipment("Repulsor Beam"),"Right Arm"))
print("mark2.sockets():"+str(mark2.sockets()))
print("mark2.activate(\"Left Arm\"):"+mark2.activate("Left Arm"))
print("mark2.remove(\"Left Arm\"):"+mark2.remove("Left Arm"))
print("mark2.activate(\"Left Arm\"):"+mark2.activate("Left Arm"))
print("mark2.remove(\"Left Arm\"):"+mark2.remove("Left Arm"))
print("mark2.mount(repulsor, \"Left Arm\"):"+mark2.mount(repulsor, "Left Arm"))

# Ironman Armour Model 11
mark11 = PowerSuit("Model 11", ["Left Shoulder", "Right Shoulder", "Left Arm", "Right Arm", "Boots"])
print("mark11.mount(Equipment(\"Flight Jet\"),\"Boots\"):"+mark11.mount(Equipment("Flight Jet"),"Boots"))
print("mark11.mount(repulsor,\"Left Shoulder\"):"+mark11.mount(repulsor,"Left Shoulder"))
print("mark11.mount(Equipment(\"Chain Gun\"),\"Left Shoulder\"):"+mark11.mount(Equipment("Chain Gun"),"Left Shoulder"))
print("mark11.sockets():"+str(mark11.sockets()))
flamethrower = Equipment("Flamethrower")
print("mark11.mount(flamethrower,\"Right Arm\"):"+mark11.mount(flamethrower, "Right Arm"))
print("mark11.mount(Equipment(\"Repulsor Beam\", \"Left Arm\")):"+mark11.mount(Equipment("Repulsor Beam"),"Left Arm"))
print("mark11.sockets():"+str(mark11.sockets()))
print("mark11.mount(flamethrower,\"Right Arm\"):"+mark11.mount(flamethrower,"Right Arm"))
print("mark11.activate(\"Boots\"):"+mark11.activate("Boots"))
print("mark11.activate(\"Right Shoulder\"):"+mark11.activate("Right Shoulder"))
launcher = Equipment("Rocket Lancher",2)
print("mark11.mount(launcher, \"Right Shoulder\"):"+mark11.mount(launcher, "Right Shoulder"))
print("mark11.activate(\"Right Shoulder\"):"+mark11.activate("Right Shoulder"))
print("mark11.remove(\"Left Shoulder\"):"+mark11.remove("Left Shoulder"))
print("mark11.mount(launcher, \"Left Shoulder\", \"Right Shoulder\"):"+mark11.mount(launcher, "Left Shoulder", "Right Shoulder"))
print("mark11.activate(\"Right Shoulder\"):"+mark11.activate("Right Shoulder"))
print("mark11.sockets():"+str(mark11.sockets()))


#################
# Private Tests #
#################

# 1. Basic functions: mount, activate, socket
def test_mount():
    mark0 = PowerSuit("Mark 0", ["Left Arm", "Right Arm"])
    eq1 = Equipment("eq1")
    
    result = []
    result.append(mark0.mount(eq1, "Left Arm"))
    result.append(mark0.activate("Left Arm"))
    return result

print("test_mount():", test_mount() == ['eq1 mounted on Mark 0', 'eq1 activated!'])

# 2. Basic functions: mount, activate, socket
def test_socket():
    mark0 = PowerSuit("Mark 0", ["Left Arm", "Right Arm"])
    eq1 = Equipment("eq1")
    
    result = []
    mark0.mount(eq1, "Left Arm")
    mark0.activate("Left Arm")
    result.append(mark0.sockets())
    return result

print("test_socket():",test_socket() == [{'Left Arm': 'eq1', 'Right Arm': 'Empty'}])

# 3. Basic function: remove test
def test_remove():
    mark0 = PowerSuit("Mark 0", ["Left Arm", "Right Arm"])
    eq1 = Equipment("eq1")
    
    result = []
    mark0.mount(eq1, "Left Arm")
    result.append(mark0.remove("Left Arm"))
    result.append(mark0.sockets())
    return result

print("test_remove():",test_remove() == [  'eq1 removed', {'Left Arm': 'Empty', 'Right Arm': 'Empty'}])

# 4. Test handling invalid remove
def test_bad_remove():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm"])
    result = []
    result.append(mark1.mount(Equipment("eq1")))
    result.append(mark1.remove("Head"))
    result.append(mark1.remove("Right Arm"))
    result.append(mark1.remove("Left Arm"))
    result.append(mark1.remove("Left Arm"))
    return result 

print("test_bad_remove():",test_bad_remove() == ['Wrong number of mount points', 'No such mount point', 'Nothing to remove', 'Nothing to remove', 'Nothing to remove'])

# 5. Test handling of invalid activate
def test_bad_activate():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm"])
    result = []
    result.append(mark1.mount(Equipment("eq1")))
    result.append(mark1.activate("Head"))
    result.append(mark1.activate("Right Arm"))
    result.append(mark1.remove("Left Arm"))
    result.append(mark1.activate("Left Arm"))
    return result

print("test_bad_activate():",test_bad_activate() == \
['Wrong number of mount points', 'No such mount point', 'Nothing to activate', 'Nothing to remove', 'Nothing to activate'])


# 6. Test handling of invalid mount (single socket eg)
def test_bad_mount():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm", "Right Leg"])
    eq1 = Equipment("eq1")
    result = []
    result.append(mark1.mount(eq1, "Head"))
    result.append(mark1.mount(mark1, "Left Arm"))
    result.append(mark1.mount("Bad EQ", "Left Arm"))
    result.append(mark1.mount(eq1, "Left Arm"))
    result.append(mark1.mount(eq1, "Right Arm"))
    result.append(mark1.mount(Equipment("foo"), "Left Arm"))
    result.append(mark1.sockets())
    return result

print("test_bad_mount():",test_bad_mount() == \
['No such mount point', 'Not mountable', 'Not mountable', 'eq1 mounted on Mark 1', 'Already mounted on Mark 1', 'Mount point occupied', {'Left Arm': 'eq1', 'Right Leg': 'Empty', 'Right Arm': 'Empty'}])

# 7. Test multi-socket eg
def test_multi_socket():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm", "Boots", "Left Leg", "Right Leg"])
    eq2 = Equipment("eq2", 2)
    mark1.mount(Equipment("eq"), "Boots")
    result = []
    result.append(mark1.mount(eq2, "Boots", "Head"))
    result.append(mark1.mount(eq2, "Left Arm", "Boots"))
    result.append(mark1.mount(eq2, "Left Arm"))
    result.append(mark1.mount(eq2, "Left Arm", "Right Arm", "Left Leg"))
    result.append(mark1.mount(eq2, "Left Arm", "Right Arm"))
    result.append(mark1.activate("Left Arm")) 
    return result

print("test_multi_socket():",test_multi_socket() == \
['No such mount point', 'Mount point occupied', 'Wrong number of mount points', 'Wrong number of mount points', 'eq2 mounted on Mark 1', 'eq2 activated!', ])

# 8. Test multi-socket eg
def test_multi_socket_activate():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm", "Boots", "Left Leg", "Right Leg"])
    eq2 = Equipment("eq2", 2)
    mark1.mount(Equipment("eq"), "Boots")
    result = []
    result.append(mark1.mount(eq2, "Boots", "Head"))
    result.append(mark1.mount(eq2, "Left Arm", "Boots"))
    result.append(mark1.mount(eq2, "Left Arm"))
    result.append(mark1.mount(eq2, "Left Arm", "Right Arm", "Left Leg"))
    result.append(mark1.mount(eq2, "Left Arm", "Right Arm"))
    result.append(mark1.activate("Left Arm"))
    result.append(mark1.activate("Right Arm"))
    return result

print("test_multi_socket_activate():",test_multi_socket_activate() == \
['No such mount point', 'Mount point occupied', 'Wrong number of mount points', 'Wrong number of mount points', 'eq2 mounted on Mark 1', 'eq2 activated!', 'eq2 activated!' ])

# 9. Test multi-socket remove
def test_multi_socket_remove():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm", "Boots", "Left Leg", "Right Leg"])
    eq2 = Equipment("eq2", 2)
    mark1.mount(Equipment("eq"), "Boots")
    result = []
    mark1.mount(eq2, "Boots", "Head")
    mark1.mount(eq2, "Left Arm", "Boots")
    mark1.mount(eq2, "Left Arm")
    mark1.mount(eq2, "Left Arm", "Right Arm", "Left Leg")
    mark1.mount(eq2, "Left Arm", "Right Arm")
    mark1.activate("Left Arm")
    mark1.activate("Right Arm")
    result.append(mark1.remove("Left Arm"))
    result.append(mark1.sockets())
    result.append(mark1.remove("Right Arm"))
    return result

print("test_multi_socket_remove():",test_multi_socket_remove() == \
['eq2 removed', {'Left Arm': 'Empty', 'Right Leg': 'Empty', 'Right Arm': 'Empty', 'Left Leg': 'Empty', 'Boots': 'eq'}, 'Nothing to remove'])


# 10. Test handling of error precedence
def test_error():
    mark1 = PowerSuit("Mark 1", ["Left Arm", "Right Arm", "Boots", "Left Leg", "Right Leg"])
    eq1 = Equipment("eq1")
    eq2 = Equipment("eq2", 2)
    eq4 = Equipment("eq4", 4)
    result = []
    mark1.mount(eq1, "Boots")
    result.append(mark1.mount(eq2, "Head", "Right Arm", "Left Arm") == 'No such mount point')
    result.append(mark1.mount(eq2, "Boots", "Head") == 'No such mount point')
    result.append(mark1.mount(eq1, "Boots", "Head") == 'No such mount point')
    result.append(mark1.mount(mark1, "Left Arm", "Head") == 'No such mount point')
    result.append(mark1.mount(mark1, "Boots") == 'Not mountable')
    result.append(mark1.mount("Booster", "Left Arm") == 'Not mountable')
    result.append(mark1.mount(eq1, "Boots") == 'Already mounted on Mark 1')
    result.append(mark1.mount(eq1, "Left Arm", "Right Arm") == 'Already mounted on Mark 1')
    result.append(mark1.mount(Equipment("foo"), "Boots") == 'Mount point occupied')
    result.append(mark1.mount(eq2, "Left Arm", "Boots") == 'Mount point occupied')
    result.append(mark1.mount(eq2, "Left Arm", "Right Arm", "Boots") == 'Mount point occupied')
    result.append(mark1.mount(eq2, "Boots") == 'Mount point occupied')
    result.append(mark1.mount(eq2, "Left Arm") == 'Wrong number of mount points')
    result.append(mark1.mount(Equipment("foo"), "Left Arm", "Right Arm") == 'Wrong number of mount points')
    result.append(mark1.mount(eq2, "Left Arm", "Right Arm", "Left Leg", "Right Leg") == 'Wrong number of mount points')
    result.append(mark1.mount(eq4, "Left Arm", "Right Arm", "Left Leg", "Right Leg") == 'eq4 mounted on Mark 1')
    return result

print("test_error():",test_error() == \
[True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True])


# ------------                                
# Problem 4
# ------------
def staircases(n):
    results = []

    def helper(state, height, left):
        if left == 0: # No blocks left
            results.append(state)
            return 
        elif height > left: # Too few blocks left
            return
        elif left-height <= height:
            results.append(state+(left,))
            return

        # Add another step
        for blocks in range(left, height-1,-1):
            helper(state + (blocks,), blocks+1, left-blocks)

    helper((),1,n)
    results = list(filter(lambda x: len(x)>1,results))
    return results

print("staircases(2) : "+str(staircases(2)))
print("staircases(3) : "+str(staircases(3)))
print("staircases(4) : "+str(staircases(4)))
print("staircases(5) : "+str(staircases(5)))
print("staircases(6) : "+str(staircases(6)))
print("staircases(7) : "+str(staircases(7)))
print("staircases(8) : "+str(staircases(8)))

def pyramids(n):
    results = []

    def helper(state, height, before, total, left):
        if total == left: # Even symmetric
            right = list(state)
            right.reverse()
            results.append(state+tuple(right))
            return 
        elif before == left: # Odd Symmetric
            right = list(state[:-1])
            right.reverse()
            results.append(state+tuple(right))
            return 
        elif left < before: # Too few blocks left.
            return 

        # Add another step
        for blocks in range(height,left+1):
            helper(state + (blocks,), blocks+1, total, total+blocks, left-blocks)

    helper((),1,0,0,n)
    results = list(filter(lambda x: len(x)>1,results))
    return results

print("pyramids(2) : "+str(pyramids(2)))
print("pyramids(3) : "+str(pyramids(3)))
print("pyramids(4) : "+str(pyramids(4)))
print("pyramids(5) : "+str(pyramids(5)))
print("pyramids(6) : "+str(pyramids(6)))
print("pyramids(7) : "+str(pyramids(7)))
print("pyramids(8) : "+str(pyramids(8)))

