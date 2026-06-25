#******************************************************
#*
#*  CS1010S Practical Exam
#*  AY2015/2016, Semester 1
#*  Name: <fill in your name here>
#*
#*
#*  This template is to be used if Coursemology fails.
#*  Otherwise, answers should be uploaded to IVLE
#*  directly. 
#*
#******************************************************

###
### Question 1
###

### Your answer here.
def count_char(char, sentence):
    sentence = sentence.lower()
    count = 0
    for s in sentence:
        if s == char.lower():
            count += 1
    return count

## or the one-line answer
def count_char(char, sentence):    
    return len(list(filter(lambda x:x == char.lower(), sentence.lower())))

def char_count(num, sentence):
    # build dictionary
    d = {}
    for s in sentence.lower():
        if s not in d:
            d[s] = 0
        d[s] += 1

    out = list(map(lambda x:x[0], filter(lambda x:x[1] == num, d.items())))
    out.sort()
    return out

# Tests
sentence = 'The quick brown fox jumps over the lazy dog.'

def test_q1a():
    print(count_char('e', sentence ))
    print(count_char('t', sentence ))
    print(count_char('7', sentence ))

def test_q1b():
    print(char_count(5, sentence))
    print(char_count(4, sentence))
    print(char_count(2, sentence))

# Uncomment to test question 1
#test_q1a()
#test_q1b()

# Private test
p_sentence = 'She sElls SeasHells on the Seashore'
print(count_char('F', sentence ) == 1)
print(count_char('S', p_sentence) == 8)
print(count_char(' ', p_sentence) == 5)
print(count_char('e', p_sentence) == 7)
print(count_char('', sentence ) == 0)

print(char_count(0, sentence) == [])
print(char_count(1, p_sentence) == ['n', 'r', 't'])
print(char_count(8, p_sentence) == ['s'])
###
### Question 2
###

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

### Your answer here.
def get_route_info(src_city, src_country, dst_city, dst_country,\
        routes_file_name):

    data = read_csv(routes_file_name)[1:]    

    # filter the routes
    routes = list(filter(lambda x: x[2] == src_city and\
                                   x[3] == src_country and\
                                   x[5] == dst_city and\
                                   x[6] == dst_country, data))
    # build the dictionary
    result = {}
    for route in routes:
        if route[0] in result:
            result[route[0]].append(route[-1])
        else:
            result[route[0]] = [route[-1]]
    return result

def get_airline_equipment_info(airline_name, routes_file_name):
    data = read_csv(routes_file_name)[1:]    

    # filter specific airline
    airline_routes = filter(lambda x: x[0] == airline_name, data)

    # build dictionary for each model
    route_aircraft_map = {}    
    for route in airline_routes:
        route_obj = (tuple(route[1:7])) 
        if route_obj in route_aircraft_map:
            route_aircraft_map[route_obj].append(route[-1])
        else:
            route_aircraft_map[route_obj] = [route[-1]]

    total_routes = len(route_aircraft_map)

    # build result dictionary
    result = {}
    for aircraft_lst in route_aircraft_map.values():
        for aircraft in aircraft_lst:
            if aircraft in result:
                result[aircraft] += 1
            else:
                result[aircraft] = 1

    # compute percentage
    for aircraft in result:
        result[aircraft] = (result[aircraft]/total_routes)*100
    return result

# Tests
def test_q2a():
    print("Singapore -> Dubai")
    print(get_route_info("Singapore", "Singapore", "Dubai", "United Arab Emirates",\
            "airline_routes.csv"))

    print("Singapore -> Melbourne")
    print(get_route_info("Singapore", "Singapore", "Melbourne", "Australia",\
            "airline_routes.csv"))

def test_q2b():
    print("AirAsia Airlines")
    print(get_airline_equipment_info("AirAsia", "airline_routes.csv"))

    print("SilkAir")
    print(get_airline_equipment_info("SilkAir", "airline_routes.csv"))

# Uncomment to test question 2
#test_q2a()
#test_q2b()
def _to_set(dic):
    for key in dic:
        lst = dic[key]
        dic[key] = set(lst)

    return dic

print(get_route_info("Singapore", "Singapore", "Colombo", "Sri Lanka", "airline_routes.csv")) ==
_to_set({'Oman Air': ['A318 (sharklets)'], 'SriLankan Airlines': ['A320-100/200', 'A321-100/200'], 'L': ['A320-100/200'], 'Cathay Pacific': ['777-300'], 'Singapore Airlines': ['A330-300']})

def round_off(d):
    for i in d:
        d[i] = round(d[i], 2)
    return d

print(round_off(get_airline_equipment_info("Singapore Airlines", "airline_routes.csv")) ==
      round_off({'A320-100/200': 30.660377358490564, 'A380-800': 10.377358490566039, '777-200': 19.81132075471698, '777-300': 6.60377358490566, 'EMB 190 / EMB 195': 0.9433962264150944, '767-300': 1.8867924528301887, 'A319': 20.28301886792453, 'A320 (sharklets)': 0.4716981132075472, '737-300': 0.4716981132075472, '737-800': 11.320754716981133, 'A330-300': 27.358490566037734, '737-500': 0.4716981132075472, '777-300ER': 21.69811320754717}))
print(round_off(get_airline_equipment_info("British Airways", "airline_routes.csv")) ==
      round_off({'MD-80': 0.9140767824497258, 'ERJ 140': 0.18281535648994515, '757-200': 0.7312614259597806, '737-700': 0.18281535648994515, '2000': 1.0968921389396709, '737': 0.3656307129798903, '767': 8.775137111517367, 'A318': 0.18281535648994515, '777-300': 0.18281535648994515, 'Avro RJ85': 0.7312614259597806, '757': 2.010968921389397, 'MD-83': 0.7312614259597806, '747-8F': 0.18281535648994515, 'Jetstream 31': 1.4625228519195612, 'EMB 190 / EMB 195': 5.850091407678245, '737-300': 2.9250457038391224, '747-400': 9.87202925045704, '787-8': 1.4625228519195612, '328JET': 4.021937842778794, 'A330-300': 2.5594149908592323, 'A320-100/200': 25.776965265082268, 'A380-800': 1.0968921389396709, 'A321-100/200': 12.065813528336381, 'A319': 25.776965265082268, 'Do 328': 0.3656307129798903, 'A340-300': 0.5484460694698354, 'DHC-8-400 Dash 8Q': 0.3656307129798903, '777': 21.023765996343695, 'A340-600': 1.0968921389396709, '737-400': 12.431444241316271, 'A340-200': 0.18281535648994515, '767-300': 5.484460694698354, 'ERJ 145': 0.5484460694698354, '737-800': 2.376599634369287, 'EMB 170 / EMB 175': 5.484460694698354, 'CRJ 700': 0.3656307129798903}))
###
### Question 3
###

### Your answer here.
class Thing:
    def __init__(self, name, mass):
        self.name = name
        self.mass = mass
        self.shrinked = [] #list to store [shrink, timer] pairs

    def get_name(self):
        return self.name

    def get_mass(self):
        m = self.mass
        # reduce mass according to which shrinkray
        # has shruk this
        for i in self.shrinked:
            m /= i[0].get_mass()
        return m

    def wait_for(self, time):
        # reduce each timer
        for i in self.shrinked:
            i[1] -= time

        # filter out all those which time expired
        clear = list(filter(lambda x:x[1] <= 0, self.shrinked))
        self.shrinked = list(filter(lambda x:x[1] > 0, self.shrinked))

        if clear:
            # update the shrink ray's charges
            for i in clear:
                i[0].shrunk.remove(self)            
            return self.name + " has unshrunk to " + str(self.get_mass()) + " kg"
        else:
            return "Nothing happens after " + str(time) + " mins"

        
class ShrinkRay(Thing):
    def __init__(self, mass, time, charges):
        super().__init__("Shrink Ray", mass)        
        self.time = time
        self.charges = charges
        self.shrunk = [] # maintains list of objects being shrunk

    def shrink(self, thing):
        if thing is self:
            return "Shrink Ray cannot shrink itself"
        if len(self.shrunk) == self.charges:
            return "Maximum number of objects shrunk"
        # shrink the thing
        thing.shrinked.append([self, self.time])
        self.shrunk.append(thing)
        return thing.get_name() + " has shrunk to " + str(thing.get_mass()) + " kg"

    def things_shrunk(self):
        return tuple(map(lambda x:x.get_name(), self.shrunk))

    def get_mass(self):
        '''Override get_mass to return at least 1'''
        return max(1, super().get_mass())

    
# Tests

# Uncomment the following to create the objects before testing
sr1 = ShrinkRay(4, 5, 2)
sr2 = ShrinkRay(2, 2, 3)
sr3 = ShrinkRay(5, 2, 1)
kevin = Thing("Kevin", 25)
bob = Thing("Bob", 20)
moon = Thing("Moon", 7 * 10**22)

def test_q3a():
    cases = \
    ((kevin.get_name(), 'Kevin'),
    (kevin.get_mass(),  25),
    (sr1.shrink(kevin), 'Kevin has shrunk to 6.25 kg'),
    (kevin.wait_for(3), 'Nothing happens after 3 mins'),
    (sr1.shrink(bob),   'Bob has shrunk to 5.0 kg'),
    (sr1.shrink(moon),  'Maximum number of objects shrunk'),
    (set(sr1.things_shrunk()), set(('Kevin', 'Bob'))),
    (kevin.wait_for(3), 'Kevin has unshrunk to 25 kg'),
    (sr1.shrink(moon),  'Moon has shrunk to 1.75e+22 kg'),
    (set(sr1.things_shrunk()), set(('Bob', 'Moon'))),
    (bob.get_mass(),    5.0),
    (bob.wait_for(5),  'Bob has unshrunk to 20 kg'))
    print(tuple(map(lambda x:x[0] == x[1], cases)))
    return cases

def test_q3b():
    cases = \
    ((sr1.shrink(kevin), 'Kevin has shrunk to 6.25 kg'),
    (sr2.shrink(sr1),    'Shrink Ray has shrunk to 2.0 kg'),
    (kevin.get_mass(),    12.5), # Kevin's mass changed to 25/2 = 12.5 because sr1 is now 2 kg
    (sr1.shrink(sr1),    'Shrink Ray cannot shrink itself'),
    (sr3.shrink(sr1),    'Shrink Ray has shrunk to 1 kg'), # minimum mass is 1 kg
    (kevin.get_mass(),    25), # Kevin is now back to 25 kg since sr1 is now 1 kg
    (sr1.wait_for(5),    'Shrink Ray has unshrunk to 4 kg'), # sr2 and sr3 effect wears off
    (kevin.get_mass(),    6.25),# Kevin is now shrunk to 25/4 since sr1 is now 4 kg
    (kevin.wait_for(5),  'Kevin has unshrunk to 25 kg'))
    print(tuple(map(lambda x:x[0] == x[1], cases)))
    return cases
    
def test_q3c():
    cases = \
    ((sr1.shrink(kevin),   'Kevin has shrunk to 6.25 kg'), # sr1 has a time of 5
    (kevin.wait_for(4),    'Nothing happens after 4 mins'),
    (sr2.shrink(kevin),    'Kevin has shrunk to 3.125 kg'), # sr2 has a time of 2
    (kevin.wait_for(1),    'Kevin has unshrunk to 12.5 kg'), # sr1 effect wears off
    (kevin.wait_for(1),    'Kevin has unshrunk to 25 kg')) # sr2 effect wears off     
    print(tuple(map(lambda x:x[0] == x[1], cases)))
    return cases

# Uncomment to test question 3
#test_q3a()
#test_q3b()
#test_q3c()

### Private test cases ###
def do(test, exp):
    try:        
        result = list(map(lambda x: tof(x) if type(x) == str else x, test()))
        if exp == result:
            return True
        else:
            for i in range(len(exp)):
                if result[i] != exp[i]:
                    result[i] = (result[i], exp[i])                
            print(result)
            return False
    except BaseException as e:
       return str(e)

def tof(s):
    '''Convert any integer in string to float'''
    l = []
    for t in s.split():
        try:
            l.append(str(float(t)))
        except ValueError:
            l.append(t)
    return ' '.join(l)
            
        
# test basic
# 1. Thing properties and methods
def basic_thing():
    minion = Thing('Minion', 50)
    return (minion.get_name(), minion.get_mass())
    
# 2. Shrink Ray properties and methods
def basic_sr():
    sr = ShrinkRay(50, 10, 20)
    return (sr.get_name(), sr.get_mass())

# 3. Shrink behaviour
def basic_shrink():
    m = Thing('Minion', 50)
    sr = ShrinkRay(4, 5, 5)
    return (sr.shrink(sr), sr.things_shrunk(), sr.shrink(m), m.get_mass(), sr.things_shrunk())

# 4. Unshrink behaviour
def basic_unshrink():
    m = Thing('Minion', 50)
    sr = ShrinkRay(4, 4, 5)
    return (sr.shrink(m), m.wait_for(2), m.get_mass(),
            m.wait_for(2), sr.things_shrunk(), m.get_mass(),
            m.wait_for(2), sr.things_shrunk(), m.get_mass(),
            sr.shrink(m), m.wait_for(10), m.get_mass(),
            sr.things_shrunk())

# 5. Shrink Ray shrink multiple objects
def multi_shrink():
    m1 = Thing('Minion1', 50)
    m2 = Thing('Minion2', 20)
    sr = ShrinkRay(4, 5, 2)
    return (sr.shrink(m1), sr.shrink(m2),
            set(sr.things_shrunk()), m1.get_mass(), m2.get_mass(),
            m2.wait_for(5), set(sr.things_shrunk()),
            m1.wait_for(5), set(sr.things_shrunk()),
            m1.get_mass(), m2.get_mass(),
            set(sr.things_shrunk()))

# 6. Shrink Ray max charges
def max_shrink():
    m1 = Thing('Minion1', 50)
    m2 = Thing('Minion2', 20)
    m3 = Thing('Minion3', 20)
    sr1 = ShrinkRay(4, 5, 2)
    sr2 = ShrinkRay(4, 5, 0)
    return (sr1.shrink(m1), sr1.shrink(m2), sr1.shrink(m3),
            set(sr1.things_shrunk()), m1.wait_for(10),
            sr1.shrink(m3), sr1.shrink(m1),
            set(sr1.things_shrunk()),
            sr2.shrink(m1))

# 7. Shrink Ray shrunk by other Rays
def other_shrink():
    sr1 = ShrinkRay(4, 5, 2)
    sr2 = ShrinkRay(2, 5, 2)
    sr3 = ShrinkRay(10, 5, 2)
    return (sr2.shrink(sr1), sr1.get_mass(), sr2.things_shrunk(),
            sr1.wait_for(10),
            sr3.shrink(sr1), sr1.get_mass(), sr3.things_shrunk(),
            sr1.wait_for(10))            
    
# 8. Shrunk ray affects its shrinked object
def shrink_shrink():
    sr1 = ShrinkRay(5, 5, 2)
    sr2 = ShrinkRay(2, 5, 2)    
    m = Thing("Minion1", 50)
    return (sr1.shrink(m), sr2.shrink(sr1),
            m.get_mass(), sr1.wait_for(10),           
            m.get_mass())    

# 9. Things shrunk by multiple rays
def multi_shrunk():
    sr1 = ShrinkRay(5, 3, 2)
    sr2 = ShrinkRay(2, 6, 2)
    sr3 = ShrinkRay(2, 2, 2)
    m = Thing("Minion1", 50)
    return (sr1.shrink(m), m.wait_for(1),
            sr2.shrink(m), m.wait_for(1),
            sr3.shrink(m), m.wait_for(1),
            sr1.shrink(m), m.wait_for(1),
            sr3.shrink(m), m.wait_for(1),
            sr3.shrink(m), m.wait_for(1),
            m.wait_for(1),
            m.wait_for(1))
    
# 10. Things shrunk by multiple rays and some rays become shrunk
def every_shrink():
    sr1 = ShrinkRay(5, 3, 3)
    sr2 = ShrinkRay(2, 6, 3)
    sr3 = ShrinkRay(2, 2, 2)
    m1 = Thing("Minion1", 50)
    m2 = Thing("Minion2", 50)
    return (sr1.shrink(m1), sr1.shrink(m2),
            sr2.shrink(sr1), m1.get_mass(), m2.get_mass(),
            m1.wait_for(1), m2.wait_for(1),
            sr1.shrink(m1), sr1.shrink(m2),
            sr2.shrink(m1), sr2.shrink(m2),
            m1.wait_for(1),
            sr1.wait_for(10),
            m1.get_mass(), m2.get_mass(),
            m1.wait_for(2), m2.wait_for(2),
            m1.wait_for(10), m2.wait_for(10))

print(do(basic_thing, ['Minion', 50]))
print(do(basic_sr, ['Shrink Ray', 50]))
print(do(basic_shrink, ['Shrink Ray cannot shrink itself', (), 'Minion has shrunk to 12.5 kg', 12.5, ('Minion',)]))
print(do(basic_unshrink, ['Minion has shrunk to 12.5 kg', 'Nothing happens after 2.0 mins', 12.5, 'Minion has unshrunk to 50.0 kg', (), 50, 'Nothing happens after 2.0 mins', (), 50, 'Minion has shrunk to 12.5 kg', 'Minion has unshrunk to 50.0 kg', 50, ()]))
print(do(multi_shrink, ['Minion1 has shrunk to 12.5 kg', 'Minion2 has shrunk to 5.0 kg', {'Minion1', 'Minion2'}, 12.5, 5.0, 'Minion2 has unshrunk to 20.0 kg', {'Minion1'}, 'Minion1 has unshrunk to 50.0 kg', set(), 50, 20, set()]))
print(do(max_shrink, ['Minion1 has shrunk to 12.5 kg', 'Minion2 has shrunk to 5.0 kg', 'Maximum number of objects shrunk', {'Minion1', 'Minion2'}, 'Minion1 has unshrunk to 50.0 kg', 'Minion3 has shrunk to 5.0 kg', 'Maximum number of objects shrunk', {'Minion3', 'Minion2'}, 'Maximum number of objects shrunk']))
print(do(other_shrink, ['Shrink Ray has shrunk to 2.0 kg', 2.0, ('Shrink Ray',), 'Shrink Ray has unshrunk to 4.0 kg', 'Shrink Ray has shrunk to 1.0 kg', 1, ('Shrink Ray',), 'Shrink Ray has unshrunk to 4.0 kg']))
print(do(shrink_shrink, ['Minion1 has shrunk to 10.0 kg', 'Shrink Ray has shrunk to 2.5 kg', 20.0, 'Shrink Ray has unshrunk to 5.0 kg', 10.0]))
print(do(multi_shrunk, ['Minion1 has shrunk to 10.0 kg', 'Nothing happens after 1.0 mins', 'Minion1 has shrunk to 5.0 kg', 'Nothing happens after 1.0 mins', 'Minion1 has shrunk to 2.5 kg', 'Minion1 has unshrunk to 12.5 kg', 'Minion1 has shrunk to 2.5 kg', 'Minion1 has unshrunk to 5.0 kg', 'Minion1 has shrunk to 2.5 kg', 'Nothing happens after 1.0 mins', 'Minion1 has shrunk to 1.25 kg', 'Minion1 has unshrunk to 12.5 kg', 'Minion1 has unshrunk to 50.0 kg', 'Nothing happens after 1.0 mins']))
print(do(every_shrink, ['Minion1 has shrunk to 10.0 kg', 'Minion2 has shrunk to 10.0 kg', 'Shrink Ray has shrunk to 2.5 kg', 20.0, 20.0, 'Nothing happens after 1.0 mins', 'Nothing happens after 1.0 mins', 'Minion1 has shrunk to 8.0 kg', 'Maximum number of objects shrunk', 'Minion1 has shrunk to 4.0 kg', 'Minion2 has shrunk to 10.0 kg', 'Nothing happens after 1.0 mins', 'Shrink Ray has unshrunk to 5.0 kg', 1.0, 5.0, 'Minion1 has unshrunk to 25.0 kg', 'Minion2 has unshrunk to 25.0 kg', 'Minion1 has unshrunk to 50.0 kg', 'Minion2 has unshrunk to 50.0 kg']
))


###
### Question 4
###

### Your answer here.
def rob(nums):
    # helper function
    def calculate(values):
        
        if len(values) == 1:
            return values[0]

        # Use DP. This is the list to build
        lst = []
	# fill a zero to signify zero houses
        lst.append(0)
        # value of the first house
        lst.append(values[0])
        for i in range(2, len(values) + 1):            
            # given house i, there are 2 options:
            # 1) not chose this house and choose the previous
            #    house, or
            # 2) choose this house and add it to the optimal
            #    choice of choosing 2 houses back.
            lst.append(max(lst[i-1], lst[i-2] + values[i-1]))

        # the optimal value is in the last element
        return lst[-1]

    if not nums:
        return 0
    elif len(nums) == 1:
        return nums[0]
    else:
	# since its cirular I eliminate 1st element of the list
	# and then eliminate the last element of the list and 
	# seperately calculate the max value I can get for each sub list
	# and then I take the maximum out of them
        return max(calculate(nums[1:]), calculate(nums[:len(nums)-1]))

# Test

def test_q4():    
    print(rob([1, 2, 1]))
        
    print(rob([0, 1, 0, 1, 0, 0, 1, 0, 1, 0]))

    print(rob(list(range(10))))
    
    street3 = [183,219,57,193,94,233,202,154,65,240,97,234,100,249,186,66,90,238,168,128,177,235,50,81,185,165,217,207,88,80,112,78,135,62,228,247,211] 
    print(rob(street3))

    print(rob(list(range(100))))

# Uncomment to test question 4
#test_q4()

# evaluation test
rob([]) == 0
rob([0]) == 0
rob([1, 1]) == 1
rob([0,0,0]) == 0
