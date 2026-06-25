from calendar import isleap
#******************************************************
#*
#*  CS1010S Re-Practical Exam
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
def num_swaps(candies):
    d = {}
    for c in candies:
        d[c] = candies.count(c)
    return len(candies) - max(d.values())

def num_trades(candies, rules):
    count = 0
    for c in candies:
        seen = []
        while c != 'b':
            if c in seen:           # This part is optional
                return float("inf") # and handles the bonus
            seen.append(c)          # Can be safely removed
            c = rules[c]
            count += 1
    return count


### test cases
def test1a():
    print(num_swaps("rbygo"))
    print(num_swaps("rrbbbg"))
    print(num_swaps("rrrbbbggy"))

def test1b():        
    print(num_trades('rrbbgg', {'r':'b', 'b':'y', 'y':'g', 'g':'o', 'o':'r'}))
    print(num_trades('rbbryy', {'r':'b', 'b':'r', 'y':'r'}))
    print(num_trades('rygop',
                     {'r':'b', 'b':'b', 'y':'b', 'g':'b', 'o':'b', 'p':'b'}))


def test_bonus():
    print(num_trades('rrbbgg', {'r':'b', 'b':'r', 'y':'g', 'g':'y'}))
    print(num_trades('rbbb', {'r':'y', 'b':'r', 'y':'g', 'g':'g'}))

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
def highest_rainfall(fname, start, stop):
    data = read_csv(fname)
    del data[0]

    d = {}
    for row in data:
        if start <= int(row[0]) < stop:
            year = row[0]
            highest = float(row[3])
            if year not in d or d[year][1] < highest:
                d[year] = (row[1], highest)                            
    return d


def rainy(fname, start, stop):
    data = read_csv(fname)
    del data[0]

    d = {}
    for row in data:
        if start <= int(row[0]) < stop:
            year = int(row[0])
            days = int(row[4])
            if year not in d:
                d[year] = 0
            d[year] += days

    for year in d:
        if isleap(int(year)):
            d[year] = round(d[year] / 366 * 100, 2)
        else:
            d[year] = round(d[year] / 365 * 100, 2)    
    return d

### test cases
def test2a():
    print(highest_rainfall('rainfall.csv', 2001, 2011))
    print(highest_rainfall('rainfall.csv', 1980, 1986))

def test2b():
    print(rainy('rainfall.csv', 1975, 1981))
    print(rainy('rainfall.csv', 2010, 2016))


###
### Question 3
###

### Your answer here.
class Sith:
    def __init__(self, name, *powers):
        self.name= "Darth " + name
        self.powers = dict([(p, 0) for p in powers]) # this is like map
        self.master = None
        self.apprentice = None
        self.alive = True
        
    def get_name(self):
        return self.name

    def get_powers(self):
        return tuple(self.powers.items())

    def get_master(self):
        if self.master:
            return self.master.name
        else:
            return None

    def get_apprentice(self):
        if self.apprentice:
            return self.apprentice.name
        else:
            return None

    def take_apprentice(self, apprentice):
        if not self.alive:
            return self.name + " is already dead"
        elif not apprentice.alive:
            return apprentice.name + " is already dead"
        elif self.master or self.apprentice or apprentice.master or apprentice.apprentice:
            return self.name + " cannot take " + apprentice.name + " as an apprentice"
        else:
            self.apprentice = apprentice
            apprentice.master = self
            return self.name + " takes " + apprentice.name + " as an apprentice"

    def train(self, p):
        if not self.alive:
            return self.name + " is already dead"
        if p in self.powers:
            self.powers[p] += 1
            return self.name + " trains " + p + " to level " + str(self.powers[p])
        else:
            return self.name + " has does not know " + p

    def impart(self):
        if not self.alive:
            return self.name + " is already dead"
        if not self.apprentice:
            return self.name + " does not have an apprentice"
        powers = list(filter(lambda p: p not in self.apprentice.powers, self.powers))
        if powers:
            self.apprentice.powers[powers[0]] = 0
            return self.name + " imparts " + powers[0] + " to " + self.apprentice.name
        else:
            return self.name + " has nothing to impart to " + self.apprentice.name
            
    def fight(self, opponent):
        if not self.alive:
            return self.name + " is already dead"
        elif not opponent.alive:
            return opponent.name + " is already dead"
        else:
            score = 0
            # check through the scores
            for p, v in self.powers.items():
                # powers that the other does not have
                if p not in opponent.powers:                    
                    score += 1                    
                # power level is higher
                elif v > opponent.powers[p]:
                    score += 1
                # power level is lower
                elif v < opponent.powers[p]:
                    score -= 1                
            # powers which other has that self doesn't
            score -= len(list(filter(lambda p: p not in self.powers, opponent.powers)))

            if score > 0:
                opponent.die()
                return self.name + " kills " + opponent.name + " in battle"
            elif score < 0:
                self.die()
                return opponent.name + " kills " + self.name + " in battle"
            else:
                return self.name + " and " + opponent.name + " are equally matched"

    def die(self):
        if self.master:
            self.master.apprentice = None
        if self.apprentice:
            self.apprentice.master = None
        self.alive = False


### Test cases
def test3():
    plagueis = Sith("Plagueis", "lightning", "choke") 
    sidious = Sith("Sidious", "shadow")
    maul = Sith("Maul")
    tyranus = Sith("Tyranus")
    vader = Sith("Vader", "hate")

    print("plagueis.get_name():", plagueis.get_name() == 'Darth Plagueis' , sep="\t")
    print("plagueis.get_powers():", dict(plagueis.get_powers()) == {'choke':0, 'lightning':0} , sep="\t")
    print("plagueis.train('choke'):", plagueis.train("choke") == 'Darth Plagueis trains choke to level 1' , sep="\t")
    print("plagueis.train('lightning'):", plagueis.train("lightning") == 'Darth Plagueis trains lightning to level 1' , sep="\t")
    print("plagueis.take_apprentice(sidious):", plagueis.take_apprentice(sidious) == 'Darth Plagueis takes Darth Sidious as an apprentice' , sep="\t")
    print("plagueis.get_apprentice():", plagueis.get_apprentice() == 'Darth Sidious' , sep="\t")
    print("sidious.get_master():", sidious.get_master() == 'Darth Plagueis' , sep="\t")
    print("plagueis.impart():", plagueis.impart() in ['Darth Plagueis imparts choke to Darth Sidious', 'Darth Plagueis imparts lightning to Darth Sidious'] , sep="\t")
    print("sidious.train('lightning'):", sidious.train("lightning") in ['Darth Sidious has does not know lightning', 'Darth Sidious trains lightning to level 1'] , sep="\t")
    print("sidious.train('choke'):", sidious.train("choke") in ['Darth Sidious has does not know choke' ,'Darth Sidious trains choke to level 1'], sep="\t")
    print("sidious.get_powers():", dict(sidious.get_powers()) in [{'choke':1, 'shadow':0}, {'lightning':1, 'shadow':0}], sep="\t")
    print("sidious.take_apprentice(maul):", sidious.take_apprentice(maul) == 'Darth Sidious cannot take Darth Maul as an apprentice' , sep="\t")
    print("sidious.fight(plagueis):", sidious.fight(plagueis) == 'Darth Sidious and Darth Plagueis are equally matched' , sep="\t")
    print("plagueis.impart():", plagueis.impart() in ['Darth Plagueis imparts lightning to Darth Sidious', 'Darth Plagueis imparts choke to Darth Sidious'] , sep="\t")
    print("plagueis.impart():", plagueis.impart() == 'Darth Plagueis has nothing to impart to Darth Sidious' , sep="\t")
    print("sidious.get_powers():", dict(sidious.get_powers()) in [{'choke':1, 'shadow':0, 'lightning':0}, {'choke':0, 'shadow':0, 'lightning':1}], sep="\t")
    print("sidious.fight(plagueis):", sidious.fight(plagueis) == 'Darth Sidious and Darth Plagueis are equally matched' , sep="\t")
    print("sidious.train('shadow'):", sidious.train("shadow") == 'Darth Sidious trains shadow to level 1' , sep="\t")
    print("sidious.fight(plagueis):", sidious.fight(plagueis) == 'Darth Sidious and Darth Plagueis are equally matched' , sep="\t")
    print("sidious.train('lightning'):", sidious.train("lightning") in ['Darth Sidious trains lightning to level 1','Darth Sidious trains lightning to level 2'] , sep="\t")
    print("sidious.fight(plagueis):", sidious.fight(plagueis) == 'Darth Sidious kills Darth Plagueis in battle' , sep="\t")
    print("sidious.take_apprentice(maul):", sidious.take_apprentice(maul) == 'Darth Sidious takes Darth Maul as an apprentice' , sep="\t")
    print("plagueis.train('choke'):", plagueis.train("choke") == 'Darth Plagueis is already dead' , sep="\t")
    print("sidious.impart():", sidious.impart() in ['Darth Sidious imparts choke to Darth Maul', 'Darth Sidious imparts lightning to Darth Maul', 'Darth Sidious imparts shadow to Darth Maul'] , sep="\t")
    print("maul.train(maul.get_powers()[0][0]):", maul.train(maul.get_powers()[0][0]) in ['Darth Maul trains choke to level 1', 'Darth Maul trains lightning to level 1', 'Darth Maul trains shadow to level 1'] , sep="\t")
    print("maul.train(maul.get_powers()[0][0]):", maul.train(maul.get_powers()[0][0]) in ['Darth Maul trains choke to level 2', 'Darth Maul trains lightning to level 2', 'Darth Maul trains shadow to level 2'] , sep="\t")
    print("maul.train(maul.get_powers()[0][0]):", maul.train(maul.get_powers()[0][0]) in ['Darth Maul trains choke to level 3', 'Darth Maul trains lightning to level 3', 'Darth Maul trains shadow to level 3'] , sep="\t")
    print("maul.impart():", maul.impart() == 'Darth Maul does not have an apprentice' , sep="\t")
    print("maul.take_apprentice(tyranus):", maul.take_apprentice(tyranus) == 'Darth Maul cannot take Darth Tyranus as an apprentice' , sep="\t")    
    print("maul.fight(sidious):", maul.fight(sidious) == 'Darth Sidious kills Darth Maul in battle' , sep="\t")
    print("sidious.take_apprentice(tyranus):", sidious.take_apprentice(tyranus) == 'Darth Sidious takes Darth Tyranus as an apprentice' , sep="\t")
    print("vader.train('hate'):", vader.train("hate") == 'Darth Vader trains hate to level 1' , sep="\t")    
    print("vader.fight(tyranus):", vader.fight(tyranus) == 'Darth Vader kills Darth Tyranus in battle' , sep="\t")
    print("sidious.take_apprentice(vader):", sidious.take_apprentice(vader) == 'Darth Sidious takes Darth Vader as an apprentice' , sep="\t")

def print3():
    plagueis = Sith("Plagueis", "lightning", "choke") 
    sidious = Sith("Sidious", "shadow")
    maul = Sith("Maul")
    tyranus = Sith("Tyranus")
    vader = Sith("Vader", "hate")
    
    print('plagueis.get_name():', plagueis.get_name())
    print('plagueis.get_powers():', plagueis.get_powers())
    print('plagueis.train("choke"):', plagueis.train("choke"))
    print('plagueis.train("lightning"):', plagueis.train("lightning"))
    print('plagueis.take_apprentice(sidious):', plagueis.take_apprentice(sidious))
    print('plagueis.get_apprentice():', plagueis.get_apprentice())
    print('sidious.get_master():', sidious.get_master())
    print('plagueis.impart():', plagueis.impart())
    print('sidious.train("lightning"):', sidious.train("lightning"))
    print('sidious.train("choke"):', sidious.train("choke"))
    print('sidious.get_powers():', sidious.get_powers())
    print('sidious.take_apprentice(maul):', sidious.take_apprentice(maul))
    print('sidious.fight(plagueis):', sidious.fight(plagueis))
    print('plagueis.impart():', plagueis.impart())
    print('plagueis.impart():', plagueis.impart())
    print('sidious.get_powers():', sidious.get_powers())
    print('sidious.fight(plagueis):', sidious.fight(plagueis))
    print('sidious.train("shadow"):', sidious.train("shadow"))
    print('sidious.fight(plagueis):', sidious.fight(plagueis))
    print('sidious.train("lightning"):', sidious.train("lightning"))
    print('sidious.fight(plagueis):', sidious.fight(plagueis))
    print('sidious.take_apprentice(maul):', sidious.take_apprentice(maul))
    print('plagueis.train("choke"):', plagueis.train("choke"))
    print('sidious.impart():', sidious.impart())
    print('maul.train(maul.get_powers()[0][0]):', maul.train(maul.get_powers()[0][0]))
    print('maul.train(maul.get_powers()[0][0]):', maul.train(maul.get_powers()[0][0]))
    print('maul.train(maul.get_powers()[0][0]):', maul.train(maul.get_powers()[0][0]))
    print('maul.impart():', maul.impart())
    print('maul.take_apprentice(tyranus):', maul.take_apprentice(tyranus))
    print('maul.fight(sidious):', maul.fight(sidious))
    print('sidious.take_apprentice(tyranus):', sidious.take_apprentice(tyranus))
    print('vader.train("hate"):', vader.train("hate"))
    print('vader.fight(tyranus):', vader.fight(tyranus))
    print('sidious.take_apprentice(vader):', sidious.take_apprentice(vader))

# Uncomment to show sample execution
# print3()

# Uncomment to test sample execution
# test3()
