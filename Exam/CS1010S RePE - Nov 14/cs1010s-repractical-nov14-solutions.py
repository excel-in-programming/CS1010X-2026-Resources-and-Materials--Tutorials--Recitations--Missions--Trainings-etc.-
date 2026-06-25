# CS1010S AY2014/2015 Semester 1 
# Solutions for Practical Exam
#

# Problem 1
# ------------
def interleave(s1, s2):
    s = ''
    for i in range(len(s1)):
        s += s1[i] + s2[i]
    return s

print("interleave('abcde', '12345')", interleave('abcde', '12345'))
print("interleave('Happy', 'Daddy')", interleave('Happy', 'Daddy'))
print("interleave('AAAAA', 'aaaaa')", interleave('AAAAA', 'aaaaa'))

def full_interleave(s1, s2, n):
    s = ''
    i = 0
    while i < len(s1) or i < len(s2):
        s += s1[i:i+n] + s2[i:i+n]
        i += n
    return s

# Alternate solution
def full_interleave(s1, s2, l):
    if len(s1)>=l and len(s2)>=l:
        return s1[:l]+s2[:l]+full_interleave(s1[l:],s2[l:],l)
    elif len(s1)>=l:
        return s1[:l]+s2+full_interleave(s1[l:],"",l)
    else:
        return s1+s2
 
print("full_interleave('abcdefgh', '12345', 2)", 
      full_interleave('abcdefgh', '12345', 2))
print("full_interleave('abcd', '1234567', 3)"  , 
      full_interleave('abcd', '1234567', 3))
print("full_interleave('Does', 'Nothing', 10)" ,  
      full_interleave('Does', 'Nothing', 10))
print("full_interleave('This c', 's iool!', 3)", 
      full_interleave('This c', 's iool!', 3))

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

def yearly_avg(fname, cat):

    rows = read_csv(fname)
 
    # map header to index
    header = {}
    for i in range(len(rows[0])):
        header[rows[0][i]] = i
    
    del rows[0] # remove header
    YEAR = header['Year']
    CAT = header['Category']
    PRICE = header['Price']
 
    years = {}
    
    for row in rows:
        if row[CAT] != cat:
            continue

        if row[YEAR] not in years:
            years[row[YEAR]] = []

        years[row[YEAR]].append(int(row[PRICE]))

    for year, prices in years.items():
        years[year] = sum(prices)/len(prices)

    return years


def count_exceptions(fname, cat):

    rows = read_csv(fname)
    # map header to index
    header = {}
    for i in range(len(rows[0])):
        header[rows[0][i]] = i
    
    del rows[0] # remove header
    PRICE = header['Price']
    CAT = header['Category']

    dct = {}
    for row in rows:
        session = (row[0], row[1], row[3])
        if session not in dct:
            dct[session] = {}
        dct[session][row[CAT]] = int(row[PRICE])

    count = 0
    for prices in dct.values():
        if prices[cat] > prices['E']:
            count += 1

    return count

print("yearly_avg('coe-2005-2014.csv', 'A')",
      yearly_avg('coe-2005-2014.csv', 'A'))
print("yearly_avg('coe-2005-2014.csv', 'B')",
      yearly_avg('coe-2005-2014.csv', 'B'))
print("yearly_avg('coe-2005-2014.csv', 'C')",
      yearly_avg('coe-2005-2014.csv', 'C'))
print("yearly_avg('coe-2005-2014.csv', 'D')",
      yearly_avg('coe-2005-2014.csv', 'D'))
print("yearly_avg('coe-2005-2014.csv', 'E')",
      yearly_avg('coe-2005-2014.csv', 'E'))

print("count_exceptions('coe-2005-2014.csv', 'A')",
      count_exceptions('coe-2005-2014.csv', 'A'))
print("count_exceptions('coe-2005-2014.csv', 'B')",
      count_exceptions('coe-2005-2014.csv', 'B'))
print("count_exceptions('coe-2005-2014.csv', 'C')",
      count_exceptions('coe-2005-2014.csv', 'C'))
print("count_exceptions('coe-2005-2014.csv', 'D')",
      count_exceptions('coe-2005-2014.csv', 'D'))
print("count_exceptions('coe-2005-2014.csv', 'E')",
      count_exceptions('coe-2005-2014.csv', 'E'))

# Problem 3
# ------------

class Spaceship:
    def __init__(self, name, loc):
        self.name = name
        self.loc = loc
        self.passengers = []

    # Required
    def location(self):
        return self.loc

    # Required
    # Only go if at least there is one passenger
    # and one of the passenger is aware of the planet,
    def go_to(self, planet):
        if self.passengers!=[]:
            # If there are passengers
            all_planets = []
            for p in self.passengers:
                all_planets.extend(p.planets)
            # and they know of the planet
            if planet in all_planets:
                self.loc = planet
                return self.name + " travels to " + planet
            else:
                return planet + " is not a known location"
        else:
            return self.name + " does not have any guardians on board"

    def contains(self):
        result = []
        for p in self.passengers:
            result.append(p.name)
        return result

class Guardian:
    def __init__(self, name, current, *planets):
        self.name = name
        self.loc = current
        self.planets = [current] + list(planets)

    # Return the planets that the guardian knows of.
    # Required
    def known_planets(self):
        return self.planets

    # Required
    # When on board a ship, the Guardian share its experience about planets
    # with all the passengers.
    def board(self,ship):
        if self.loc == ship.loc:
            # Update location
            self.loc = ship
            # Update passengers
            ship.passengers.append(self)
            cur_passengers = ship.passengers
            # Get all planets that passengers know of
            all_planets = []
            for p in cur_passengers:
                all_planets.extend(p.planets)

            result = []
            for planet in all_planets:
                if planet not in result:
                    result.append(planet)

            # Update the knowledge of all passengers
            for p in ship.passengers:
                p.planets.clear()
                p.planets.extend(result)

            return self.name + " boards the " + ship.name
        else:
            return self.name + " cannot board the " + ship.name

    # Required
    def location(self):
        if isinstance(self.loc, Spaceship):
            return self.name + " is on the ship " + self.loc.name + \
                   " at the planet " + self.loc.location()
        else:
            return self.name + " is on the planet " + self.loc


# Initialization.
milano = Spaceship("Milano", "Morag")
print(milano.location())

print("------------------")
quill = Guardian("Quill", "Morag","Earth")
print(quill.known_planets())

groot = Guardian("Groot", "Earth", "Xandar")
drax = Guardian("Drax", "Earth", "Nowhere")
gamora = Guardian("Gamora", "Xandar")
rocket = Guardian("Rocket", "Nowhere")


print("------------------")
print(milano.contains())
print(milano.go_to("Earth"))
print(rocket.board(milano))
print(quill.board(milano))
print(milano.go_to("Earth"))
print(milano.go_to("Xandar"))
print(milano.location())
print(milano.contains())

print("------------------")
print(quill.known_planets())
print(groot.known_planets())
print(groot.board(milano))
print(quill.known_planets())
print(groot.known_planets())

print("------------------")
print(drax.board(milano))
print(quill.known_planets())
print(groot.known_planets())
print(drax.known_planets())

print("------------------")
print(milano.go_to("Xandar"))
print(gamora.board(milano))

print("------------------")
print(rocket.location())
print(milano.go_to("Nowhere"))
print(rocket.board(milano))
print(rocket.location())

print(milano.contains())
print(milano.go_to("Earth")) # Let's go and save the Earth

