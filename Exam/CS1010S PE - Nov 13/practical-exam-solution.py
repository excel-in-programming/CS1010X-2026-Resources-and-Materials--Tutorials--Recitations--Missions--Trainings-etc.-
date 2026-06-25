# CS1010S AY2013/2014 Semester 1 
# Solutions for Practical Exam
#

# Problem 1
# ------------
#
def letter_count(*args):
    letters = []
    for str in args:
        letters.extend(list(str))
    counts = {}
    while letters:
        count = len(tuple(filter(lambda x: x==letters[0], letters)))
        counts[letters[0]] = count
        letters = tuple(filter(lambda x: x!=letters[0], letters))
    return counts

print("letter_count(\"this\") =>", letter_count("this"))
print("letter_count(\"this\",\"is\") =>", letter_count("this","is"))
print("letter_count(\"this\",\"Is\") =>", letter_count("this","Is"))
print("letter_count(\"this\",\"is\",\"a\") =>", letter_count("this","is","a"))
print("letter_count(\"this\",\"is\",\"a\",\"good\") =>", letter_count("this","is","a","good"))
print("letter_count(\"this\",\"is\",\"a\",\"good\",\"day\") =>", letter_count("this","is","a","good","day"))
print("letter_count(\"baa\", \"baa\",\"banana\") =>", letter_count("baa", "baa","banana"))

print("letter_count() =>", letter_count())
print("letter_count(\"\") =>", letter_count(""))
print("letter_count(\"1\") =>", letter_count("1"))
print("letter_count(\"11\") =>", letter_count("11"))
print("letter_count(\"111\") =>", letter_count("111"))
print("letter_count(\"1111\") =>", letter_count("1111"))
print("letter_count(\"baa\", \"baa\",\"baa\") =>", letter_count("baa", "baa","baa"))

def most_frequent(*args):
    counts = list(letter_count(*args).items())
    counts.sort(key=lambda x:x[1],reverse=True)
    counts = list(filter(lambda x: x[1]==counts[0][1],counts))
    return list(map(lambda x: x[0],counts))

print("most_frequent(\"this\") =>", most_frequent("this"))
print("most_frequent(\"this\",\"is\") =>", most_frequent("this","is"))
print("most_frequent(\"this\",\"Is\") =>", most_frequent("this","Is"))
print("most_frequent(\"this\",\"is\",\"a\") =>", most_frequent("this","is","a"))
print("most_frequent(\"this\",\"is\",\"a\",\"good\") =>", most_frequent("this","is","a","good"))
print("most_frequent(\"this\",\"is\",\"a\",\"good\",\"day\") =>", most_frequent("this","is","a","good","day"))
print("most_frequent(\"baa\", \"baa\",\"banana\") =>", most_frequent("baa", "baa","banana"))


print("most_frequent() =>", most_frequent())
print("most_frequent(\"\") =>", most_frequent(""))
print("most_frequent(\"1\") =>", most_frequent("1"))
print("most_frequent(\"11\") =>", most_frequent("11"))
print("most_frequent(\"111\") =>", most_frequent("111"))
print("most_frequent(\"1111\") =>", most_frequent("1111"))
print("most_frequent(\"baa\", \"baa\",\"baa\") =>", most_frequent("baa", "baa","ba"))

    

# Problem 2
# ------------
# We do this in two parts and combine them.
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

# Function that figures out which courses have no exams
#
def no_exam(exam_file, module_file):
    exams = read_csv(exam_file)
#['Date', 'Time', 'Code', 'Title', 'Faculty']

    modules = read_csv(module_file)
#['Module', 'Group', 'Quota', 'No_of_Bidders', 'Lowest_Bid', 'Lowest_Succ_Bid', 'Highest_Bid', 'Faculty', 'newStudent', 'pAcc', 'gAcc', 'Bid_Round', 'Acad_Yr', 'Semester']
    
    exam_modules = tuple(map(lambda x: x[2], exams))
    no_exam = []
    for code in map(lambda x:x[0], modules):
        if code not in exam_modules:
            if code not in no_exam:
                no_exam.append(code)
    return no_exam

#print(len(no_exam("exams.csv","modules.csv")))
    
# Function that figures out which courses have the highest quota
#
def highest_quota(module_file):
    
    modules = read_csv(module_file)
#['Module', 'Group', 'Quota', 'No_of_Bidders', 'Lowest_Bid', 'Lowest_Succ_Bid', 'Highest_Bid', 'Faculty', 'newStudent', 'pAcc', 'gAcc', 'Bid_Round', 'Acad_Yr', 'Semester']

    sessions = {}
    for module in modules:
        try:
            if (module[0],module[1]) not in sessions:
                sessions[(module[0],module[1])] = 0
            sessions[(module[0],module[1])] +=  int(module[2])
        except ValueError:
            del sessions[(module[0],module[1])] # Delete invalid entries.
    quotas = list(sessions.items())
    quotas.sort(key=lambda x:x[1], reverse=True)
    return quotas

# Combining them! 
#
def highest_quota_no_exams(exam_file, module_file,k):

    exams = read_csv(exam_file)
#['Date', 'Time', 'Code', 'Title', 'Faculty']

    modules = read_csv(module_file)
#['Module', 'Group', 'Quota', 'No_of_Bidders', 'Lowest_Bid', 'Lowest_Succ_Bid', 'Highest_Bid', 'Faculty', 'newStudent', 'pAcc', 'gAcc', 'Bid_Round', 'Acad_Yr', 'Semester']
    
    exam_modules = tuple(map(lambda x: x[2], exams))
    no_exam = []
    for code in map(lambda x:x[0], modules):
        if code not in exam_modules:
            if code not in no_exam:
                no_exam.append(code)
    
    sessions = {}
    for module in modules:
        if module[0] not in no_exam:
            continue
        try:
            if (module[0],module[1]) not in sessions:
                sessions[(module[0],module[1])] = 0
            sessions[(module[0],module[1])] +=  int(module[2])
        except ValueError:
            del sessions[(module[0],module[1])] # Delete invalid entries.
    quotas = list(sessions.items())
    quotas.sort(key=lambda x:x[1], reverse=True)
    
    if len(quotas)>k: # Break ties
        while len(quotas)>k and quotas[k-1][1] == quotas[k][1]:
            k += 1
    return tuple(map(lambda x:x[0][0],quotas[:k]))

#print(highest_quota_no_exams("exams.csv","modules.csv",5))
print(highest_quota_no_exams("exams1.csv","modules1.csv",1))
print(highest_quota_no_exams("exams1.csv","modules1.csv",3))
print(highest_quota_no_exams("exams2.csv","modules2.csv",1))
print(highest_quota_no_exams("exams2.csv","modules2.csv",5))
print(highest_quota_no_exams("exams2.csv","modules3.csv",5))

# Problem 3
# ------------
class Person:
    def __init__(self,name):
        self.name = name
        self.dreams = []
        
    def get_name(self):
        return self.name
    
    def dream_level(self):
        return len(self.dreams)
    
    def dream(self, *persons):
        # First, check that all the persons are valid dreamers
        for person in persons: # Same level
            if person.dream_level() != self.dream_level():
                return None
            if self.dreams != [] and not self.dreams[-1].contains(person):
                return None
            
        # OK, we can dream now.
        dream = Dream(self,persons)
        self.dreams.append(dream)
        for person in persons: # Make sure the rest are also in the same dream.
            person.dreams.append(self.dreams[-1])
        return dream

    def kick(self): 
        if self.dreams != []:
            self.dreams[-1].kick(self)
            self.dreams = self.dreams[:-1]

    def collapse_dream(self, dream):  # Helper method.
        bad_dream = -1
        for i in range(len(self.dreams)):
            if dream is self.dreams[i]:
                bad_dream = i
            elif bad_dream != -1: 
                self.dreams[i].kick(self)
        self.dreams = self.dreams[:bad_dream]

class Dream:
    def __init__(self, main, persons):
        self.main = main              # This is the main dreamer
        self.persons = list(persons)  # All the other people in the dream.

    def contains(self, person):       # Returns True if specified person
        return person in self.persons # is in dream

    def kick(self, person):     # Helper method. - kick a person out
        if self.main is person: # Dream collapses
            for person in self.persons:
                person.collapse_dream(self)
            self.persons = []   # Nobody left.
        else:
            self.persons.remove(person)
    
    def dreamers(self):
        result = [self.main]
        result.extend(self.persons)
        return result

    def active(self):
        return len(self.persons) > 0

yusuf = Person("Yusuf")
eames = Person("Eames")
arthur = Person("Arthur")
robert = Person("Robert")
dominick = Person("Dominick")
jewels = Person("Jewels")

yusuf.dream(eames,arthur,robert,dominick)
print("yusuf.get_name() =>",yusuf.get_name())
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level())

dream = arthur.dream(jewels,eames,robert,dominick) # Jewels not in dream!
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level())
print("dream =>",dream)

dream = arthur.dream(eames,robert,dominick)
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level())
print("dream.active() =>",dream.active())
print("dream.dreamers() =>",tuple(map(lambda x: x.get_name(),dream.dreamers())))

dream = jewels.dream(robert,dominick)  # Jewels not in dream!
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level())
print("dream =>",dream)

dream = eames.dream(robert,dominick)
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level())
print("dream.active() =>",dream.active())
print("dream.dreamers() =>",tuple(map(lambda x: x.get_name(),dream.dreamers())))

arthur.kick() # Major collapse
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level())
print("dream.active() =>",dream.active())

arthur.kick() # One man kicked out
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level()) 

yusuf.kick() # All back to real world!
print("yusuf.dream_level() =>",yusuf.dream_level())
print("arthur.dream_level() =>",arthur.dream_level())
print("robert.dream_level() =>",robert.dream_level())
print("eames.dream_level() =>",eames.dream_level())
print("dominick.dream_level() =>",dominick.dream_level()) 


# Problem 4
# ------------
# The key insight is to realized that this is a tree traversal +
# recursive problem. Given this insight, the solution is rather
# straightforward (though non-trivial)

class BinaryGate: # To avoid duplicating too much code for the AND and OR gates
    
    def __init__(self):
        self.top = False
        self.bottom = False
        self.parent = False 

    def connect(self, position, obj):
        if obj.parent:
            return None
        
        if position == 0:
            self.top = obj
        else:
            self.bottom = obj
        obj.parent = self
        return self

    def compute(self,input):
        if self.parent:
            return self.parent.compute(input)
        else:
            return self.computeDown(input)[0]

    def computeDown(self,input):
        if self.top:
            in1,input = self.top.computeDown(input)
        else:
            in1 = input[0]
            input = input[1:]
        if self.bottom:
            in2,input = self.bottom.computeDown(input)
        else:
            in2 = input[0]
            input = input[1:]
        return (self.op(in1,in2),input)

    def op(self,*args):
        return self.op(*args)    
    
class AndGate(BinaryGate):
    def __init__(self):
        super().__init__()
        self.op = lambda x,y: x and y
        
class OrGate(BinaryGate):
    def __init__(self):
        super().__init__()
        self.op = lambda x,y: x or y
    
class NotGate:
    def __init__(self):
        self.input = False
        self.parent = False

    def connect(self, obj):
        if obj.parent:
            return None
        self.input = obj
        obj.parent = self
        return self

    def compute(self,input):
        if self.parent:
            return self.parent.compute(input)
        else:
            return self.computeDown(input)[0]

    def computeDown(self,input):
        if self.input:
            in1,input = self.input.computeDown(input)
        else:
            in1 = input[0]
            input = input[1:]
        return (not in1, input)

and1 = AndGate()
print("AND Gate")
print(and1.compute([False,False]))
print(and1.compute([False,True]))
print(and1.compute([True,False]))
print(and1.compute([True,True]))

notg = NotGate()
print("NOT Gate")
print(notg.compute([False]))
print(notg.compute([True]))

or1 = OrGate()
print("OR Gate")
print(or1.compute([False,False]))
print(or1.compute([False,True]))
print(or1.compute([True,False]))
print(or1.compute([True,True]))

nand1 = AndGate()
NotGate().connect(nand1)
print("NAND Gate")
print(nand1.compute([False,False]))
print(nand1.compute([False,True]))
print(nand1.compute([True,False]))
print(nand1.compute([True,True]))

and2 = AndGate().connect(1,AndGate())
print("Triple input AND Gate")
print(and2.compute([False,False,False]))
print(and2.compute([False,False,True]))
print(and2.compute([False,True,False]))
print(and2.compute([False,True,True]))
print(and2.compute([True,False,False]))
print(and2.compute([True,False,True]))
print(and2.compute([True,True,False]))
print(and2.compute([True,True,True]))

or_and = AndGate().connect(0,OrGate())
print("AND+OR Gate")
print(or_and.compute([False,False,False]))
print(or_and.compute([False,False,True]))
print(or_and.compute([False,True,False]))
print(or_and.compute([False,True,True]))
print(or_and.compute([True,False,False]))
print(or_and.compute([True,False,True]))
print(or_and.compute([True,True,False]))
print(or_and.compute([True,True,True]))

or_and2 = AndGate().connect(1,OrGate())
print("AND+OR Gate")
print(or_and2.compute([False,False,False]))
print(or_and2.compute([False,False,True]))
print(or_and2.compute([False,True,False]))
print(or_and2.compute([False,True,True]))
print(or_and2.compute([True,False,False]))
print(or_and2.compute([True,False,True]))
print(or_and2.compute([True,True,False]))
print(or_and2.compute([True,True,True]))

and2or = AndGate()
or_and2.connect(0,and2or)
print("AND+AND+OR Gate")
print(and2or.compute([False,False,False,False]))
print(and2or.compute([False,False,False,True]))
print(and2or.compute([False,False,True,False]))
print(and2or.compute([False,False,True,True]))
print(and2or.compute([False,True,False,False]))
print(and2or.compute([False,True,False,True]))
print(and2or.compute([False,True,True,False]))
print(and2or.compute([False,True,True,True]))
print(and2or.compute([True,False,False,False]))
print(and2or.compute([True,False,False,True]))
print(and2or.compute([True,False,True,False]))
print(and2or.compute([True,False,True,True]))
print(and2or.compute([True,True,False,False]))
print(and2or.compute([True,True,False,True]))
print(and2or.compute([True,True,True,False]))
print(and2or.compute([True,True,True,True]))


# Marking scheme
# ===========================

# Q1A
# Need to produce correct answers - Base 5 points
# -1 for failing boundary cases
# -1 for wrong output format 

# Q1B
# If correct +10, ignore Q1A
# Need to produce correct answers - Base 5 points
# -1 for failing boundary cases
# -1 for wrong output format 

# Q2
# +3 if can find no exam
# +3 if can find highest quota 
# +2 to be able to combine both 
# +2 if deal with >k answers correctly

# Q3
# +1 get_name correct
# +2 dream.dreamers() correct
# +3 dream() seems ok
# +2 kick() removes one guy
# +2 recursive dream collapse correct

# Q4
# +5 if can get 2 x gates working correctly
# +5 if answer is correct, i.e. passes ALL test cases. 
