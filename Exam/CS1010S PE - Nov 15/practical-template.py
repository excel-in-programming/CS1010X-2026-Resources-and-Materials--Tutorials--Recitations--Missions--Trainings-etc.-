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

# Tests
def test_q2_a():
    print("Singapore -> Dubai")
    print(get_route_info("Singapore", "Singapore", "Dubai", "United Arab Emirates",\
            "airline_routes.csv"))

    print("Singapore -> Melbourne")
    print(get_route_info("Singapore", "Singapore", "Melbourne", "Australia",\
            "airline_routes.csv"))

def test_q2_b():
    print("AirAsia Airlines")
    print(get_airline_equipment_info("AirAsia", "airline_routes.csv"))

    print("SilkAir")
    print(get_airline_equipment_info("SilkAir", "airline_routes.csv"))

# Uncomment to test question 2
#test_q2a()
#test_q2b()


###
### Question 3
###

### Your answer here.

# Tests

# Uncomment the following to create the objects before testing
#sr1 = ShrinkRay(4, 5, 2)
#sr2 = ShrinkRay(2, 2, 3)
#sr3 = ShrinkRay(5, 2, 1)
#kevin = Thing("Kevin", 25)
#bob = Thing("Bob", 20)
#moon = Thing("Moon", 7 * 10**22)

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


###
### Question 4
###

### Your answer here.

def test_q4():    
    print(rob([1, 2, 1]))
        
    print(rob([0, 1, 0, 1, 0, 0, 1, 0, 1, 0]))

    print(rob(list(range(10))))
    
    street3 = [183,219,57,193,94,233,202,154,65,240,97,234,100,249,186,66,90,238,168,128,177,235,50,81,185,165,217,207,88,80,112,78,135,62,228,247,211] 
    print(rob(street3))

    print(rob(list(range(100))))

# Uncomment to test question 4
#test_q4()
