###
### Question 1
###

# Q1A
def num_cards(h):
    pass


# Q1B
def num_triangles(h):
    pass



# Tests
def test_q1a():
    print(num_cards(1))
    print(num_cards(2))
    print(num_cards(3))
    print(num_cards(4))


def test_q1b():
    for i in range(1, 10):
        print(i, num_triangles(i))


# Uncomment to test
##test_q1a()
##test_q1b()

    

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
# Q2A
def yearly_stats(fname, nric):
    pass


# Q2B
def effective_tax(fname):
    pass



# Tests
def test_q2a():
    print(yearly_stats("tax_data.csv", "G2407965J"))
    print(yearly_stats("tax_data.csv", "G2380503K"))


def test_q2b():
    print(effective_tax("tax_data.csv") == \
        {'2017': 1.95, '2016': 1.02, '2015': 1.02, '2014': 1.02})


##test_q2a()
##test_q2b()




###
### Question 3
###

### Your answer here.
class Kaiju:
    pass

class MegaKaiju:
    pass



# Tests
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


# Uncomment to test question 3
##test_q3()


