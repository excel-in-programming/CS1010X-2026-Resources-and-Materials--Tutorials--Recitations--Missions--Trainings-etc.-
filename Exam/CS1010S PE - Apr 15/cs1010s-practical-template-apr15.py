#******************************************************
#*
#*  CS1010S Make Up Practical Exam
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

    
# Uncomment to test question 1
#test_q1a()
#test_q1b()
#test_q1c()


###
### Question 2
###

### Your answer here.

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


# Tests
def test_q2a():
    print(find_increase('hdb-resale-prices.csv', 'Ang Mo Kio'))
    print(find_increase('hdb-resale-prices.csv', 'Jurong East'))

def test_q2b():
    print(cheapest_town('hdb-resale-prices.csv', 2011))
    print(cheapest_town('hdb-resale-prices.csv', 2013))


# Uncomment to test question 2
#test_q2a
#test_q2b

###
### Question 3
###

### Your answer here.


# Tests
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

# Uncomment to test question 3
#test_q3()

###
### Question 4
###

### Your answer here.


# Tests
def test_q4():
    print(bomb_blast(6, 5,
                     ((1, 1), (3, 1), (3, 3), (5, 4)),
                     ((3, 0), (4, 2), (1, 3)),
                     0) == 12)          
    print(bomb_blast(6, 7,
                     ((1, 1), (4, 1), (1, 5), (4, 5)),
                     ((2, 5),),
                     1) == 12)

# Uncomment to test question 4
#test_q4()
