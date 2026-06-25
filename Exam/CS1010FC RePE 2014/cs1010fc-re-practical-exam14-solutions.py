################
# Q1 - Warm Up #
################

def fact(n):
    num = 1
    for i in range(1,n+1):
        num = num*i
    return num

def factorial_digit_sum(n):
    num = fact(n)
    count = 0
    while num > 0:
        count += num%10
        num = num // 10
    return count

def factorial_digit_sum(n):
    return sum(list(map(lambda x:int(x),list(str(fact(n))))))

print("factorial_digit_sum(1):"+str(factorial_digit_sum(1)))
print("factorial_digit_sum(2):"+str(factorial_digit_sum(2)))
print("factorial_digit_sum(3):"+str(factorial_digit_sum(3)))
print("factorial_digit_sum(4):"+str(factorial_digit_sum(4)))
print("factorial_digit_sum(5):"+str(factorial_digit_sum(5)))
print("factorial_digit_sum(6):"+str(factorial_digit_sum(6)))
print("factorial_digit_sum(7):"+str(factorial_digit_sum(7)))
print("factorial_digit_sum(8):"+str(factorial_digit_sum(8)))
print("factorial_digit_sum(9):"+str(factorial_digit_sum(8)))
print("factorial_digit_sum(10):"+str(factorial_digit_sum(10)))
print("factorial_digit_sum(11):"+str(factorial_digit_sum(11)))
print("factorial_digit_sum(12):"+str(factorial_digit_sum(12)))



####################
# Q2 - Airport Ops #
####################

# Helper functions

def read_csv(filename):
    with open(filename, 'r') as f:
        lines = tuple(f)[1:] # remove header
        cleaned = tuple(map(lambda x: x[:-1].split(','), lines))
    return cleaned

def mins(time_str):
    hr, m = tuple(map(lambda x: int(x), time_str.split(':')))
    return hr * 60 + m


# Part A

def list_of_carriers(datafile, origin):
    def is_from_origin(x):
        src = x[4].lower()
        if len(src) < len(origin):
            return False
        else:
            return src[:len(origin)] == origin.lower()
            
    flight_data = read_csv(datafile)
    form_origin = tuple(filter(is_from_origin, flight_data))
    carriers = tuple(map(lambda x: x[2], form_origin))
    return list(set(carriers))

print(list_of_carriers('arrivals.csv', 'Jakarta'))
#['GARUDA INDONESIA', 'TIGERAIR MANDALA', 'LION MENTARI AIRLINES', 'SINGAPORE AIRLINES LTD', 'TIGERAIR SINGAPORE', 'VALUAIR', 'INDONESIA AIRASIA', 'THY TURKISH AIRLINES']

print(list_of_carriers('arrivals.csv', 'Kuala Lumpur'))
#['SINGAPORE AIRLINES LTD', 'JETSTAR', 'SILKAIR (SINGAPORE) PTE LTD', 'MALAYSIA AIRLINES', 'AIRASIA', 'TIGERAIR SINGAPORE']

print(list_of_carriers('arrivals.csv', 'San Francisco'))
#['SINGAPORE AIRLINES LTD']


# Evaluation test cases

print(list_of_carriers('arrivals.csv', 'Bangkok'))
#['SINGAPORE AIRLINES LTD', 'THAI AIRASIA', 'TIGERAIR SINGAPORE', 'THAI AIRWAYS INTL LTD', 'JETSTAR', 'SCOOT']

print(list_of_carriers('arrivals.csv', 'Hong Kong'))
#['SCOOT', 'SINGAPORE AIRLINES LTD', 'TIGERAIR SINGAPORE', 'JETSTAR', 'CATHAY PACIFIC AIRWAYS']

print(list_of_carriers('arrivals.csv', 'Manila'))
#['TIGERAIR SINGAPORE', 'JETSTAR', 'SINGAPORE AIRLINES LTD', 'PHILIPPINE AIRLINES', 'CEBU PACIFIC AIR']

'''
Destination counts:
{'Jakarta': 41, 'Kuala Lumpur': 38, 'Hong Kong': 21, 'Bangkok (Suvarnabhumi)': 21, 'Bali-Denpasar': 16, 'Manila': 16, 'Penang': 14, 'Ho Chi Minh': 13, 'Phuket': 12, 'Shanghai': 9, 'Perth': 8, 'Tokyo (Haneda)': 7, 'Taipei': 7, 'Bangkok (Don Mueang)': 7, 'Surabaya': 7, 'Seoul': 7, 'Sydney': 7, 'Melbourne': 6, 'Yangon': 6, 'Subang': 6, 'Beijing': 6, 'Brisbane': 6, 'Hanoi': 5, 'Guangzhou': 5, 'Chennai': 5, 'London': 5, 'New Delhi': 5, 'Medan': 5, 'Dhaka': 4, 'Bandung': 4, 'Dubai': 4, 'Colombo': 4, 'Mumbai': 4, 'Tokyo (Narita)': 3, 'Bangalore': 3, 'Brunei': 3, 'Phnom Penh': 3, 'Koh Samui': 2, 'Osaka': 2, 'Doha': 2, 'Kochi': 2, 'Frankfurt': 2, 'Macau': 2, 'Clark': 2, 'Chengdu': 2, 'Ipoh': 2, 'Kuching': 2, 'Cebu': 2, 'Langkawi': 2, 'Amsterdam': 2, 'Krabi': 2, 'Auckland': 2, 'Shenzhen': 2, 'Kota Kinabalu': 2, 'Zurich': 2, 'Male': 2, 'Paris': 2, 'Yogyakarta': 2, 'Osaka via Taipei': 2, 'Fukuoka': 1, 'Washington DC via Tokyo (Narita)': 1, 'Kunming': 1, 'Barcelona via Milan': 1, 'Tianjin': 1, 'Perth via Bali-Denpasar': 1, 'Ningbo': 1, 'Semarang': 1, 'Darwin': 1, 'Nanchang via Nanning': 1, 'Changsha': 1, 'Manchester via Munich': 1, 'Tioman': 1, 'Solo': 1, 'Hyderabad': 1, 'Seoul via Taipei': 1, 'Tiruchirapally': 1, 'New York (John F Kennedy) via Frankfurt': 1, 'Miri via Kuching': 1, 'Kolkata': 1, 'Helsinki': 1, 'Hangzhou via Fuzhou': 1, 'San Francisco via Seoul': 1, 'Siem Reap': 1, 'Christchurch': 1, 'Mumbai via Chennai': 1, 'Hat Yai': 1, 'Istanbul': 1, 'Chennai via Tiruchirapally': 1, 'Dalian via Xiamen': 1, 'Mandalay via Yangon': 1, 'Dili': 1, 'Seattle via Tokyo (Narita)': 1, 'Adelaide': 1, 'Los Angeles via Tokyo (Narita)': 1, 'Hefei via Haikou': 1, 'Siem Reap via Phnom Penh': 1, 'San Francisco via Hong Kong': 1, 'Nanjing': 1, 'Kuala Terengganu': 1, 'Yangon via Mandalay': 1, 'Cape Town via Johannesburg': 1, 'Palembang': 1, 'Vishakhapatnam': 1, 'Cebu via Kalibo': 1, 'Makassar': 1, 'Shenyang via Guangzhou': 1, 'Lombok': 1, 'Chiang Mai': 1, 'Houston via Moscow': 1, 'Chicago via Hong Kong': 1, 'Port Moresby': 1, 'Hong Kong via Bangkok (Suvarnabhumi)': 1, 'Chongqing': 1, 'Tokyo (Narita) via Taipei': 1, 'Qingdao via Wuxi': 1, 'Addis Ababa via Bangkok (Suvarnabhumi)': 1, 'Balikpapan': 1, 'Da Nang via Siem Reap': 1, 'Jinan via Shenzhen': 1, 'Zhengzhou via Xiamen': 1, 'Nagoya': 1, 'Xiamen': 1, 'Jeddah via Riyadh': 1, 'Melbourne via Auckland': 1, 'Haikou': 1, 'Davao via Cebu': 1, 'Redang': 1, 'Abu Dhabi': 1, 'Coimbatore': 1, 'Kuantan': 1})
'''

# Part B
# - 1 mark for removing cancelled flights.

def gap_mode(filename, start, end):
    data = read_csv(filename)
    data = list(filter(lambda x: x[1] != "", data)) # Remove cancelled flights
    data = list(map(lambda x: mins(x[1]),data))     # Convert all to mins
    data = list(filter(lambda x: x >= mins(start) and x <= mins(end), data)) # Get valid interval
    data.sort()

    gaps = {} # Create a dictionary of gaps to count gaps.
    start = data.pop(0)
    for time in data:
        gap = time - start
        if gap in gaps:
            gaps[gap] += 1
        else:
            gaps[gap] = 1
        start = time

    max_value = max(gaps.values())
    values = list(filter(lambda x: x[1] == max_value, gaps.items()))
    return tuple(map(lambda x: x[0],values))

print(gap_mode('arrivals.csv', '00:00', '23:59'))
#=> (2,)
print(gap_mode('arrivals.csv', '00:00', '12:00'))
#=> (2, 3)

# Evaluation test cases

print(gap_mode('arrivals.csv', '05:00', '05:30'))
#=> (7,)
print(gap_mode('arrivals.csv', '04:00', '12:00'))
#=> (3,)



###################
# Q3 - DotA Mania #
###################

"""
In DoTA, Heroes buy items. Items may be combined into other items.
This combination is done automatically as item "recipes" and
the required items are acquired.

See execution trace at the bottom.

"""

class Item:

    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name


class Recipe(Item):

    def __init__(self, name, lst):
        super().__init__(name)
        self.lst = lst

    def get_name(self):
        return self.name + " Recipe"

    def get_item_name(self):  # Helper method
        return self.name

    def get_items(self):
        return list(self.lst)

class Inventory:

    def __init__(self):
        self.items = []

    def get_items(self):
        return tuple(map(lambda x: x.get_name(), self.items))

    def add(self, item):
        # Cannot add same item twice 
        if not isinstance(item, Item) or (item in self.items):
            return
        
        self.items.append(item)
        self.try_combine()
            
    def try_combine(self):
        # Try to build recipes until no more can be built.
        combination_made = True
        while combination_made:
            combination_made = False
            recipe_list = filter(lambda x: isinstance(x, Recipe),
                                  self.items)
            for r in recipe_list:
                combination_made = self.try_combine_recipe(r) or combination_made
    
    def try_combine_recipe(self, recipe):
        # acquire needed items
        needed = recipe.get_items()
        acquired = []
        for item in self.items:
            if isinstance(item, Recipe):
                continue
            if item.get_name() in needed:
                acquired.append(item)
                needed.remove(item.get_name()) # strike off from list

        # exit if we still need additional items
        if needed:
            return False
            
        # Add the constructed item.
        self.items.append(Item(recipe.get_item_name()))
        # Remove the consumed ingredients/recipe
        self.items.remove(recipe)
        for item in acquired:
            self.items.remove(item)
        return True

# Execution

SnY = Recipe("Sange and Yasha", ["Sange", "Yasha"])
sange = Recipe("Sange", ["Orge Axe", "Belt of Giant Strength"])
yasha = Recipe("Yasha", ["Blade of Alacrity", "Boots of Elvenskin"])
axe = Item("Orge Axe")
belt = Item("Belt of Giant Strength")
blade = Item("Blade of Alacrity")
boots = Item("Boots of Elvenskin")

maginas_items = Inventory()

maginas_items.add(SnY)
print(maginas_items.get_items())
maginas_items.add(sange)
print(maginas_items.get_items())

maginas_items.add(blade)
print(maginas_items.get_items())
maginas_items.add(boots)
print(maginas_items.get_items())
maginas_items.add(yasha)
print(maginas_items.get_items())

maginas_items.add(belt)
print(maginas_items.get_items())
maginas_items.add(axe)
print(maginas_items.get_items())

# OUTPUT: 
"""
('Sange and Yasha Recipe',)
('Sange and Yasha Recipe', 'Sange Recipe')
('Sange and Yasha Recipe', 'Sange Recipe', 'Blade of Alacrity')
('Sange and Yasha Recipe', 'Sange Recipe', 'Blade of Alacrity', 'Boots of Elvenskin')
('Sange and Yasha Recipe', 'Sange Recipe', 'Yasha')
('Sange and Yasha Recipe', 'Sange Recipe', 'Yasha', 'Belt of Giant Strength')
('Sange and Yasha',)
"""

# Test case: repeat items
MKB = Recipe("Monkey King Bar", ["Javelin", "Javelin", "Demon Edge"])
javelin1 = Item("Javelin")
javelin2 = Item("Javelin")
edge = Item("Demon Edge")

maginas_items.add(javelin2)
print(maginas_items.get_items())
maginas_items.add(javelin1)
print(maginas_items.get_items())
maginas_items.add(edge)
print(maginas_items.get_items())
maginas_items.add(MKB)
print(maginas_items.get_items())

# OUTPUT:
"""
('Sange and Yasha', 'Javelin')
('Sange and Yasha', 'Javelin', 'Javelin')
('Sange and Yasha', 'Javelin', 'Javelin', 'Demon Edge')
('Sange and Yasha', 'Monkey King Bar')
"""

print("==== Grading Tests ====")

def test_item_recipe():
    A = Item('A')
    B = Recipe('B', ['A'])
    result = ((A.get_name() == 'A') and
              (B.get_name() == 'B Recipe') and
              isinstance(B, Item) and
              (B.get_items() == ['A']))
    return result
              
def test_add_item():
    A = Item('A')
    B = Recipe('B', ['C'])
    I = Inventory()
    I.add(A)
    I.add(B)
    result = (set(I.get_items()) == set(('A','B Recipe')))
    return result if result else I.get_items()

def test_identical_item():
    A = Item('A')
    B = Recipe('B', ['C'])
    I = Inventory()
    I.add(A)
    I.add(B)
    I.add(A)
    I.add(B)
    result = (I.get_items() == ('A','B Recipe'))
    return result if result else I.get_items()

def test_basic_combine_add_item():
    A = Item('A')
    B = Recipe('B', ['A'])
    I = Inventory()
    I.add(B)
    I.add(A)
    result = (I.get_items() == ('B',))
    return result if result else I.get_items()

def test_basic_combine_add_recipe():
    A = Item('A')
    B = Recipe('B', ['A'])
    I = Inventory()
    I.add(A)
    I.add(B)
    result = (I.get_items() == ('B',))
    return result if result else I.get_items()

def test_collaspe_many_levels():
    B = Item('B')
    Bs = map(lambda x: Recipe('B',['B']), [0]*5)
    I = Inventory()
    for b in Bs:
        I.add(b)
    I.add(B)
    for b in Bs:
        I.add(b)
    result = (I.get_items() == ('B',))
    return result if result else I.get_items()

def test_item_removal():
    A1, A2, A3, A4 = Item('A'), Item('A'), Item('A'), Item('A')
    B, C, D = Item('B'), Item('C'), Item('D')
    J1 = Recipe('J', ['A','A'])
    J2 = Recipe('J', ['A','A'])
    K = Recipe('K', ['C','J','B','J'])
    L = Recipe('L', ['D'])
    M = Recipe('M', ['L','K'])
    I = Inventory()
    I.add(J1)
    I.add(B)
    I.add(L)
    I.add(C)
    I.add(M)
    I.add(D)
    I.add(K)
    I.add(J2)
    I.add(A1)
    I.add(A2)
    I.add(A3)
    I.add(A4)
    result = (I.get_items() == ('M',))
    return result if result else I.get_items()

def test_double_collaspe():
    A = Item('A')
    B = Recipe('B', ['A'])
    C = Recipe('C', ['B'])
    I = Inventory()
    I.add(C)
    I.add(B)
    I.add(A)
    result = (I.get_items() == ('C',))
    return result if result else I.get_items()

def test_double_collaspe_reversed():
    A = Item('A')
    B = Recipe('B', ['A'])
    C = Recipe('C', ['B'])
    I = Inventory()
    I.add(B)
    I.add(C)
    I.add(A)
    result = (I.get_items() == ('C',))
    return result if result else I.get_items()

def test_double_collaspe_item_first():
    A = Item('A')
    B = Recipe('B', ['A'])
    C = Recipe('C', ['B'])
    I = Inventory()
    I.add(A)
    I.add(C)
    I.add(B)
    result = (I.get_items() == ('C',))
    return result if result else I.get_items()    


print("test_item_recipe: " + str(test_item_recipe()))
print("test_add_item: " + str(test_add_item()))
print("test_identical_item: " + str(test_identical_item()))
print("test_basic_combine_add_item: " + str(test_basic_combine_add_item()))
print("test_basic_combine_add_recipe: " + str(test_basic_combine_add_recipe()))
print("test_item_removal: " + str(test_item_removal()))
print("test_collaspe_many_levels: " + str(test_collaspe_many_levels()))
print("test_double_collaspe: " + str(test_double_collaspe()))
print("test_double_collaspe_reversed: " + str(test_double_collaspe_reversed()))
print("test_double_collaspe_item_first: " + str(test_double_collaspe_item_first()))




####################
## GRADING SHCEME ##
####################

# Q1 - fact
# Giveaway!!

# Q2A - Carriers
# [5/5] if all tests passed
# [4/5] if only 'Hong Kong' / 'Bangkok' / both fail
# [3/5] if (Jakarta, KL, Manila) passes but SF fails.

# Q2B - gap_mode
# [3 Max] Correctly obtain list of gaps
#     [0.5] Extracted column
#     [0.5] Filter cancelled flights
#     [0.5] Convert time_str's to int.
#     [0.5] Sort arrival times before taking diff
#     [0.5] Slice out the interval
#     [1] Take difference to find gaps
#         - [0.5/1] if there is a minor error.
# [2] Correctly obtain mode(s)
#     [1] Obtain one mode
#     [1] Obtain all modes correctly
#
# - Deduct as appropriate for minor errors.
# - Grace given if only bug is removing first line from read_csv result.
# - Round up if necessary.
#
# - gap_mode('arrivals.csv', '05:00', '05:30') yields '(7,4)' if one extra line is read. 

# Q3 - DotA
#
# [3] Basics
#     [1] test_item_recipe()
#         - Grace given if only problem is that Recipe does not inherit from Item
#     [1] test_add_item()
#     [1] test_identical_item()
#
# [3] Triggering
#     [1] Combining process triggered both when Item/Recipe added
#         - Should scan recipes at least once.
#     [1] Some attempt at multilevel triggering
#     [1] Correct multilevel triggering and combination
#         - Should be able to handle repeated recipes
#
# [2] Recipe matching
#     [1] Works for some cases / good attempt
#     [1] Works for all cases, incl. repeated item case.
#
# [2] Combiation process
#     [2/2] Both <add product> and <remove ingredients> correct
#     [1/2] One correct / good attempt
#         - Require one correct match, o/w give effort mark under Recipe Matching.
#     [0/2] No attempt
