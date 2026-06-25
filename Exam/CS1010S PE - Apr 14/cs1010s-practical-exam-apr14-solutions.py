#******************************************************
#*
#*  CS1010S Practical Exam
#*  AY2013/2014, Semester 2
#*  Matric No: <fill in your matric no here>
#*  Name: < fill in your name here>
#*
#******************************************************

### ---------------------------------------------------------------------------
### 
### Question 1
###
### ---------------------------------------------------------------------------


### Your answer here.


# Part 1a

def match(item, seq):
    
    # Filter
    result = list(filter(lambda x: x if x == item else None, seq))

    # Count
    count = len(result)
    return (result, count)



# Part 1b

def sieve(item, seq):

    # Create dictionary
    new_dict = dict(map(lambda x: x, seq))

    # Filter
    if item in new_dict:
        del new_dict[item]

    return new_dict
    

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

### Q1 Grading guidelines (10 marks total)
###
### Q1A: Pass public tests: 4 marks, pass private tests: 2 marks
###      Partial credits: Filter - 2 marks, Count - 1 mark, Return - 1 mark; max 4 marks
### Q1B: Pass public tests: 3 marks, pass private tests: 1 mark
###      Partial credits: Create dictionary - 1 makr, filter - 1 mark, Return - 1 mark;
###                       max 3 marks
### 

# Private tests

def test_1p_1():
    print("Private tests for Q1A")
    print("Result: ", match('a', []))
    print("Expected: ", ([], 0))
    print("Result: ", match((1, 3), (1, 3, 5, (1, 3))))
    print("Expected: ", ([(1, 3)], 1))
    print("Result: ", match(5, [(5, 5), 5]))
    print("Expected: ", ([5], 1))
    print("Result: ", match(('a', 1), (9, (('a', 1), ('a', 'b')), 'a', 1)))
    print("Expected: ", ([], 0))
    
def test_1p_2():
    print("Private tests for Q1B")
    print("Result: ", sieve('a', []))
    print("Expected: ",  {})
    try:
        print("Result: ", sieve((1, 3), (1, 3, 5, (1, 3))))
    except TypeError: print("Type Error occured")
    print("Expected: ", "Type Error occured")
    try:
        print("Result: ", sieve(5, [(5, 5), 5]))
    except TypeError: print("Type Error occured")
    print("Expected: ", "Type Error occured")
    print("Result: ", sieve(('a', 1), ((9, ()), (('a', 1), ('a', 'b')), ('a', 1))))
    print("Expected: ", {9: (), 'a': 1})

## Uncomment to run private tests

# test_1p_1()
# test_1p_2()


### ---------------------------------------------------------------------------
###
### Question 2
###
### ---------------------------------------------------------------------------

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

    # Collect only the names of the specified gender!
    names = list(filter(lambda x: x[1] == gender, records))

    # Sort them! Remember all the entries are strings!    
    names.sort(key = lambda item: int(item[2]), reverse=True)

    # Collect sorted names into result list
    top_names = list(n[0] for n in names[:k])

    return top_names


# Part 2b

def top_choices(file, gender, k, *freqs):
    # Read all entries into records
    records = read_csv(file)

    # Collect only the names of the specified gender!
    def select_records(recs):
        if freqs:
            return list(filter(lambda x: x[1] == gender and freqs[0] <= int(x[2]) <= freqs[1], recs))
        else:
            return list(filter(lambda x: x[1] == gender, recs))

    names = select_records(records)

    # Sort them! Remember all the entries are strings!
    
    names.sort(key = lambda item: int(item[2]), reverse=True)
    top_names = []
    count = k
    prev_freq = 0 # Previous frequency - needed for reference
   
    for name in names:
        freq = int(name[2]) 
        if count > 0:
            top_names.append(name[0])           

            if freq != prev_freq:
                prev_freq = freq
                count -= 1
        elif count == 0:  # Don't miss out the last repeated cases
            if freq == prev_freq:
                top_names.append(name[0])
                   
    return top_names                
            
        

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

### Q2 Grading guidelines (10 marks total)
###
### Q2A: Pass public tests: 4 marks, pass private tests: 2 marks
###      Partial credits: 1 mark each for each step highlighted, max 4 marks
###
### Q2B: Pass public tests: 3 marks, pass private tests: 1 mark
###      Partial credits: 1 mark each for each step highlighted, max 3 marks

# Private tests

def test_2p_1():
    print("Private tests for Q2A")
    print("Result: ", top_names("baby_names.csv", 'M', 5))
    print("Expected: ",  ['Jacob', 'Ethan', 'Michael', 'Jayden', 'William'])
    print("Result: ", top_names("baby_names.csv", 'M', 0))
    print("Expected: ",  [])
    print("Result: ", top_names("baby_names.csv", 'F', 5))
    print("Expected: ",  ['Isabella', 'Sophia', 'Emma', 'Olivia', 'Ava'])
    print("Result: ", top_names("baby_names.csv", 'F', 7))
    print("Expected: ",  ['Isabella', 'Sophia', 'Emma', 'Olivia', 'Ava', 'Emily', 'Abigail'])
    
def test_2p_2():
    print("Private tests for Q2A")
    print("Result: ", top_choices("baby_names.csv", 'M', 5, 10000, 10020))
    print("Expected: ",  [])
    print("Result: ", top_choices("baby_names.csv", 'M', 0, 980, 1000))
    print("Expected: ",  [])
    print("Result: ", top_choices("baby_names.csv", 'F', 5, 2000, 2500))
    print("Expected: ",  ['Michelle', 'Stephanie', 'Reagan', 'Jada', 'Adriana'])
    print("Result: ", top_choices("baby_names.csv", 'F', 7))
    print("Expected: ",  ['Isabella', 'Sophia', 'Emma', 'Olivia', 'Ava', 'Emily', 'Abigail']
)

## Uncomment to run private tests

# test_2p_1()
# test_2p_2()



### ---------------------------------------------------------------------------
###
### Question 3
###
### ---------------------------------------------------------------------------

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

        # Part 3a: To specify the children of the nodes in the graph
        for i in self.N:
            i.set_children([])  # Reset children property

            # Your answer here.
            outgoing_arcs = list(filter(lambda x: x.get_head() == i, self.A))
            children = list(map(lambda y: y.get_tail(), outgoing_arcs))
            i.add_children(children)

                        
    def get_nodes(self):
        return self.N

    def get_arcs(self):
        return self.A

    # Part 3b: To search for a target node in the directed graph
    # Your answer here.

    def search(self, start, target_name):
        
        # list of paths, each path being a list of Nodes in the path
        paths_queue = [[start]]
 
        while paths_queue:
            path = paths_queue.pop(0)
            last = path[-1]
            if last.get_name() == target_name:
                return 'Target found!', list(map(lambda x: x.get_name(), path))
            for child in last.get_children():
                if child not in path:
                    new_path = list(path)
                    new_path.append(child)
                    paths_queue.append(new_path)   

        return 'Fruitless hunt!', []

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
    out = []
    for i in lst:
        out.append([i.get_name(), list(c.get_name() for c in i.get_children())])
    return out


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
    print(print_nodes(G1.get_nodes()))
    G2 = Graph(N2, A2)
    print("For G2 = Graph(N2, A2): ")
    print(print_nodes(G2.get_nodes()))
    G3 = Graph(N3, A3)
    print("For G3 = Graph(N3, A3): ")
    print(print_nodes(G3.get_nodes()))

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

## Q3 Grading guidelines (10 marks total)
###
### Q3A: Pass public tests: 4 marks, pass private tests: 2 marks
###      Partial credits: 2 mark for outgoing arcs, 1 mark to filter children,
###                       1 mark for adding children; max 4 marks
###
### Q3B: Pass public tests: 3 marks, pass private tests: 1 mark
###      Partial credits: 1 mark each for each step highlighted, max 3 marks

# Private tests

ad = Arc(a, d)
af = Arc(a, f)
ah = Arc(a, h)
ba = Arc(b, a)
be = Arc(b, e)
bh = Arc(b, h)
ca = Arc(c, a)
ce = Arc(c, e)
ch = Arc(c, h)
df = Arc(d, f)
dh = Arc(d, h)
ea = Arc(e, a)
fc = Arc(f, c)
fe = Arc(f, e)
sb = Arc(s, b)
se = Arc(s, e)
sf = Arc(s, f)
sh = Arc(s, h)

def test_3p_1():

    N1 = []
    A1 = []

    N2 = [s, a, b, c, d, e, f, h]
    A2= [ab, ac, ad, ae, af, ah, ba, bc, bd, be, bf, bh, \
         ca, cb, cd, ce, cf, ch, da, db, dc, de, df, dh,
         ea, eb, ec, ed, ef, eh, fa, fb, fc, fd, fe, fh, sa, sb, sc, sd, se, sf, sh]

    N3 = [s, a, b, c, d, e, f, h]
    A3 = [ab, ac, ad, ae, af, ba, bc, bd, be, bf,  \
         ca, cb, cd, ce, cf, da, db, dc, de, df,
         ea, eb, ec, ed, ef, fa, fb, fc, fd, fe, sa, sb, sc, sd, se, sf]

    print("Private Test for Q3a: ")
    G1 = Graph(N1, A1)
    print("For G1 = Graph(N1, A1): ")
    print_nodes(G1.get_nodes())
    G2 = Graph(N2, A2)
    print("For G2 = Graph(N2, A2): ")
    print_nodes(G2.get_nodes())
    G3 = Graph(N3, A3)
    print("For G3 = Graph(N3, A3): ")
    print_nodes(G3.get_nodes())

def test_3p_2():

    N = [s, a, b, c, d, e, f, h]
    A = [ab, ac, ae, bd, bf, cb, cf, da, ec, ef, eh, fa, fh, sa, sd]

    G = Graph(N, A)

    print("Private Test 1 for Q3b: ")
    print_nodes(G.get_nodes())
    
    print("Searching Home from s:")
    print(G.search(s, 'Home'))

    print("Searching S from a:")
    print(G.search(a, 'S'))


def test_3p_3():

    N = [s, a, b, c, d, e, f, h]
    A = [ac, ae, bd, bf, cb, cf, db, dc, de, eb, eh, fh, sc]

    G = Graph(N, A)

    print("Private Test 2 for Q3b: ")
    print_nodes(G.get_nodes())

    print("Searching Home from s:")
    print(G.search(s, 'Home'))

    print("Searching S from h:")
    print(G.search(h, 'S'))

def test_3p_4():

    N = [s, a, b, c, d, e, f, h]
    A= [ab, ac, ad, ae, af, ah, ba, bc, bd, be, bf, bh, \
         ca, cb, cd, ce, cf, ch, da, db, dc, de, df, dh,
         ea, eb, ec, ed, ef, eh, fa, fb, fc, fd, fe, fh, sa, sb, sc, sd, se, sf, sh]

    G = Graph(N, A)

    print("Private Test 3 for Q3b: ")
    print_nodes(G.get_nodes())

    print("Searching Home from s:")
    print(G.search(s, 'Home'))

    print("Searching S from h:")
    print(G.search(h, 'S'))

    print("Searching C from d:")
    print(G.search(d, 'C'))

    print("Searching B from e:")
    print(G.search(e, 'B'))

def test_3p_5():

    N = [s, a, b, c, d, e, f, h]
    A= []

    G = Graph(N, A)

    print("Private Test 4 for Q3b: ")
    print_nodes(G.get_nodes())

    print("Searching Home from s:")
    print(G.search(s, 'Home'))

    print("Searching S from h:")
    print(G.search(h, 'S'))

    print("Searching C from f:")
    print(G.search(f, 'C'))

    print("Searching B from e:")
    print(G.search(e, 'B'))

                       
# Uncomment to run private tests
# test_3p_1()
# test_3p_2()
# test_3p_3()
# test_3p_4()
# test_3p_5()

def run_all_public():
    print("Running public tests:")
    test_1a()
    test_1b()
    test_2a()
    test_2b()
    test_3a()
    test_3b_1()
    test_3b_2()
    test_3b_3()
    test_3b_4()

def run_all_private():
    print("Running private tests:")
    test_1p_1()
    test_1p_2()
    test_2p_1()
    test_2p_2()
    test_3p_1()
    test_3p_2()
    test_3p_3()
    test_3p_4()
    test_3p_5()
