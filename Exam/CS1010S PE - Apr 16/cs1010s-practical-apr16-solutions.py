#******************************************************
#*
#*  CS1010S Practical Exam
#*  AY2015/2016, Semester 2
#*  Name: <fill in your name here>
#*
#*
#*  This template is to be used if Coursemology fails.
#*  Otherwise, answers should be uploaded to Coursemology
#*  directly. 
#*
#******************************************************

###
### Question 1
###

### Your answer here.
def correct_pegs(code, guess):
    count = 0
    for i in range(len(code)):
        if code[i] == guess[i]:
            count += 1
    return count 

# There are two main strategy for this:
# 1) Do it the "humanistic" way by checking
#    and removing pegs that have matched so you don't
#    double count
# 2) Second strategy sum the smaller of the number of colours of
#    pegs in code and matching colour in guess. This gives the
#    number of matches (exact and partial).
#    Then subtract exact matches to get number of partial.

# Strategy 1
def check_guess(code, guess):
    result = [0, 0]
    code = list(code)
    guess = list(guess)

    # remove all matching pegs
    i = 0
    while i < len(code): 
        if code[i] == guess[i]:
            result[0] += 1
            code.pop(i)
            guess.pop(i)
        else:
            i += 1

    # for remaining pegs in guess
    for c in guess:        
        if c in code:
            # remove from code
            result[1] += 1
            code.remove(c)
            
    return tuple(result)

# Strategy 2
def check_guess(code, guess):
    d = {}

    # we only need to look at code because we only
    # need to care about the colours in the code
    for i in code:
        d[i] = min(code.count(i), guess.count(i))

    exact = correct_pegs(code, guess)
    partial = sum(d.values()) - exact
    return (exact, partial)

    

### test cases
def test1a():
    print(correct_pegs("rrbk", "rkbb"))
    print(correct_pegs("ydgkyd", "yyyddd"))
    print(correct_pegs("rbygkp", "bygkpr"))

def test1b():        
    print(check_guess("wwbbb", "bbwww"))
    print(check_guess("rrbbyy", "rcbyrg"))
    print(check_guess("rbyg", "bbbb"))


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
def highest_month(fname, start, end):
    data = read_csv(fname)
    del data[0]    
    data = tuple(filter(lambda x: start <= int(x[0]) < end, data))

    d = {}
    for row in data:
        year = row[0]
        if year not in d:
            d[year] = []
        d[year].append((row[1], row[2]))

    for year in d:
        d[year] = max(d[year], key=lambda x:x[1])[0]

    return d   


def compare_growth(fname, start, end):
    data = read_csv(fname)
    del data[0]    
    data = tuple(filter(lambda x: start <= int(x[0]) < end, data))

    def helper(col):
        d = {}        
        for row in data:
            year = int(row[0])
            if year not in d:
                d[year] = []
            d[year].append(int(row[col]))
        
        for year in d:
            d[year] = sum(d[year])

        births = tuple(map(lambda x:x[1], sorted(d.items())))
        result = []
        #print(births)
        for i in range(len(births) - 1):
            result.append(round(births[i+1] / births[i] * 100 - 100, 2))
        return result
    
    result = {}
    result['Malays'] = helper(3)
    result['Chinese'] = helper(4)
    result['Indians'] = helper(5)
    result['Others'] = helper(6)
    
    return result

### test cases
def test2a():
    print(highest_month('births.csv', 2000, 2010))
    print(highest_month('births.csv', 1965, 1975))

def test2b():
    print(compare_growth('births.csv', 1975, 1980))
    print(compare_growth('births.csv', 1996, 2005))


###
### Question 3
###

### Your answer here.
class Jedi:
    def __init__(self, name, level, *powers):
        self.name = name
        self.level = level
        self.powers = {}
        if powers:
            for p in powers[0]:
                self.powers[p] = 0
        self.master = None
        self.disciples = []
        

    def get_name(self):
        return self.name
        
    def get_level(self):
        return self.level
    
    def get_master(self):
        if self.master:
            return self.master.name
        else:
            return None
            
    def get_disciples(self):
        return list(map(lambda x: x.name, self.disciples))
        
    def get_powers(self):
        return list(self.powers.items())

    def set_master(self, master):
        if master.level < self.level:
            return master.name + " has a lower level than " + self.name
        elif self.master == master:
            return master.name + " is already the master of " + self.name
        else:
            if self.master:
                self.master.disciples.remove(self)
            self.master = master
            master.disciples.append(self)
            return master.name + " takes " + self.name + " as a disciple"   
            
    def train(self):
        if not self.powers:
            return self.name + " has not learnt any powers"
        power = min(filter(lambda x: self.powers[x] < self.level, self.powers),
                    key=lambda x: self.powers[x],
                    default=False)
        if power:
            self.powers[power] += 1
            return self.name + " trains " + power + " to level " + str(self.powers[power])
        else:
            self.level += 1
        
        while self.master and self.level > self.master.level:            
            master = self.master
                        
            # remove self from master's disciple
            master.disciples.remove(self)
            # add all disciple to master's disciple
            for d in self.disciples:
                master.disciples.append(d)
                d.master = master
            self.disciples.clear()
            # add master as my disciple
            self.disciples.append(master)
            # make master's master mine
            self.master = master.master             
            if self.master:
                self.master.disciples.append(self)            
                # set self as master's master            
                master.master.disciples.remove(master)
            master.master = self

        return self.name + " levels up to level " + str(self.level)
    
    def learn(self):
        if self.master:
            powers = tuple(filter(lambda x:x not in self.powers, self.master.powers))
            if powers:
                power = powers[0]
                self.powers[power] = 0
                return self.name + " learns " + power + " from " + self.master.name
            else:
                return self.name + " has nothing to learn from " + self.master.name
        else:
            return self.name + " does not have a master"


### Test cases
def test3():
    dooku = Jedi("Dooku", 3, ("push", "jump"))
    quigon = Jedi("Quigon", 2, ("mind trick",))
    obiwan = Jedi("Obiwan", 1)
    anakin = Jedi("Anakin", 1)
    luke = Jedi("Luke", 1)

    print("dooku.get_name():", dooku.get_name() == "Dooku", sep='\t')
    print("dooku.get_level():", dooku.get_level() == 3, sep='\t')
    print("dooku.get_powers():", dict(dooku.get_powers()) == {'jump':0, 'push':0}, sep='\t' )
    print("dooku.train():",'', dooku.train() in ("Dooku trains jump to level 1", "Dooku trains push to level 1"), sep='\t')
    print("dooku.get_powers():", dict(dooku.get_powers()) in ({'jump':1, 'push':0}, {'jump':0, 'push':1}), sep='\t')
    print("dooku.train():",'', dooku.train() in ("Dooku trains push to level 1", "Dooku trains jump to level 1"), sep='\t')
    print("dooku.get_powers():", dict(dooku.get_powers()) == {'jump':1, 'push':1}, sep='\t')
    print("dooku.set_master(quigon):", dooku.set_master(quigon) == "Quigon has a lower level than Dooku", sep='\t')
    print("quigon.set_master(dooku):", quigon.set_master(dooku) == "Dooku takes Quigon as a disciple", sep='\t')
    print("quigon.get_master():", quigon.get_master() == "Dooku", sep='\t')
    print("quigon.train():",'', quigon.train() == "Quigon trains mind trick to level 1", sep='\t')
    print("obiwan.train():",'', obiwan.train() == "Obiwan has not learnt any powers", sep='\t')
    print("obiwan.learn():",'', obiwan.learn() == "Obiwan does not have a master", sep='\t')
    print("obiwan.set_master(quigon):", obiwan.set_master(quigon) == "Quigon takes Obiwan as a disciple", sep='\t')
    print("obiwan.learn():",'', obiwan.learn() == "Obiwan learns mind trick from Quigon", sep='\t')
    print("obiwan.get_powers():", obiwan.get_powers() == [('mind trick', 0)], sep='\t' )
    print("obiwan.train():",'', obiwan.train() == "Obiwan trains mind trick to level 1" , sep='\t')
    print("obiwan.get_level():", obiwan.get_level() == 1, sep='\t' )
    print("obiwan.train():",'', obiwan.train() == "Obiwan levels up to level 2", sep='\t' )
    print("obiwan.get_level():", obiwan.get_level() == 2, sep='\t' )
    print("obiwan.get_master():", obiwan.get_master() == "Quigon" , sep='\t')
    print("quigon.get_disciples():", quigon.get_disciples() == ['Obiwan'] , sep='\t')
    print("obiwan.learn():",'', obiwan.learn() == "Obiwan has nothing to learn from Quigon" , sep='\t')
    print("anakin.set_master(obiwan):", anakin.set_master(obiwan) == "Obiwan takes Anakin as a disciple" , sep='\t')
    print("luke.set_master(obiwan):", luke.set_master(obiwan) == "Obiwan takes Luke as a disciple" , sep='\t')
    print("obiwan.get_disciples():", sorted(obiwan.get_disciples()) == ['Anakin', 'Luke'] , sep='\t')
    print("obiwan.train():",'', obiwan.train() == "Obiwan trains mind trick to level 2" , sep='\t')
    print("obiwan.train():",'', obiwan.train() == "Obiwan levels up to level 3" , sep='\t')
    print("obiwan.get_master():", obiwan.get_master() == "Dooku" , sep='\t')
    print("quigon.get_disciples():", sorted(quigon.get_disciples()) == ['Anakin', 'Luke'] , sep='\t')
    print("obiwan.get_disciples():", obiwan.get_disciples() == ['Quigon'] , sep='\t')
    print("dooku.get_disciples():", dooku.get_disciples() == ['Obiwan'] , sep='\t')
    print("obiwan.learn():",'', obiwan.learn() in ("Obiwan learns jump from Dooku", "Obiwan learns push from Dooku") , sep='\t')
    print("obiwan.get_powers():", dict(obiwan.get_powers()) in ({'jump':0, 'mind trick':2}, {'push':0, 'mind trick':2 }) , sep='\t')
    print("obiwan.train():",'', obiwan.train() in ("Obiwan trains jump to level 1", "Obiwan trains push to level 1") , sep='\t')

def print3():
    dooku = Jedi("Dooku", 3, ("push", "jump"))
    quigon = Jedi("Quigon", 2, ("mind trick",))
    obiwan = Jedi("Obiwan", 1)
    anakin = Jedi("Anakin", 1)
    luke = Jedi("Luke", 1)
    
    print("dooku.get_name():", dooku.get_name() )
    print("dooku.get_level():", dooku.get_level() )
    print("dooku.get_powers():", dooku.get_powers() )
    print("dooku.train():", dooku.train() )
    print("dooku.get_powers():", dooku.get_powers() )
    print("dooku.train():", dooku.train() )
    print("dooku.get_powers():", dooku.get_powers() )
    print("dooku.set_master(quigon):", dooku.set_master(quigon) )
    print("quigon.set_master(dooku):", quigon.set_master(dooku) )
    print("quigon.get_master():", quigon.get_master() )
    print("quigon.train():", quigon.train() )
    print("obiwan.train():", obiwan.train() )
    print("obiwan.learn():", obiwan.learn() )
    print("obiwan.set_master(quigon):", obiwan.set_master(quigon) )
    print("obiwan.learn():", obiwan.learn() )
    print("obiwan.get_powers():", obiwan.get_powers() )
    print("obiwan.train():", obiwan.train() )
    print("obiwan.get_level():", obiwan.get_level() )
    print("obiwan.train():", obiwan.train() )
    print("obiwan.get_level():", obiwan.get_level() )
    print("obiwan.get_master():", obiwan.get_master() )
    print("quigon.get_disciples():", quigon.get_disciples() )
    print("obiwan.learn():", obiwan.learn() )
    print("anakin.set_master(obiwan):", anakin.set_master(obiwan) )
    print("luke.set_master(obiwan):", luke.set_master(obiwan) )
    print("obiwan.get_disciples():", obiwan.get_disciples() )
    print("obiwan.train():", obiwan.train() )
    print("obiwan.train():", obiwan.train() )
    print("obiwan.get_master():", obiwan.get_master() )
    print("quigon.get_disciples():", quigon.get_disciples() )
    print("obiwan.get_disciples():", obiwan.get_disciples() )
    print("dooku.get_disciples():", dooku.get_disciples() )
    print("obiwan.learn():", obiwan.learn() )
    print("obiwan.get_powers():", obiwan.get_powers() )
    print("obiwan.train():", obiwan.train() )

# Uncomment to show sample execution
# print3()

# Uncomment to test sample execution
# test3()
