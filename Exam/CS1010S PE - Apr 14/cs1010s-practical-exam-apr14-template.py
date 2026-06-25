#******************************************************
#*
#*  CS1010S Practical Exam
#*  AY2013/2014, Semester 2
#*  Matric No: <fill in your matric no here>
#*  Name: <fill in your name here>
#*
#******************************************************

###
### Question 1
###


# Part 1a

def match(item, seq):
    
     # Remove the "pass" keyword below and enter your answer here.
     pass



# Part 1b

def sieve(item, seq):

     # Remove the "pass" keyword below and enter your answer here.
     pass
    

# Tests

def test_1a():
    print("Testing Q1A")
    print(match(2, [1, 3, 4, 1, 5, 2]) == ([2], 1))
    print(match(5, (-2, 3, -5, 1, 5, 5, 'a', 5, 8, 3.0)) == ([5, 5, 5], 3))
    print(match(3.0, (-2, 3, -5, 1, 3.0, 5, 'a', 5, 8, 3.0)) == ([3, 3.0, 3.0], 3))
    print(match(0, (-2, 3, -5, 1, 5, 5, 'a', 5, 8, 3.0))== ([], 0))
    print(match(-22, [-2, 3, -22, 1, 5, 5, 'a', 5, -22, 3.0]) == ([-22, -22], 2))
    print(match('a', [-2, 3, -22, 'hello', 5, 5, 'a', 5, -22, 3.0, 'a']) == (['a', 'a'], 2))
    print("===========================================")         

def test_1b():
    # Keep in mind that your answer might be slightly different
    # because of the ordering, but might still be correct.
    print("Testing Q1B")
    print(sieve(2, (('a', 4), ('b', 'b'), ('c', 2), ('d', 2), (2, 'e'))) == {'d': 2, 'a': 4, 'b': 'b', 'c': 2})
    print(sieve('b', (('a', 4), ('b', 'b'), ('c', 2), ('d', 2), (2,'e'))) == {'d': 2, 2: 'e', 'a': 4, 'c': 2})
    print(sieve((2, 3), (('a', 4), ('b', (2, 3)), ('c', 2), ('d', (2, 3)), ((2, 3),'e'))) == {'d': (2, 3), 'a': 4, 'b': (2, 3), 'c': 2} )
    print(sieve('c', (('a', 4), ('b', [2, 3]), ('c', 2), ('d', (2, 3)), ((2, 3), 'e'))) == {'d': (2, 3), (2, 3): 'e', 'a': 4, 'b': [2, 3]})
    print(sieve(3.0, \
                [('a', 4), ('b', [2, 3]), ('c', 2), (3, (2, 3)), (2, 'e')]) == {2: 'e', 'a': 4, 'b': [2, 3], 'c': 2} )
    print(sieve('f', [('a', 4), ('b', [2, 3]), ('c', 2), ('d', (2, 3)), (2, 'e')]) == {'d': (2, 3), 2: 'e', 'a': 4, 'b': [2, 3], 'c': 2})
    print("===========================================")         


# Uncomment to test question 1
#test_1a()
#test_1b()

####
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


# Part 2a

def top_names(file, gender, k):

    # Read all entries into records
    records = read_csv(file)

    # Remove the "pass" keyword below and enter your answer here.
    pass


# Part 2b

def top_choices(file, gender, k, *freqs):

    # Read all entries into records
    records = read_csv(file)

    # Remove the "pass" keyword below and enter your answer here.
    pass
            
                      

# Tests       


def test_2a():
     print("Testing Q2A")
     print(top_names("baby_names.csv", 'M', 8) == ['Jacob', 'Ethan', 'Michael', 'Jayden', 'William', 'Alexander', 'Noah', 'Daniel'])
     print(top_names("baby_names.csv", 'M', 15)== ['Jacob', 'Ethan', 'Michael', 'Jayden', 'William', 'Alexander', 'Noah', 'Daniel', 'Aiden', 'Anthony', 'Joshua', 'Mason', 'Christopher', 'Andrew', 'David'])
     print(top_names("baby_names.csv", 'F', 2) == ['Isabella', 'Sophia'])
     print(top_names("baby_names.csv", 'F', 12)== ['Isabella', 'Sophia', 'Emma', 'Olivia', 'Ava', 'Emily', 'Abigail', 'Madison', 'Chloe', 'Mia', 'Addison', 'Elizabeth'])

     print("===========================================")

def test_2b():
     print("Testing Q2B")
     print(top_choices("baby_names.csv", 'M', 8, 4000, 5000) == ['Tristan', 'Diego', 'Parker', 'Blake', 'Oliver', 'Cole', 'Carlos', 'Jaden'])
     print(top_choices("baby_names.csv", 'M', 15) == ['Jacob', 'Ethan', 'Michael', 'Jayden', 'William', 'Alexander', 'Noah', 'Daniel', 'Aiden', 'Anthony', 'Joshua', 'Mason', 'Christopher', 'Andrew', 'David'])
     print(top_choices("baby_names.csv", 'F', 12) ==  ['Isabella', 'Sophia', 'Emma', 'Olivia', 'Ava', 'Emily', 'Abigail', 'Madison', 'Chloe', 'Mia', 'Addison', 'Elizabeth'])
     print(top_choices("baby_names.csv", 'F', 5, 980, 1000) == ['Emerson', 'Iris', 'Emely', 'Crystal', 'Nina', 'Madeleine', 'Rylie'])
     print(top_choices("baby_names.csv", 'F', 5) == ['Isabella', 'Sophia', 'Emma', 'Olivia', 'Ava'])
     print(top_choices("baby_names.csv", 'F', 5, 930, 940) == ['Kaelyn', 'Caitlin', 'Audrina', 'Fernanda', 'Luna', 'Sasha'])

     print("===========================================")

# Uncomment to test question 2
#test_2a()
#test_2b()


####
### Question 3
###

## Node, Arc, and Graph classes


class Node:
    def __init__(self, name):
        self.name = name
        self.children = []

    def get_name(self):
        return self.name

    def set_children(self, c):
        self.children = c

    def add_children(self, c):
        self.children += c

    def get_children(self):
        return self.children

class Arc:
    def __init__(self, head, tail):
        self.head = head
        self.tail = tail

    def get_head(self):
        return self.head

    def get_tail(self):
        return self.tail

class Graph:
    def __init__(self, nodes, arcs):
        self.N = nodes
        self.A = arcs

        # Part 3a: 

        for i in self.N:
            i.set_children([])  # Reset children property

            # Remove the "pass" keyword below and enter your answer here.
            pass

                        
    def get_nodes(self):
        return self.N

    def get_arcs(self):
        return self.A

    # Part 3b: 

    def search(self, start, target_name):
        
        # Remove the "pass" keyword below and enter your answer here.
        pass

# Tests

# Define some directed graphs for testing
# Note that not all the nodes nor arcs defined below may be included in the graphs for testing.

s = Node('S')
a = Node('A')
b = Node('B')
c = Node('C')
d = Node('D')
e = Node('E')
f = Node('F')
h = Node('Home')


ab = Arc(a, b)
ac = Arc(a, c)
ae = Arc(a, e)
bc = Arc(b, c)
bd = Arc(b, d)
bf = Arc(b, f)
cb = Arc(c, b)
cd = Arc(c, d)
cf = Arc(c, f)
da = Arc(d, a)
db = Arc(d, b)
dc = Arc(d, c)
de = Arc(d, e)
eb = Arc(e, b)
ec = Arc(e, c)
ed = Arc(e, d)
ef = Arc(e, f)
eh = Arc(e, h)
fa = Arc(f, a)
fb = Arc(f, b)
fd = Arc(f, d)
fh = Arc(f, h)
sa = Arc(s, a)
sc = Arc(s, c)
sd = Arc(s, d)
    

def print_nodes(lst):
    print("Map with reachable nodes: ")
    print("--------------------------------------------------")
    for i in lst:
        print(i.get_name(), ": ", list(c.get_name() for c in i.get_children()))

    print("--------------------------------------------------")

# Tests for 3a:

def test_3a():

    N1 = [s, a, b, c, d, e, f, h]
    A1 = [ab, bc, cd, de, ef, fh, sa]

    N2 = [s, a, b, c, d, e, f, h]
    A2= [ab, ac, ae, bd, bf, cb, cf, da, ec, ef, eh, fa, fh, sa, sd]

    N3 = [s, b, c, e, f]
    A3 = [sc, bc, bf, cb, cf, fb]

    print("Testing Q3a")
    G1 = Graph(N1, A1)
    print("For G1 = Graph(N1, A1): ")
    print_nodes(G1.get_nodes())
    G2 = Graph(N2, A2)
    print("For G2 = Graph(N2, A2): ")
    print_nodes(G2.get_nodes())
    G3 = Graph(N3, A3)
    print("For G3 = Graph(N3, A3): ")
    print_nodes(G3.get_nodes())


# Tests for 3b:

def test_3b_1():

    N = [s, a, b, c, d, e, f, h]
    A = [ab, bc, cd, de, ef, fh, sa]

    G1 = Graph(N,A)

    print("Testing Q3a Case 1")
    print("For G1: ")
    print_nodes(G1.get_nodes())
    print("Result is: ")
    print(G1.search(s, 'Home'))


def test_3b_2():

    N = [s, a, b, c, d, e, f, h]
    A = [ab, bc, cd, de, ef, fa, fb, sa]

    G2 = Graph(N, A)

    print("Testing Q3a Case 2")
    print("For G2: ")
    print_nodes(G2.get_nodes())
    print("Result is: ")
    print(G2.search(s, 'Home'))

def test_3b_3():

    N = [s, a, b, c, d, e, f, h]
    A = [ac, ae, bd, bf, cb, cf, db, dc, de, eb, eh, fa, fd, sc]

    G3 = Graph(N, A)

    print("Testing Q3a Case 3")
    print("For G3: ")
    print_nodes(G3.get_nodes())
    print("Result is: ")
    print(G3.search(s, 'Home'))

def test_3b_4():

    N = [s, a, b, c, d, e, f, h]
    A = [ac, ae, bd, bf, cb, cf, db, dc, de, eb, ed, fa, fd, sd]

    G4 = Graph(N, A)

    print("Testing Q3a Case 4")
    print("For G4: ")
    print_nodes(G4.get_nodes())
    print("Result is: ")
    print(G4.search(s, 'Home'))
    
# Uncomment to run tests
# test_3a()
# test_3b_1()
# test_3b_2()
# test_3b_3()
# test_3b_4()


