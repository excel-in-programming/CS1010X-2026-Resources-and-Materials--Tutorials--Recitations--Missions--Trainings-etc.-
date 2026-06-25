#******************************************************
#*
#*  CS1010S Re-Practical Exam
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
def char_at():
    pass

def contains_duplicate():
    pass

def duplicate_within():
    pass

# Tests

sentence = 'The quick brown fox jumps over the lazy dog.'
def test_q1a():
    print(char_at("e", sentence))
    print(char_at("t", sentence))
    print(char_at("7", sentence))

def test_q1b():
    print(contains_duplicate("abcdefg"))
    print(contains_duplicate("ambidextrously"))
    print(contains_duplicate("Double-dating"))
    print(contains_duplicate("cs1010s"))

def test_q1c():
    print(duplicate_within("Double-dating", 6))
    print(duplicate_within("Double-dating", 7))
    print(duplicate_within("ballooning", 1))
    print(duplicate_within("ballooning", 0))
    print(duplicate_within("ambidextrously", 1))

# Uncomment to test question 1
#test_q1a()
#test_q1b()
#test_q1c()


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

def get_connections():
    pass

def get_summary():
    pass

### Your answer here.

# Tests
def test_q2_a():
    print(get_connections(34, 120, "connections.csv"))    
    print(get_connections(25, 60, "connections.csv"))

def test_q2_b():
    print(get_summary(1,"connections.csv"))
    print(get_summary(3,"connections.csv"))
    print(get_summary(7,"connections.csv"))

# Uncomment to test question 2
#test_q2a()
#test_q2b()


###
### Question 3
###

### Your answer here.

# Tests

# Uncomment the following to create the objects before testing
##joy = Emotion("happy")
##sadness = Emotion("sad")
##anger = Emotion("angry")
##fear = Emotion("fearful")
##digust = Emotion("disgusted")

##m1 = joy.create("First day at school")
##m2 = joy.create("Scoring a goal")
##m3 = sadness.create("Failing an exam")
##m4 = joy.create("Playing ice-hockey")

##friendship = Island("Friendship")
##hockey = Island("Hockey")

def test_q3():
    cases = (m1.get_emotion(),
            m1.get_title(),
            joy.touch(m1),
            sadness.touch(m1),
            m1.get_emotion(),               
            friendship.add_memory(m1),
            friendship.add_memory(m2),
            friendship.add_memory(m3),
            friendship.num_memories(),
            friendship.get_emotion(),
            fear.touch(m1),
            fear.touch(m3),
            friendship.get_emotion(),
            m3.forget(),
            friendship.get_emotion(),
            friendship.add_memory(m4),
            hockey.add_memory(m4),
            hockey.add_memory(m3),
            hockey.get_emotion())
    return cases

