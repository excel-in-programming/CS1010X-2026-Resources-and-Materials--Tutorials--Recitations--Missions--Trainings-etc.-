import csv
from math import sqrt

##############
# Question 1 #
##############


##################################
# Q1a - Is right angle triangle? #
##################################

def pythagoras(a,b,c):
	## not a triangle!!
    if a == b or b == c or a == c:
        return False
    x1,y1 = a
    x2,y2 = b
    x3,y3 = c
    A = (x1-x2)**2 + (y1-y2)**2
    B = (x1-x3)**2 + (y1-y3)**2
    C = (x2-x3)**2 + (y2-y3)**2
    return (A==B+C) or (B==A+C) or (C==A+B)
# Note that we didn't bother to use sqrt and worked with the
# squares to avoid unnecessary floating point errors in the
# comparisons.
    
def test1a():
    print('=== Q1a ===')
    print(pythagoras((0,0),(1,2),(1,1))==False)
    print(pythagoras((0,0),(1,0),(0,1))==True)
    print(pythagoras((0,0),(2,0),(0,2))==True)

def test1a_e():
    print('=== Q1a_e ===')
    print(pythagoras((1, 0), (2, 0), (1, 0))==False) ## not a triangle
    print(pythagoras((0, 0), (0, 0), (0, 0))==False)
    print(pythagoras((3, 0), (0, -4), (0, 0))==True)
    print(pythagoras((0, 0), (-1, -2), (-1, -1))==False)
    print(pythagoras((0, 5), (0, 3), (0, 4))==False)
    print(pythagoras((0, 1), (3, 1), (3, 7))==True)
    print(pythagoras((-1, 1), (1, 1), (1, -3.5))==True)
   
#test1a()
test1a_e()

#########################
# Q1b - Count triangles #
#########################

def count_triangles(lst):
    
    def combinations(lst,n):  # combinations of n elements
        if n==1:
            return list(map(lambda x: [x],lst))
        elif len(lst)==n:
            return [list(lst)]
        else:
            first = lst[0]
            rest = lst[1:]
            return list(map(lambda x: [first]+x, combinations(rest,n-1))) + combinations(rest,n)
    return len(list(filter(lambda x: pythagoras(*x), combinations(lst,3))))

#Alternative
def count_triangles(lst):
    result = []
    for i in range(len(lst)):
        for j in range(i+1,len(lst)):
            for k in range(j+1,len(lst)):
                result.append((lst[i],lst[j],lst[k]))
    return len(list(filter(lambda x: pythagoras(*x),result)))

def test1b():
    print('=== Q1b ===')
    print(count_triangles(((0,0),(1,0),(0,1)))==1)
    print(count_triangles(((0,0),(1,1),(2,1)))==0)
    print(count_triangles(((0,0),(1,0),(0,1),(-1,-2)))==2)  # [[(0, 0), (1, 0), (0, 1)], [(1, 0), (0, 1), (-1, -2)]]
    print(count_triangles(((0,0),(1,0),(0,1),(1,1)))==4)

def test1b_e():
    print('=== Q1b_e ===')
    print(count_triangles(((0, 0), (1, 0), (0, 1), (5, 6), (0, 3), (4, 0), (0, 5))) == 8)
    print(count_triangles(((-1, 0), (0, 1), (0, 3), (4, 0), (0, 5), (1, 0))) == 1)
    print(count_triangles(((1, 0), (2, 0), (3, 0), (4, 0))) == 0)
    print(count_triangles(((3, 0), (0, 4), (0, 0))) == 1)
    print(count_triangles(((0, 4), (0, 0), (3, 0), (0, -2), (3, -2), (-5, 0), (-5, -2))) == 16)
    

#test1b()
test1b_e()

 
###########################
# Q2 - Finding Happiness  #
###########################
# These functions are provided for you
# Do not make any changes to them
def approx(a,b):
    return (a-b)*(a-b)<0.0000001

def read_csv(filename):  # provided
    with open(filename, 'r') as f:
        lines = csv.reader(f, delimiter=',')
        return tuple(lines)

def get_all_countries(data_map):
    countries = []
    for v in data_map.values():
        for k in v.keys():
            if k not in countries:
                countries.append(k)
    return countries
 
#######
# Q2A #
#######


stats = ['GDP', 'Social', 'HLE', 'Freedom', 'Generosity']

def parse_data(filename):
    results = {}
    data = read_csv(filename)
    for country,year,gdp,social,hle,freedom,generosity in data[1:]:
        year = int(year)
        if year not in results:
            results[year] = {}
        if country not in results[year]:
            results[year][country] = {}
        if gdp != "":
            results[year][country]['GDP'] = float(gdp)
        if social != "":
            results[year][country]['Social']= float(social)
        if hle != "":
            results[year][country]['HLE'] = float(hle)
        if freedom != "":
            results[year][country]['Freedom']= float(freedom)
        if generosity != "":
            results[year][country]['Generosity']=float(generosity)
    return results

def print_value(report, year, country, metric):
    try:
    	return report[year][country][metric]
    except KeyError as e:
    	return str(e)


def test2a():
    print('=== Q2a ===')
    report = parse_data("happiness.csv")
    print(report[2017]['India']['Social'] == 0.6067674756)
    print(report[2013]['Singapore']['GDP'] == 11.2714776993)
    print(report[2014]['Brazil']['Generosity'] == -0.1286974549)
    print(report[2008]['Austria']['Freedom'] == 0.8790692687)
    print(report[2011]['Chile']['HLE'] == 68.6461639404)
    try:
        report[2007]['Canada']['Social']
    except KeyError as e:
        print(e)

def test2a_e():
    print('=== Q2a_e ===')
    report = parse_data("happiness.csv")
    print(approx(print_value(report, 2015, 'Peru', 'Social'), 0.7984183431) == True)
    print(print_value(report, 2003, 'Peru', 'Social') == '2003')
    print(print_value(report, 2014, 'Algeria', 'Freedom') == "'Freedom'")
    print(len(parse_data("empty.csv")) == 0)
    print(len(parse_data("happiness.csv")) == 13)
    print((2002 in parse_data("happiness.csv")) == False)
    print(('China' in parse_data("happiness.csv")[2017]) == True)
    print((2050 in parse_data("new-happiness.csv")) == True)
    print(('New Country' in parse_data("new-happiness.csv")[2013]) == True)
    print(len(get_all_countries(parse_data('new-happiness.csv'))) == 77)
    print(print_value(parse_data('new-happiness.csv'), 2005, 'Poland', 'Generosity') == "'Generosity'")
     
    
test2a()
test2a_e()

#######
# Q2B #
#######

def get_countries(filename,*conditions):
    data = parse_data(filename)
    result = get_all_countries(data)
    for i in range(len(conditions)):
        satisfied = []
        for y in data:
            for c in data[y]:
                try:
                    if conditions[i](y,data[y][c]) and c not in satisfied:
                        satisfied.append(c)
                except:
                    pass # data doesn't exist
        for c in result.copy():
            if c not in satisfied:
                result.remove(c)
    return result

## Tests ##
def test2b():
    print('=== Q2b ===')
    print(get_countries("happiness.csv", lambda y, c: y >= 2012 and c['GDP'] > 11))
    print(get_countries("happiness.csv", lambda y, c: y >= 2012 and c['GDP'] > 11, lambda y, c: y == 2011 and c['Social'] > 0.9)) #['Ireland', 'Singapore', 'Luxembourg']
    print(get_countries("happiness.csv", lambda y, c: y == 2012 and c['GDP'] > 11, lambda y, c: y == 2011 and c['Social'] > 0.9)) #['Luxembourg']
    print(get_countries("happiness.csv", lambda y, c: y > 2020 and c['GDP'] > 0)) # []

def test2b_e():
    print('=== Q2b_e ===')
    print(get_countries('empty.csv', lambda y, c: True) == [])
    print(len(get_countries('happiness.csv', lambda y, c: True)) == 164)
    print(get_countries('happiness.csv', lambda y, c: y == 2017, lambda y, c: c['HLE'] > 60, lambda y, c: False) == [])
    print(('Malta' in get_countries('happiness.csv',
                                   lambda y, c: y == 2017,
                                   lambda y, c: c['HLE'] > 70, lambda y, c: True)) == True)
    print(len(get_countries('happiness.csv')) == 164)
    print(get_countries('happiness.csv', lambda y, c: True, lambda y, c: False) == [])
    print(('Norway' in get_countries('happiness.csv',
                                    lambda y, c: y == 2017,
                                    lambda y, c: c['HLE'] > 70,
                                    lambda y, c: y == 2013 and c['Social'] > 0.5)) == False)
    
          

#test2b()
test2b_e()

#######
# Q2C #
#######
def predict(filename, country, metric, year):
    data = parse_data(filename)
    values = []
    for y in data:
        try:
            values.append((y, data[y][country][metric]))
        except:
            pass # data doesn't exist
    n = len(values)
    if n > 1:
        sum_x = sum(list(map(lambda x: x[0],values)))
        sum_x2 = sum(list(map(lambda x: x[0]*x[0],values)))
        sum_y = sum(list(map(lambda x: x[1],values)))
        sum_xy = sum(list(map(lambda x: x[0]*x[1],values)))
        a = (sum_y*sum_x2 - sum_x*sum_xy)/(n*sum_x2-sum_x**2)
        b = (n*sum_xy - sum_x*sum_y)/(n*sum_x2-sum_x**2)
        return a + b*year
    return None
 
## Tests ##
def test2c():
    print('=== Q2c ===')
    print(predict("happiness.csv", "Japan", "GDP", 2050)) # 10.786426327185783
    print(predict("happiness.csv", "Italy", "Social", 2030)) #0.9245298996310285
    print(predict("happiness.csv", "Nigeria", "Generosity", 2019)) # 0.018709013077190306

def test2c_e():
    print('=== Q2c_e ===')
    print(predict("happiness.csv", 'KJ', 'Social', 2020) == None)
    print(predict("happiness-incomplete.csv", 'Albania', 'Generosity', 2020) == None)
    print(approx(predict("happiness-incomplete.csv", 'Albania', 'GDP', 2020), 9.44830329075468) == True)
    print(predict("empty.csv", 'France', 'GDP', 2020) == None)
    print(approx(predict("happiness-incomplete.csv", 'Japan', 'GDP', 2050), 10.792155347494843) == True)
    print(approx(predict("happiness-incomplete.csv", 'Kenya', 'HLE', 2050), 85.1121765594603) == True)
    print(approx(predict("happiness.csv", 'United States', 'HLE', 2050), 72.60853195189993) == True)
     
#test2c()
test2c_e()

#########################
# Q3 - Trump-Kim Summit #
#########################

class TripPlanner:

    def __init__(self, filename):
        # add your code here
        self.places = {}
        self.connected  = {}
        self.blocked = {}

        # Do not modify this line.
        self.read(filename)
        
    
    def read(self, filename):   # Provided Helper - do not modify
        data = read_csv(filename)
        for line in data:
            if line[0] == "JOIN":
                to_add = list(filter(lambda x: x !="", line[1:]))
                self.add_junction(*to_add)
            elif line[0] == "BUILDING":
                self.add_place(line[1],line[2])
            else:
                print("Error:", line)

    def add_junction(self,*roads):
        for road in roads:
            if road not in self.connected:
                self.connected[road] = []
                self.blocked[road]= False
            for r in roads:
                if r != road:
                    self.connected[road].append(r)

    def is_connected(self,road1,road2):
        if road1 not in self.blocked or road2 not in self.blocked:
            return "No such road"
        return road2 in self.connected[road1]
        
    def add_place(self,place,road):
        self.places[place] = road

    def get_road(self,place):
        if place not in self.places:
            return  "No such place"
        else:
            return self.places[place]

    def block_road(self, road):
        if road not in self.blocked:
            return "No such road"
        elif self.blocked[road]:
            return False
        else:
            self.blocked[road] = True
            return True

    def unblock_road(self, road):
        if road not in self.blocked:
            return "No such road"
        elif not self.blocked[road]:
            return False
        else:
            self.blocked[road] = False
            return True
        
    def is_blocked(self, road):
        return self.blocked[road]

    def can_reach(self,p1,p2):
        if p1 not in self.places or p2 not in self.places:
            return "No such place"
        if p1 == p2:
            return True
        
        current = self.places[p1]
        destination = self.places[p2]
        if self.is_blocked(current) or self.is_blocked(destination):
            return False
        if current == destination:
            return True

        has_seen = []
        to_try = list(self.connected[current])
        while to_try:
            current = to_try.pop()
            if current == destination:
                return True
            if current not in has_seen and not self.blocked[current]:
                has_seen.append(current)
                to_try.extend(self.connected[current])
        return False
        

## Tests ##
def test3():
    print('=== Q3 ===')
    t = TripPlanner("orchard.csv")
    print(t.can_reach('Gleneagles Hospital', 'St Regis')==True)
    print(t.can_reach('Four Seasons', 'St Regis')==True)
    print(t.can_reach('M&S', 'St Regis')==True)
    print(t.can_reach('Marriot', 'St Regis')==True)
    print(t.can_reach('Shangri La', 'St Regis')==True)
    print(t.is_connected('Tanglin Road', 'Orchard Road A')==True)
    print(t.is_connected('Tanglin Road', 'Paterson Road')==False)
    print(t.get_road('Shangri La')=="Orange Grove Road")
    
    print(t.block_road('Cuscaden Road')==True)
    print(t.block_road('Cuscaden Road')==False)
    print(t.can_reach('Gleneagles Hospital', 'St Regis')==False)
    print(t.can_reach('Four Seasons', 'St Regis')==False)
    print(t.can_reach('M&S', 'St Regis')==False)
    print(t.can_reach('Marriot', 'St Regis')==False)
    print(t.can_reach('Shangri La', 'St Regis')==False)

    print(t.unblock_road('Cuscaden Road')==True)
    print(t.unblock_road('Cuscaden Road')==False)
    print(t.can_reach('Shangri La', 'St Regis')==True)
    print(t.block_road('Orange Grove Road')==True)
    print(t.can_reach('Shangri La', 'St Regis')==False)
    print(t.can_reach('Gleneagles Hospital','Marriot')==True)


##################
# Marking scheme #
##################
# 2.5 marks  - Warm up - blocking and unblocking
#    o 1/2 mark  - block works correctly
#    o 1/2 mark  - block/unblock returns correct error message
#    o 1/2 mark  - unblock works correctly
#    o 1/2 mark  - double block/unblock returns False
#    o 1/2 mark  - is_blocked is correct
# 2 marks  - road and place information stored correctly
#    o 1 mark   - add_roads/is_connected is correct
#    o 1 mark   - add_place/get_road is correct
# 3.5 marks  - Reachable destination correct
#    o 1 mark   - Same start/end correct
#    o 1 mark   - Unreachable destinations return False
#    o 1 mark   - Distinct start and destinations ok
#    o 1/2 mark - "No such place" error correct
# 2 marks  - Blocking implemented correctly
#    o 1/2 mark   - Same start/end correctly blocked
#    o 1 mark   - Unreachable destinations return False
#    o 1/2 mark   - Path recovered correctly after unblocking
    
def test3_e():
    print('=== Q3_e ===')
    print(test_block() == [True, False, 'No such road'])
    print(test_unblock() == [False, True, 'No such road'])
    print(test_is_blocked() == [False, True, False])
    print(test_is_connected() == [True, False, 'No such road', 'No such road'])
    print(test_get_road() == ['Orange Grove Road', 'No such place', 'Cuscaden Road'])
    print(test_can_reach() == [True, True, 'No such place', False])
    print(test_blocking() == [False, False, True])


t = None

def init():
    global t
    t = TripPlanner("orchard.csv")
    
def can_reach(loc1, loc2):
    global t
    if t == None:
        init()
    return t.can_reach(loc1, loc2)
    
def block_road(road):
    global t
    return t.block_road(road)
    
def unblock_road(road):
    global t
    return t.unblock_road(road)
    
def is_connected(road1, road2):
    global t
    return t.is_connected(road1, road2)
    
def get_road(place):
    global t
    return t.get_road(place)

def test_block():
    tp = TripPlanner("orchard.csv")
    v1 = tp.block_road('Cuscaden Road')
    v2 = tp.block_road('Cuscaden Road')
    v3 = tp.block_road('Inexistent')
    return [v1, v2, v3]
    
def test_unblock():
    tp = TripPlanner("orchard.csv")
    v1 = tp.unblock_road('Cuscaden Road')
    tp.block_road('Cuscaden Road')
    v2 = tp.unblock_road('Cuscaden Road')
    v3 = tp.unblock_road('Inexistent')
    return [v1, v2, v3]
    
def test_is_blocked():
    tp = TripPlanner("orchard.csv")
    v1 = tp.is_blocked('Cuscaden Road')
    tp.block_road('Cuscaden Road')
    v2 = tp.is_blocked('Cuscaden Road')
    tp.unblock_road('Cuscaden Road')
    v3 = tp.is_blocked('Cuscaden Road')
    return [v1, v2, v3]
    
def test_is_connected():
    tp = TripPlanner("orchard.csv")
    v1 = tp.is_connected('Orchard Road B', 'Paterson Road')
    v2 = tp.is_connected('Angullia Park', 'Cuscaden Road')
    v3 = tp.is_connected('Unreal', 'Cuscaden Road')
    v4 = tp.is_connected('Angullia Park', 'Unreal')
    return [v1, v2, v3, v4]
    
def test_get_road():
    tp = TripPlanner("orchard.csv")
    v1 = tp.get_road("Shangri La")
    v2 = tp.get_road("Heaven")
    v3 = tp.get_road("St Regis")
    return [v1, v2, v3]
    
def test_can_reach():
    tp = TripPlanner("orchard.csv")
    v1 = tp.can_reach('Shangri La', 'St Regis')
    v2 = tp.can_reach('St Regis', 'St Regis')
    v3 = tp.can_reach('St Regis', 'Home')
    tp.block_road('Orange Grove Road')
    v4 = tp.can_reach('Shangri La', 'Four Seasons')
    return [v1, v2, v3, v4]
    
def test_blocking():
    tp = TripPlanner("orchard-plus.csv")
    tp.block_road('Cuscaden Road')
    v0 = tp.can_reach('St Regis', 'Hotel Jen')
    tp.block_road('Orange Grove Road')
    v1 = tp.can_reach('Shangri La', 'Four Seasons')
    tp.unblock_road('Orange Grove Road')
    v2 = tp.can_reach('Shangri La', 'Four Seasons')
    return [v0, v1, v2]

test3()
test3_e()




 
