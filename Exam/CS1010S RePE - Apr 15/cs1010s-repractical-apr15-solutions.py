# Q1

# One-liner way
def is_substring(word, string):
    return word in string

# Recursive way
def is_substring(word, string):
    if len(string) < len(word):
        return False
    elif word == string[:len(word)]:
        return True
    else:
        return is_substring(word, string[1:])

# Using iteration
def is_subseq(word, string):
    # create two pointers
    i, j = 0, 0
    while i < len(word) and j < len(string):        
        if word[i] == string[j]:
            i += 1
        j += 1
    if i == len(word):
        # we have reached the end of word
        return True
    else:
        # we have reached the end of string
        return False

# Using recursion
def is_subseq(word, string):
    if len(word) > len(string):
        # not enough characters in string
        return False
    if len(word) == 0:
        # we have reached the end of word
        return True
    elif word[0] == string[0]:        
        return is_subseq(word[1:], string[1:])
    else:
        return is_subseq(word, string[1:])

def test_1a():
    print(is_substring('apple', 'pineapple'))
    print(is_substring('pine', 'pineapple'))
    print(is_substring('app', 'pineapple')) 
    print(is_substring('ape', 'pineapple'))
    print(is_substring('peel', 'pineapple'))

def test_1b():
    print(is_subseq('peal', 'pineapple'))
    print(is_subseq('nale', 'pineapple'))
    print(is_subseq('peel', 'pineapple'))
    print(is_subseq('nail', 'pineapple'))


# Q2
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

# testing function - remove from model solution
#def get_min_max_age(filename, gender):
#    data = read_csv(filename)[1:]
#    temp = list(map(lambda x: int(x[6]),filter(lambda x: x[0] == gender,data)))
#    return (min(temp),max(temp))

def mean_length(file, gender, age_range):
    data = read_csv(file)    

    # get data filtered by gender followed by age_range
    data = filter(lambda x: x[0] == gender, data)
    data = filter(lambda x: age_range[0] <= int(x[6]) <= age_range[1], data)
    
    
    # extract only length field and cast to int
    temp = list(map(lambda x: int(x[1]), data))
    
    #compute the mean
    if temp:
        mean = sum(temp)/len(temp)
    else:
        mean = 0

    return mean



def generalized_mean(file, physical, age_groups):
    #helper function to compute mean for given physical characterstic
    #for gender and age_range
    def compute_mean(data, index, gender, age_range):        
        # get data filtered by gender followed by age_range
        data_fil = filter(lambda x: age_range[0] <= int(x[6]) <= age_range[1],\
                          filter(lambda x: x[0] == gender,data))
    
        # extract only the required field and cast to float
        temp = list(map(lambda x: float(x[index]),data_fil))
    
        #compute the mean
        if temp:
            mean = sum(temp)/len(temp)
        else:
            mean = 0

        return mean

    #map each physical characteristic to its index in the table
    ind_map = {'length':1, 'diameter':2, 'height':3, 'width':4, 'shell':5}

    #read in the table
    data = read_csv(file)[1:]
    output = {}

    #generate the required value for each age_range in age_group
    for age_range in age_groups:
        value = (('M', round(compute_mean(data, ind_map[physical], 'M', age_range), 3)),\
                 ('F', round(compute_mean(data, ind_map[physical], 'F', age_range), 3)),\
                 ('I', round(compute_mean(data, ind_map[physical], 'I', age_range), 3)))
        output[age_range] = value

    return output

def rounding(dic):
    return dict(map(lambda y:(y[0], sorted(tuple(map(lambda x:(x[0], round(x[1], 3)), y[1])), key=lambda x: 'A' if x[0] == 'I' else x[0], reverse=True)), dic.items()))

def test_q2a():
    print(mean_length('abalone.csv', 'M', (2, 10)))
    print(mean_length('abalone.csv', 'I', (27, 29)))

def test_q2b():
    print(rounding(generalized_mean('abalone.csv', 'diameter', ((1, 5), (6, 10)))))
    print(rounding(generalized_mean('abalone.csv', 'shell', ((1, 5), (10, 25), (21, 30)))))

# Q3

class Pirate:
    def __init__(self, name, rank):
        self.name = name
        self.rank = rank
        self.ship = None

    def board(self, ship, post):
        if self.ship:
            return self.name + ' is already on board ' + self.ship.name
        if post not in ship.posts:
            return ship.name + ' does not have the post of ' + post
        pirate = ship.posts[post]
        if pirate and pirate.rank > self.rank:
            return 'Post is already occupied by ' + pirate.name
        if pirate and pirate.rank <= self.rank:
            pirate.ship = None
            self.ship = ship
            ship.posts[post] = self
            return self.name + ' kicks ' + pirate.name + ' off ' + ship.name
        else:
            self.ship = ship
            ship.posts[post] = self
            return self.name + ' boards ' + ship.name + ' as ' + post

    def location(self):
        if self.ship:            
            return self.name + ' is on board ' + self.ship.name
        else:
            return self.name + ' is ashore'

    

class Ship:
    def __init__(self, name, posts):
        self.name = name
        self.posts = dict(map(lambda x:(x, None), posts))        
    def sail(self):
        left = tuple(filter(lambda x:x == None, self.posts.values()))
        if left:
            return self.name + ' needs ' + str(len(left)) + ' more crew'
        else:
            return 'Anchors aweigh. ' + self.name + ' sets sail'

    def whois(self, post):
        if post in self.posts:
            pirate = self.posts[post]
            if pirate:
                return self.posts[post].name
            else:
                return None
        else:
            return 'No such post'

    def get_posts(self):
        return tuple(self.posts)

    def get_crew(self):
        return tuple(map(lambda x:x.name, filter(lambda x:x != None, self.posts.values())))

def test_q3():
    black_pearl = Ship('The Black Pearl', ['Captain', 'First Mate', 'Navigator', 'Rigger', 'Cook', 'Janitor'])
    jack_sparrow = Pirate('Jack Sparrow', 10)
    barbossa = Pirate('Hector Barbossa', 11)
    gibbs = Pirate('Joshamee Gibbs', 5)
    pintel = Pirate('Pintel', 1)
    ragetti = Pirate('Ragetti', 1)

    print(sorted(black_pearl.get_posts()) == ['Captain', 'Cook', 'First Mate', 'Janitor', 'Navigator', 'Rigger'])
    print(gibbs.board(black_pearl, 'Captain') == 'Joshamee Gibbs boards The Black Pearl as Captain')
    print(pintel.board(black_pearl, 'Navigator') == 'Pintel boards The Black Pearl as Navigator')
    print(ragetti.board(black_pearl, 'Swordsman') == 'The Black Pearl does not have the post of Swordsman')
    print(black_pearl.whois('Swordsman') == 'No such post')
    print(ragetti.board(black_pearl, 'Navigator') == 'Ragetti kicks Pintel off The Black Pearl')
    print(pintel.location() == 'Pintel is ashore')
    print(jack_sparrow.board(black_pearl, 'Captain') == 'Jack Sparrow kicks Joshamee Gibbs off The Black Pearl')
    print(gibbs.board(black_pearl, 'First Mate') == 'Joshamee Gibbs boards The Black Pearl as First Mate')
    print(black_pearl.sail() == 'The Black Pearl needs 3 more crew')
    print(black_pearl.whois('Captain') == 'Jack Sparrow')
    print(barbossa.board(black_pearl, 'Captain') == 'Hector Barbossa kicks Jack Sparrow off The Black Pearl')
    print(black_pearl.whois('Captain') == 'Hector Barbossa')
    print(barbossa.location() == 'Hector Barbossa is on board The Black Pearl')
    print(sorted(black_pearl.get_crew()) == ['Hector Barbossa', 'Joshamee Gibbs', 'Ragetti'])
    print(pintel.board(black_pearl, 'First Mate') == 'Post is already occupied by Joshamee Gibbs')
    print(black_pearl.whois('Rigger') == None)
    print(pintel.board(black_pearl, 'Rigger') == 'Pintel boards The Black Pearl as Rigger')
    print(sorted(black_pearl.get_crew()) == ['Hector Barbossa', 'Joshamee Gibbs', 'Pintel', 'Ragetti'])
    print(Pirate('Cotton', 3).board(black_pearl, 'Cook') == 'Cotton boards The Black Pearl as Cook')
    print(Pirate('Scrum', 1).board(black_pearl, 'Janitor') == 'Scrum boards The Black Pearl as Janitor')
    print(black_pearl.sail() == 'Anchors aweigh. The Black Pearl sets sail')
    print(jack_sparrow.location() == 'Jack Sparrow is ashore')
    rowboat = Ship('a rowboat', ['Captain'])
    print(jack_sparrow.board(rowboat, 'Captain') =='Jack Sparrow boards a rowboat as Captain')
    print(rowboat.sail() == 'Anchors aweigh. a rowboat sets sail')

    
# evaluation test cases
q3test = {}

# test board
def test_board():
    pearl = Ship('The Black Pearl', ['Captain'])
    jack = Pirate('Jack Sparrow', 1)
    return (jack.board(pearl, 'Captain'), jack.board(pearl, 'Captain'))
q3test[test_board] = ('Jack Sparrow boards The Black Pearl as Captain', 'Jack Sparrow is already on board The Black Pearl')
    
# test failing to board
def bad_post():
    pearl = Ship('The Black Pearl', ['Captain'])
    jack = Pirate('Jack Sparrow', 1)
    return jack.board(pearl, 'First Mate')

# test fail occupied post
def bad_post():
    pearl = Ship('The Black Pearl', ['Captain'])
    jack = Pirate('Jack Sparrow', 1)
    barbossa = Pirate('Hector Barbossa', 2)
    barbossa.board(pearl, 'Captain')
    return jack.board(pearl, 'Captain')

# test location
def test_location():
    pearl = Ship('The Black Pearl', ['Captain'])
    jack = Pirate('Jack Sparrow', 1)
    return (jack.location(), jack.board(pearl, 'Captain'), jack.location())

# test get_posts
def test_get_posts():
    result = [Ship('ship', ['Captain']).get_posts()]
    result.append(Ship('ship', ['Captain', 'First Mate']).get_posts())
    result.append(Ship('ship', ['Cook', 'Chef']).get_posts())
    return list(map(sorted, result))
    
# test get_crew
def test_get_crew():
    pearl = Ship('The Black Pearl', ['Captain', 'First Mate'])
    jack = Pirate('Jack Sparrow', 1)
    barbossa = Pirate('Hector Barbossa', 2)
    result = [pearl.get_crew()]
    jack.board(pearl, 'First Mate')
    result.append(pearl.get_crew())
    barbossa.board(pearl, 'Captain')
    result.append(pearl.get_crew())
    return list(map(sorted, result))

# whois
def test_whois():
    pearl = Ship('The Black Pearl', ['Captain', 'First Mate'])
    jack = Pirate('Jack Sparrow', 1)
    barbossa = Pirate('Hector Barbossa', 2)
    result = [pearl.whois('Cook')]
    result.append(pearl.whois('Captain'))
    jack.board(pearl, 'Captain')
    result.append(pearl.whois('Captain'))                  
    return result

# test kicking crew
def test_kicking_post():
    pearl = Ship('The Black Pearl', ['Captain'])
    jack = Pirate('Jack Sparrow', 1)
    barbossa = Pirate('Hector Barbossa', 1)
    jack.board(pearl, 'Captain')    
    return (barbossa.board(pearl, 'Captain'), jack.location(), pearl.get_crew(), pearl.whois('Captain'))

# test sail
def test_sail():
    pearl = Ship('The Black Pearl', ['Captain', 'First Mate'])
    jack = Pirate('Jack Sparrow', 1)
    barbossa = Pirate('Hector Barbossa', 2)
    result = [pearl.sail()]
    jack.board(pearl, 'Captain')
    result.append(pearl.sail())
    barbossa.board(pearl, 'First Mate')
    result.append(pearl.sail())
    return result

for fn, out in q3test.items():
    print(fn() == out)


