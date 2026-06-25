###
### Question 1
###

def are_anagrams(str1, str2):
    return sorted(str1) == sorted(str2)


def has_anagrams(words):
    for word in words:
        if len(tuple(filter(lambda x: are_anagrams(word, x), words))) > 1:
            return True
    return False


def find_anagrams(words):
    result = []
    while words:    
        anagrams = tuple(filter(lambda x: are_anagrams(words[0], x), words))
        if len(anagrams) > 1:
            found = []
            for word in anagrams:
                found.append(word)
                words.remove(word)
            result.append(found)
        else:
            words.pop(0)
    return result

def sort(lst):
    return sorted(list(map(sorted, lst)))

def test_q1a():
    print(are_anagrams('dictionary', 'indicatory'))
    print(are_anagrams('listen', 'silent'))
    print(are_anagrams('test', 'exam'))
    print(are_anagrams('melon', 'watermelon'))

def test_q1b():
    print(has_anagrams(['apple', 'banana', 'pear', 'reap']))
    print(has_anagrams(['apple', 'banana', 'pear', 'papaya']))

def test_q1c():
    print(find_anagrams(['actress', 'grudge', 'recasts', 'rugged',
                         'casters', 'apple', 'pear', 'reap']))
    print(find_anagrams(['these', 'aren\'t', 'the', 'anagrams',
                         'you\'re', 'looking', 'for']))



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

# given a town, which year and quarter has the highest price
# for each room type
def find_increase(fname, town):
    def helper(data, col):
        # first filter away empty cells
        data = tuple(filter(lambda x:x[col].isdigit(), data))
        if data:    
            # extract only price
            data = tuple(map(lambda x:int(x[col]), data))
            return max(data) - min(data)
        else:
            return None
    
    data = read_csv(fname)
    data = tuple(filter(lambda x:x[2] == town, data))
    result = {}
    result['3room'] = helper(data, 3)
    result['4room'] = helper(data, 4)
    result['5room'] = helper(data, 5)
    result['exec'] =  helper(data, 6)

    return result
        

# cheapest town for each room type in given year
def cheapest_town(fname, year):
    data = read_csv(fname)
    dic = {}

    del data[0]
    # filter the required year    
    for row in filter(lambda x:int(x[0]) == year, data):        
        town = row[2]
        if town not in dic:
            # each value is a list of list
            dic[town] = [[], [], [], []]
            
        for i in range(3, len(row)):                
            if row[i].isdigit(): 
                dic[town][i-3].append(int(row[i]))
        
    # now compute the annual average of each room for each town
    cost = [{}, {}, {}, {}]
    for town, rooms in dic.items():
        for i in range(len(rooms)):
            if len(rooms[i]):
                cost[i][town] = sum(rooms[i]) / len(rooms[i])

    result = {}
    result['3room'] = min(cost[0].items(), key=lambda x:x[1])
    result['4room'] = min(cost[1].items(), key=lambda x:x[1])
    result['5room'] = min(cost[2].items(), key=lambda x:x[1])
    result['exec'] = min(cost[3].items(), key=lambda x:x[1])
    return result

def test_q2a():
    print(find_increase('hdb-resale-prices.csv', 'Ang Mo Kio'))
    print(find_increase('hdb-resale-prices.csv', 'Jurong East'))
        
def test_q2b():
    print(cheapest_town('hdb-resale-prices.csv', 2011))
    print(cheapest_town('hdb-resale-prices.csv', 2013))


##############
# Question 3 #
##############

class Dragon:
    def __init__(self, name, level):
        self.name = name
        self.level = level
        self.trained = []
        self.mount = None

    def get_trainers(self):
        return tuple(map(lambda x:x.name, self.trained))

    def fly(self):
        if self.mount:
            return self.name + " flies around with " + self.mount.name
        else:
            return self.name + " does not have a rider"


class Trainer:
    def __init__(self, name, skill):
        self.name = name
        self.skill = skill
        self.training = {}
        self.trained = []
        self.mounted = None

    def train(self, dragon):
        if dragon not in self.training:
            self.training[dragon] = dragon.level
        
        if self.training[dragon] > self.skill:
            self.training[dragon] -= 1
            return self.name + " failed to train " + dragon.name
        else:
            if self in dragon.trained:
                return dragon.name + " has already been trained"
            else:
                dragon.trained.append(self)
                self.trained.append(dragon)
                return self.name + " successfully trained " + dragon.name

    def has_trained(self, dragon):
        return self in dragon.trained

    def mount(self, dragon):
        if self.mounted:                
            return self.name + " is currently mounted on " + self.mounted.name
        elif dragon.mount:
            return dragon.mount.name + " is currently mounted on " + dragon.name
        elif dragon in self.trained:
            self.mounted = dragon
            dragon.mount = self
            return self.name + " mounts " + dragon.name
        else:
            return self.name + " has not yet trained " + dragon.name

    def dismount(self):
        if self.mounted:
            dragon = self.mounted
            self.mounted = None
            dragon.mount = None
            return self.name + " dismounts from " + dragon.name
        else:
            return self.name + " is not mounted"
                        
    def trained_dragons(self):
        return tuple(map(lambda x:x.name,
                         filter(lambda x:self in x.trained, self.trained)))
    
def test_q3():
    toothless = Dragon("Toothless", 7)
    meatlug = Dragon("Meatlug", 1)
    stormfly = Dragon("Stormfly", 5)
    
    hiccup = Trainer("Hiccup", 4)
    astrid = Trainer("Astrid", 5)
    
    print(astrid.train(stormfly) == 'Astrid successfully trained Stormfly')
    print(astrid.mount(stormfly) == 'Astrid mounts Stormfly')
    print(stormfly.fly() == 'Stormfly flies around with Astrid')

    print(meatlug.fly() == 'Meatlug does not have a rider')
    print(hiccup.mount(meatlug) == 'Hiccup has not yet trained Meatlug')
    print(hiccup.train(meatlug) == 'Hiccup successfully trained Meatlug')
    print(hiccup.train(meatlug) == 'Meatlug has already been trained')
    print(hiccup.mount(meatlug) == 'Hiccup mounts Meatlug')
    print(meatlug.fly() == 'Meatlug flies around with Hiccup')
		  
    print(hiccup.mount(stormfly) == 'Hiccup is currently mounted on Meatlug')
    print(hiccup.dismount() == 'Hiccup dismounts from Meatlug')
    print(hiccup.mount(stormfly) == 'Astrid is currently mounted on Stormfly')
    print(astrid.dismount() == 'Astrid dismounts from Stormfly')
    print(hiccup.mount(stormfly) == 'Hiccup has not yet trained Stormfly')

    print(astrid.trained_dragons() == ('Stormfly',))
    print(hiccup.trained_dragons() == ('Meatlug',))
    print(stormfly.get_trainers() == ('Astrid',))
    print(hiccup.train(stormfly) == 'Hiccup failed to train Stormfly')
    print(hiccup.train(stormfly) == 'Hiccup successfully trained Stormfly')
    print(sorted(stormfly.get_trainers()) == sorted(('Astrid', 'Hiccup')))

    print(hiccup.train(toothless) == 'Hiccup failed to train Toothless')
    print(hiccup.train(toothless) == 'Hiccup failed to train Toothless')
    print(hiccup.train(toothless) == 'Hiccup failed to train Toothless')
    print(hiccup.train(toothless) == 'Hiccup successfully trained Toothless')
    print(hiccup.mount(toothless) == 'Hiccup mounts Toothless')
    print(toothless.fly() == 'Toothless flies around with Hiccup')
    print(sorted(hiccup.trained_dragons()) == sorted(('Meatlug', 'Stormfly', 'Toothless')))
    


##############
# Question 4 #
##############

# Recursive solution 1
def bombblast_recursive1(dimension,bombs,walls,start):
    matrix = []
    for i in range(dimension[0]):
        matrix.append([1]*dimension[1])
    for i in range(dimension[0]):
        for j in range(dimension[1]):
            if (i,j) in bombs:
                matrix[i][j] = [0,'B']
            elif (i,j) in walls:
                matrix[i][j] = [0,'W']
            else:
                matrix[i][j] = [10,'G']    

    def is_wall(row,col):
        if row >= 0 and row < dimension[0] and \
           col >= 0 and col < dimension[1] and \
           matrix[row][col][1] == 'W':
            return True
        return False

    def is_bomb(row,col):
        if row >= 0 and row < dimension[0] and \
           col >= 0 and col < dimension[1] and \
           matrix[row][col][1] == 'B':
            return True
        return False

    def is_normal_cell(row,col):
        if row >= 0 and row < dimension[0] and \
           col >= 0 and col < dimension[1] and \
           matrix[row][col][1] == 'G':
            return True
        return False

    def spread(row,col,direction):
        if direction == 'B':        
            spread(row-1,col,'U')
            spread(row+1,col,'D')
            spread(row,col-1,'L')
            spread(row,col+1,'R')
        else:
            if is_normal_cell(row,col):
                matrix[row][col][0] = 0
                if direction == 'U':
                    spread(row-1,col,direction)
                elif direction == 'D':
                    spread(row+1,col,direction)
                elif direction == 'L':
                    spread(row,col-1,direction)
                elif direction == 'R':
                    spread(row,col+1,direction)
            elif is_bomb(row,col):
                matrix[row][col][1] = 'E'                
                spread(row,col,'B')
    
    row,col = bombs[start][0],bombs[start][1]
    matrix[row][col][1] = 'E'
    spread(row,col,'B')    
    total = 0
    for i in range(dimension[0]):
        for j in range(dimension[1]):
            if matrix[i][j][1] == 'G':
                total += matrix[i][j][0]
    return total

# Recursive solution 2
def bombblast_recursive2(dimension,bombs,walls,start):
    total = (dimension[0]*dimension[1]-(len(bombs)+len(walls)))*10    
    bomblst = list(bombs)
    row,col = bombs[start]
    used_bomblst = [bombs[start]]    
    destroyed_cell_list = []

    def is_wall(row,col):
        if (row,col) in walls:
            return True
        return False

    def is_bomb(row,col):
        if (row,col) in bomblst:
            return True
        return False

    def is_used_bomb(row,col):
        if (row,col) in used_bomblst:
            return True
        return False

    def is_normal_cell(row,col):
        if row >= 0 and row < dimension[0] and \
           col >= 0 and col < dimension[1] and \
           not is_wall(row,col) and not is_bomb(row,col):
            return True
        return False

    def spread(row,col,direction):
        if direction == 'B':
            spread(row-1,col,'U')
            spread(row+1,col,'D')
            spread(row,col-1,'L')
            spread(row,col+1,'R')
        else:            
            if is_normal_cell(row,col) and not is_used_bomb(row,col):
                if not (row,col) in destroyed_cell_list:
                    destroyed_cell_list.append((row,col))
                if direction == 'U':
                    spread(row-1,col,direction)
                elif direction == 'D':
                    spread(row+1,col,direction)
                elif direction == 'L':
                    spread(row,col-1,direction)
                elif direction == 'R':
                    spread(row,col+1,direction)
            elif is_bomb(row,col):
                bomblst.remove((row,col))
                used_bomblst.append((row,col))
                spread(row,col,'B')
                
    bomblst.remove((row,col))
    used_bomblst.append((row,col))
    spread(row,col,'B')        
    return total - len(destroyed_cell_list)*10


# Single loop iterative solution
def bomb_blast(n,m,bombs,walls,start):    
    total = (n*m-(len(bombs)+len(walls)))    
    bomblst = list(bombs)
    bomblst.remove(bombs[start])
    used_bomblst = [bombs[start]]
    blast_queue = [(bombs[start],'B')]
    destroyed_cell_list = []

    def is_wall(row,col):
        if (row,col) in walls:
            return True
        return False

    def is_bomb(row,col):
        if (row,col) in bomblst:
            return True
        return False
    
    def is_used_bomb(row,col):
        if (row,col) in used_bomblst:
            return True
        return False
    
    def is_normal_cell(row,col):
        if row >= 0 and row < n and \
           col >= 0 and col < m and \
           not is_wall(row,col) and not is_bomb(row,col):
            return True
        return False

    def spread(row,col,direction):
        if is_normal_cell(row,col) and not is_used_bomb(row,col):
            blast_queue.append(((row,col),direction))
        elif is_bomb(row,col):
            blast_queue.append(((row,col),'B'))
            bomblst.remove((row,col))
            used_bomblst.append((row,col))

    while True:
        cur_bomb = blast_queue.pop(0)
        row,col = cur_bomb[0][0], cur_bomb[0][1]
        if cur_bomb[1] == 'B':
            spread(row-1,col,'U')
            spread(row+1,col,'D')
            spread(row,col-1,'L')
            spread(row,col+1,'R')
        else:
            if not cur_bomb[0] in destroyed_cell_list:
                destroyed_cell_list.append(cur_bomb[0])
            if cur_bomb[1] == 'U':
                spread(row-1,col,'U')
            if cur_bomb[1] == 'D':
                spread(row+1,col,'D')
            if cur_bomb[1] == 'L':
                spread(row,col-1,'L')
            if cur_bomb[1] == 'R':
                spread(row,col+1,'R')
        if len(blast_queue) == 0:
            break
    return total - len(destroyed_cell_list)

def test_q4():
    print(bomb_blast(6, 5,
                     ((1, 1), (3, 1), (3, 3), (5, 4)),
                     ((3, 0), (4, 2), (1, 3)),
                     0) == 12)          
    print(bomb_blast(6, 7,
                     ((1, 1), (4, 1), (1, 5), (4, 5)),
                     ((2, 5),),
                     1) == 20)
    print(bomb_blast(1, 1,
                     ((0, 0),),
                     (),
                     0) == 0)
    print(bomb_blast(4, 4,
                     ((1, 1), (3, 1), (1, 3), (3, 3), (2, 2)),
                     (),
                     4) == 5)
