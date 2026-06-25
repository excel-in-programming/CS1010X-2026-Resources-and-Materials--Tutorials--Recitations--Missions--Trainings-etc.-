###
### Question 1
###


# Q1A
def num_cards(h):
    if h == 1:
        return 2
    else:
        return num_cards(h-1) + 2*h+(h-1)


#Q1B
def num_triangles(h):
    if h == 1:
        return 0
    else:
        num = 0
        # upright triangles, each level adds (h-1)+(h-2)+...+2+1 triangles
        for i in range(1, h):  
            num += i
        # inverted triangles, each level adds (h-1)+(h-3)+...+1 triangles
        for i in range(h-1, 0, -2):
            num += i
        return num + num_triangles(h-1)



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

#Q2A
def yearly_stats(fname, nric):
    # filter out person info
    person_data = list(filter(lambda x:x[0] == nric, read_csv(fname)))

    # extract year and tax paid
    year_data = list(map(lambda x: int(x[1]), person_data))
    tax_paid = list(map(lambda x: int(x[3]), person_data))

    # return the stats
    return (min(year_data),
            max(year_data),
            min(tax_paid),
            max(tax_paid),
            round(sum(tax_paid)/len(tax_paid), 2))


#Q2B
def effective_tax(fname):
    data = read_csv(fname)
    
    d = {}
    del data[0]  # remove the header row
    # pivot data by year
    for row in data:
        year = row[1]
        if year not in d:
            d[year] = []

        rebates = sum(map(lambda x:int(x), row[4:]))
        tax = int(row[3]) * 100/(int(row[2]) - rebates)
        
        d[year].append(tax)

    # find average for each year
    for year, taxes in d.items():
        d[year] = round(sum(taxes)/len(taxes), 2)

    return d

  
###
### Question 3
###

class Kaiju:
    def __init__(self, name, category, attacks):
        self.name = name
        self.health = 10 ** category
        self.attacks = list(attacks)
        self.mega = None  

    ## Optional helper method
    def is_alive(self):
        return self.health > 0

    def get_health(self):
        if self.mega:  # if mega the behave like mega
            return self.mega.get_health()
        return self.health

    def damage(self, amount):
        if self.mega:  # if mega the behave like mega
            return self.mega.damage(amount)
        if not self.is_alive():
            return f"{self.name} is already dead"
        self.health -= amount
        if self.health <= 0:
            return f"{self.name} takes {amount} damage and dies"
        else:
            return f"{self.name} takes {amount} damage"

    def attack(self, move):
        if self.mega:  # if mega the behave like mega
            return self.mega.attack(move)
        if not self.is_alive():
            return f"{self.name} is already dead"
        if move not in self.attacks:
            return f"{self.name} does not know {move}"
        return f"{self.name} performs {move} attack"     

    def merge(self, *kaijus):
        if self.mega:
            return self.mega.merge(*kaijus)
        for k in kaijus:
            if k.mega:
                return f"{k.name} is already a Mega-Kaiju"
        # create a new megakaiju
        mega = MegaKaiju(kaijus + (self,))

        return mega
        

class MegaKaiju(Kaiju):
    def __init__(self, kaijus):
        super().__init__("MegaKaiju", 0, [])  # provide dummy capacity
        self.health = 0  # reset health to 0
        self.merge(*kaijus)
         
    def merge(self, *kaijus):
        for k in kaijus:
            if k.mega:
                return f"{k.name} is already a Mega-Kaiju"
        for k in kaijus:
            self.health += k.health
            self.attacks.extend(k.attacks)
            k.mega = self



# Test cases
def test_q3():
    knifehead = Kaiju("Knifehead", 3, ("Headbutt", "Snapping jaws"))
    rajin = Kaiju("Rajin", 5, ("Electric jaw", "Morphic skull", "Shredding bite"))
    hajuka = Kaiju("Hajuka", 4, ("Molten blood",))
    shrikethorn = Kaiju("Shrikethorn", 4, ("Weaponized spines",))
    ripper = Kaiju("Ripper", 1, ())

    _=knifehead.attack('Headbutt'); print(_ == "Knifehead performs Headbutt attack", "\tknifehead.attack('Headbutt'):\t", _)
    _=knifehead.attack('Molten blood'); print(_ == "Knifehead does not know Molten blood", "\tknifehead.attack('Molten blood'):\t", _)
    _=knifehead.damage(500); print(_ == "Knifehead takes 500 damage", "\tknifehead.damage(500):\t", _)
    _=knifehead.get_health(); print(_ == 500, "\tknifehead.get_health():\t", _)
    _=knifehead.damage(500); print(_ == "Knifehead takes 500 damage and dies", "\tknifehead.damage(500):\t", _)
    _=knifehead.attack('Headbutt'); print(_ == "Knifehead is already dead", "\tknifehead.attack('Headbutt'):\t", _)
    _=knifehead.damage(500); print(_ == "Knifehead is already dead", "\tknifehead.damage(500):\t", _)
    _=rajin.attack('Electric jaw'); print(_ == "Rajin performs Electric jaw attack", "\trajin.attack('Electric jaw'):\t", _)
    _=rajin.damage(50000); print(_ == "Rajin takes 50000 damage", "\trajin.damage(50000):\t", _)
    _=rajin.get_health(); print(_ == 50000, "\trajin.get_health():\t", _)
    _=hajuka.get_health(); print(_ == 10000, "\thajuka.get_health():\t", _)
    _=shrikethorn.get_health(); print(_ == 10000, "\tshrikethorn.get_health():\t", _)
    _=rajin.attack('Molten blood'); print(_ == "Rajin does not know Molten blood", "\trajin.attack('Molten blood'):\t", _)
    mega = rajin.merge(hajuka, shrikethorn)
    _=mega.get_health(); print(_ == 70000, "\tmega.get_health():\t", _)
    _=rajin.get_health(); print(_ == 70000, "\trajin.get_health():\t", _)
    _=hajuka.get_health(); print(_ == 70000, "\thajuka.get_health():\t", _)
    _=shrikethorn.attack('Molten blood'); print(_ == "MegaKaiju performs Molten blood attack", "\tshrikethorn.attack('Molten blood'):\t", _)
    _=shrikethorn.attack('Headbutt'); print(_ == "MegaKaiju does not know Headbutt", "\tshrikethorn.attack('Headbutt'):\t", _)
    _=ripper.merge(rajin); print(_ == "Rajin is already a Mega-Kaiju", "\tripper.merge(rajin):\t", _)
    _=rajin.merge(ripper); print(_ == None, "\trajin.merge(ripper):\t", _)
    _=ripper.get_health(); print(_ == 70010, "\tripper.get_health():\t", _)
    _=mega.damage(50000); print(_ == "MegaKaiju takes 50000 damage", "\tmega.damage(50000):\t", _)
    _=ripper.damage(3000); print(_ == "MegaKaiju takes 3000 damage", "\tripper.damage(3000):\t", _)
    _=rajin.attack('Weaponized spines'); print(_ == "MegaKaiju performs Weaponized spines attack", "\trajin.attack('Weaponized spines'):\t", _)
    _=shrikethorn.damage(18000); print(_ == "MegaKaiju takes 18000 damage and dies", "\tshrikethorn.damage(18000):\t", _)
    _=mega.attack('Weaponized spines'); print(_ == "MegaKaiju is already dead", "\tmega.attack('Weaponized spines'):\t", _)

#display_q3(sample)
