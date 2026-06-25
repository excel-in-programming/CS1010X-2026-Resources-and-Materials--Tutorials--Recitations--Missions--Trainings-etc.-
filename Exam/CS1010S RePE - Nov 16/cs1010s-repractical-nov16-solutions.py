#******************************************************
#*
#*  CS1010S Re-Practical Exam
#*  AY2016/2015, Semester 1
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

def compute(f, x):
    result = 0
    for c, p in f:
        result += c * x**p
    return result


def deriv(f):
    d = ()
    for c, p in f:
        if p > 0:
            d += ((c*p, p-1),)
    return d


# recursive version
def root(f, x0, d):
    df = deriv(f)
    def helper(x0, x1):
        if abs(x0 - x1) < d:
            return x1
        else:
            return helper(x1, x1 - compute(f, x1)/compute(df, x1))
    return helper(x0, x0 - compute(f, x0)/compute(df, x0))

# iterative version
def root(f, x0, d):
    df = deriv(f)
    x1 = x0 - compute(f, x0)/compute(df, x0)
    while abs(x0 - x1) >= d:
        x0 = x1
        x1 = x1 - compute(f, x1)/compute(df, x1)
    return x1


# Test cases
def test_q1a():
    print(compute(((3,2), (-8,0)), 8))
    print(compute(((1,3), (-2,2), (-11,1), (12,0)), -3))
    print(compute(((5,1),), 5))

def test_q1b():
    print(deriv(((3,2), (-8,0))))
    print(deriv(((1,3), (-2,2), (-11,1), (12,0))))
    print(deriv(((5,1),)))

def test_q1c():
    print(root(((3,2), (-8,0)), -1, 0.0001))
    print(root(((3,2), (-8,0)), 1, 0.0001))
    print(root(((1,3), (-2,2), (-11,1), (12,0)), 2.35287527, 0.0001))
    
# Uncomment to test
test_q1a()
test_q1b()
test_q1c()

##############
# Question 2 #
##############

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


def statistics(fname, module_code):
    data     = read_csv(fname)[1:]
    mod_data = tuple(filter(lambda x: x[1] == module_code, data))
    std_data = {}
    
    for sid, mod, ca, mark in mod_data:
        if not sid in std_data:
            std_data[sid] = 0        
        std_data[sid] += int(mark)
        
    marks = sorted(std_data.values()) 
    mid = len(marks) // 2
    median = marks[mid]
    average = round(sum(marks)/len(marks), 2)
    return (median, average)


def top_students(fname, module_code):
    data = read_csv(fname)[1:]
    mod_data = filter(lambda x: x[1] == module_code, data)
    std_data = {}

    for sid, mod, ca, mark in mod_data:
        if not sid in std_data:
            std_data[sid] = {}
        std_data[sid][ca] = int(mark)

    ranked = [(s, sum(std_data[s].values())) for s in std_data]    
    ranked.sort(key=lambda x:x[1], reverse=True)

    cutoff = ranked[max(0,len(ranked)//10-1)][1]   
    res = {}
    for sid, score in ranked:
        if score >= cutoff:
            res[sid] = (std_data[sid]['Midterm'],
                        std_data[sid]['PE'],
                        std_data[sid]['Project'])
    return res


# Test cases
def test_q2a():
    print(statistics("evil.csv", "CS1010E"))
    print(statistics("evil.csv", "MA1105"))
    print(statistics("evil.csv", "CM1101"))

def test_q2b():
    print(top_students('evil.csv', 'CS2105') ==
          { 'A00584X': (20, 11, 12), 'A00862H': (19, 13, 14),
            'A00249V': (17, 15, 15), 'A00270U': (17, 11, 15),
            'A00691H': (17, 15, 10), 'A00547W': (19, 12, 15),
            'A00619O': (14, 13, 15) })
    print(top_students('evil.csv', 'CM1101') ==
          { 'A00732A': (16, 13, 15) })
    print(top_students('evil.csv', 'EG1109') ==
          { 'A00060A': (17, 12, 15), 'A00467J': (16, 14, 14),
            'A00897P': (18, 15, 10), 'A00051B': (19, 14, 12),
            'A00148Y': (19, 12, 14), 'A00911R': (19, 12, 12), 
            'A00642Y': (14, 14, 15), 'A00700Y': (18, 15, 15) })

# Uncomment to test
test_q2a()
test_q2b()

##############
# Question 3 #
##############

class Artifact:
    def __init__(self, name, charges, magics):
        self.name = name
        self.charges = charges
        self.magics = magics
        self.masters = []
        
    def get_name(self):
        return self.name
    def get_charges(self):
        return self.charges
    def get_magics(self):
        return self.magics    
    def get_masters(self):
        return tuple(m.name for m in self.masters if self in m.items)

    def choose(self, sorcerer):
        if sorcerer in self.masters:
            return sorcerer.get_name() + " is already chosen by " + self.get_name()
        else:
            self.masters.append(sorcerer)
            return self.get_name() + " chooses " + sorcerer.get_name()
        
    def abandon(self, sorcerer):
        if sorcerer in self.masters:
            self.masters.remove(sorcerer)
            return self.get_name() + " abandons " + sorcerer.get_name()
        else:
            return sorcerer.get_name() + " is not chosen by " + self.get_name()
        
class Sorcerer:
    def __init__(self, name):
        self.name  = name
        self.magics = {}
        self.items = []
        
    def get_name(self):
        return self.name
    def get_artifacts(self):
        return tuple(map(lambda x: x.name, self.items))
    def get_magics(self):        
        d = {}
        for item in self.items:
            # check if item has charges
            if item.charges == 0:
                continue
            # check if master of an item
            if item.masters and self not in item.masters:
                continue            
            for skill in item.magics:
                d[skill] = self.magics[skill]                        
        return d
    
    def equip(self, artifact):
        if artifact in self.items:
            return self.get_name() + " is already equipping the " + artifact.get_name()
        else:
            self.items.append(artifact)            
            for magic in artifact.magics:
                if magic not in self.magics:
                    self.magics[magic] = 1
            return self.get_name() + " equips " + artifact.get_name()
        
    def unequip(self, artifact):
        if artifact in self.items:
            self.items.remove(artifact)
            return self.get_name() + " unequips " + artifact.get_name()
        else:
            return self.get_name() + " is not equipped with the " + artifact.get_name()

    def train(self):
        magics = self.get_magics()
        if magics:
            magic = min(magics, key=lambda x:self.magics[x])
            self.magics[magic] += 1
            return self.get_name() + " trains " + magic + " to level " + str(self.magics[magic])
        else:
            return self.get_name() + " does not have any magic"
    
    def chant(self, spell):
        # find items that has spell and charges
        items = [i for i in self.items if i.charges > 0 and spell in i.magics]
        if items:            
            # get item with highest charges
            item = max(items, key=lambda i: i.charges)
            item.charges -= self.magics[spell]
            return self.get_name() + " does " + spell + " with " + item.get_name()
        else:        
            return self.get_name() + " cannot " + spell   

# Test cases
def test_q3():
    eye_of_agamotto = Artifact("Eye of Agamotto", 3, ("Time magic", "Levitation", "Hypnosis"))
    cloak_of_levitation = Artifact("Cloak of Levitation", 2, ("Levitation",))

    silver_dagger = Sorcerer("Silver Dagger")
    stephen_strange = Sorcerer("Doctor Strange")

    print('stephen_strange.get_name():\t', stephen_strange.get_name() == "Doctor Strange")
    print('silver_dagger.get_magics():\t', silver_dagger.get_magics() == {})
    print('eye_of_agamotto.get_name():\t', eye_of_agamotto.get_name() == "Eye of Agamotto")
    print('eye_of_agamotto.get_magics():\t', sorted(eye_of_agamotto.get_magics()) == ['Hypnosis', 'Levitation', 'Time magic'])
    print('silver_dagger.equip(eye_of_agamotto):\t', silver_dagger.equip(eye_of_agamotto) == "Silver Dagger equips Eye of Agamotto")
    print('silver_dagger.equip(eye_of_agamotto):\t', silver_dagger.equip(eye_of_agamotto) == "Silver Dagger is already equipping the Eye of Agamotto")
    print('silver_dagger.get_magics():\t', silver_dagger.get_magics() == {'Levitation': 1, 'Time magic': 1, 'Hypnosis': 1})
    print('silver_dagger.unequip(cloak_of_levitation):\t', silver_dagger.unequip(cloak_of_levitation) == "Silver Dagger is not equipped with the Cloak of Levitation")
    print('silver_dagger.equip(cloak_of_levitation):\t', silver_dagger.equip(cloak_of_levitation) == "Silver Dagger equips Cloak of Levitation")
    print('silver_dagger.get_magics():\t', silver_dagger.get_magics() == {'Levitation': 1, 'Time magic': 1, 'Hypnosis': 1})
    print('eye_of_agamotto.get_charges():\t', eye_of_agamotto.get_charges() == 3)
    print('silver_dagger.chant("Levitation"):\t', silver_dagger.chant("Levitation") == "Silver Dagger does Levitation with Eye of Agamotto")
    print('eye_of_agamotto.get_charges():\t', eye_of_agamotto.get_charges() == 2)
    print('eye_of_agamotto.get_masters():\t', eye_of_agamotto.get_masters() == ())
    print('eye_of_agamotto.choose(stephen_strange):\t', eye_of_agamotto.choose(stephen_strange) == "Eye of Agamotto chooses Doctor Strange")
    print('silver_dagger.get_magics():\t', silver_dagger.get_magics() == {'Levitation': 1})
    print('stephen_strange.get_magics():\t', stephen_strange.get_magics() == {})
    print('eye_of_agamotto.get_masters():\t', eye_of_agamotto.get_masters() == ())
    print('silver_dagger.unequip(eye_of_agamotto):\t', silver_dagger.unequip(eye_of_agamotto) == "Silver Dagger unequips Eye of Agamotto")
    print('stephen_strange.equip(eye_of_agamotto):\t', stephen_strange.equip(eye_of_agamotto) == "Doctor Strange equips Eye of Agamotto")
    print('stephen_strange.get_magics():\t', stephen_strange.get_magics() == {'Levitation': 1, 'Time magic': 1, 'Hypnosis': 1})
    print('eye_of_agamotto.get_masters():\t', eye_of_agamotto.get_masters() == ('Doctor Strange',))
    print('stephen_strange.train():\t', stephen_strange.train() in ("Doctor Strange trains Levitation to level 2",
                                                                    "Doctor Strange trains Hypnosis to level 2",
                                                                    "Doctor Strange trains Time magic to level 2"))
    print('stephen_strange.unequip(eye_of_agamotto):\t', stephen_strange.unequip(eye_of_agamotto) == "Doctor Strange unequips Eye of Agamotto")
    print('eye_of_agamotto.get_masters():\t', eye_of_agamotto.get_masters() == ())
    print('stephen_strange.train():\t', stephen_strange.train() == "Doctor Strange does not have any magic")
    print('stephen_strange.get_magics():\t', stephen_strange.get_magics() == {})
    print('stephen_strange.equip(eye_of_agamotto):\t', stephen_strange.equip(eye_of_agamotto) == "Doctor Strange equips Eye of Agamotto")
    print('stephen_strange.get_magics():\t', stephen_strange.get_magics() in ({'Levitation': 2, 'Time magic': 1, 'Hypnosis': 1},
                                                                              {'Levitation': 1, 'Time magic': 2, 'Hypnosis': 1},
                                                                              {'Levitation': 1, 'Time magic': 1, 'Hypnosis': 2}))
    print('stephen_strange.train():\t', stephen_strange.train() in ("Doctor Strange trains Levitation to level 2",
                                                                    "Doctor Strange trains Hypnosis to level 2",
                                                                    "Doctor Strange trains Time magic to level 2"))
    print('stephen_strange.train():\t', stephen_strange.train() in ("Doctor Strange trains Levitation to level 2",
                                                                    "Doctor Strange trains Hypnosis to level 2",
                                                                    "Doctor Strange trains Time magic to level 2"))
    print('stephen_strange.get_magics():\t', stephen_strange.get_magics() == {'Levitation': 2, 'Time magic': 2, 'Hypnosis': 2})
    print('eye_of_agamotto.choose(silver_dagger):\t', eye_of_agamotto.choose(silver_dagger) == "Eye of Agamotto chooses Silver Dagger")
    print('silver_dagger.equip(eye_of_agamotto):\t', silver_dagger.equip(eye_of_agamotto) == "Silver Dagger equips Eye of Agamotto")
    print('stephen_strange.chant("Hypnosis"):\t', stephen_strange.chant("Hypnosis") == "Doctor Strange does Hypnosis with Eye of Agamotto")
    print('silver_dagger.chant("Time magic"):\t', silver_dagger.chant("Time magic") == "Silver Dagger cannot Time magic")
    print('silver_dagger.chant("Levitation"):\t', silver_dagger.chant("Levitation") == "Silver Dagger does Levitation with Cloak of Levitation")
    print('eye_of_agamotto.get_masters():\t', eye_of_agamotto.get_masters() == ('Doctor Strange', 'Silver Dagger'))
    print('cloak_of_levitation.abandon(silver_dagger):\t', cloak_of_levitation.abandon(silver_dagger) == "Silver Dagger is not chosen by Cloak of Levitation")
    print('eye_of_agamotto.abandon(silver_dagger):\t', eye_of_agamotto.abandon(silver_dagger) == "Eye of Agamotto abandons Silver Dagger")
    
# uncomment to test
test_q3()
