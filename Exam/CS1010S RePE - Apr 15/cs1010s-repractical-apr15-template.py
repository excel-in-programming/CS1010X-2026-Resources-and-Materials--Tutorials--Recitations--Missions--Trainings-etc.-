#******************************************************
#*
#*  CS1010S Re-Practical Exam
#*  AY2014/2015, Semester 2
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


# Tests
def test_q1a():
    print(is_substring('apple', 'pineapple'))
    print(is_substring('pine', 'pineapple'))
    print(is_substring('app', 'pineapple')) 
    print(is_substring('ape', 'pineapple'))
    print(is_substring('peel', 'pineapple'))

def test_q1b():
    print(is_subseq('pale', 'pineapple'))
    print(is_subseq('nale', 'pineapple'))
    print(is_subseq('peel', 'pineapple'))
    print(is_subseq('nail', 'pineapple'))


# test_q1a()
# test_q1b()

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


# Tests
def test_q2a():
    print(mean_length('abalone.csv', 'M', (2, 10)))
    print(mean_length('abalone.csv', 'I', (27, 29)))

def test_q2b():
    print(generalized_mean('abalone.csv', 'diameter', ((1, 5), (6, 10))))
    print(generalized_mean('abalone.csv', 'shell', ((1, 5), (10, 25), (21, 30))))

# test_q2a()
# test_q2b()

###
### Question 3
###

### Your answer here.
class Pirate:
    pass

class Ship:
    pass

# Tests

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
    
# test_q3()
