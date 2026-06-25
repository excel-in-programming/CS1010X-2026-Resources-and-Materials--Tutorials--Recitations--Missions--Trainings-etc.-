#******************************************************
#*
#*  CS1010FC Practical Exam
#*  AY2013/2014, Semester 2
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
    print("Testing Q1A")
    print("swap(\"a\"):" + str(swap("a") == "a"))
    print("swap(\"ab\"):" + str(swap("ab") == "ba"))
    print("swap(\"abc\"):" + str(swap("abc") == "bac"))
    print("swap(\"abcc\"):" + str(swap("abcc") == "bacc"))
    print("swap(\"baabaablack\"):" + str(swap("baabaablack") == "abbaaalbcak"))
    print("===========================================")

def test_q1b():
    print("Testing Q1B")
    print("rotate(\"baabaablack\",2,1):" + str(rotate("baabaablack",2,1) == "abbaaalbcak"))
    print("rotate(\"baabaablack\",3,0):" + str(rotate("baabaablack",3,0) == "baabaablack"))
    print("rotate(\"baabaablack\",3,1):" + str(rotate("baabaablack",3,1) == "aabaablabck"))
    print("rotate(\"baabaablack\",3,2):" + str(rotate("baabaablack",3,2) == "abaabaablck"))
    print("rotate(\"baabaablack\",3,3):" + str(rotate("baabaablack",3,3) == "baabaablack"))
    print("rotate(\"baabaablack\",3,4):" + str(rotate("baabaablack",3,4) == "aabaablabck"))
    print("===========================================")

# Uncomment to test question 1
#test_q1a()
#test_q1b()


###
### Question 2
###
import csv
def read_csv(filename):
    """
    Reads a csv file and returns a list of list
    containing rows in the csv file and its entries.
    """
    with open(filename, 'r') as f:
        lines = tuple(f)[1:] # remove header
    entries = map(lambda x: x[:-1].split(','), lines) # split line
    cleaned = map(lambda x: x[0].split() + x[1:], entries) # split date
    return list(cleaned)

### Your answer here.




# Tests
# Q2a
#print("Testing Q2")
#print(average_rate('11/26/2013', '1/31/2014', 'sgd-rmb.csv') == 4.798673749999999)
#print(average_rate('11/26/2013', '5/23/2014', 'sgd-myr.csv') == 2.59280477124183)
#print(average_rate('11/26/2013', '1/31/2014', 'sgd-myr.csv') == 2.5881937931034478)
#print(average_rate('11/26/2013', '1/31/2014', 'sgd-myr2.csv') == 2.5880032142857137)

# Q2b
#myr_rmb = convert('sgd-myr.csv', 'sgd-rmb.csv')
#print(myr_rmb['4/29/2014']==1.9136195527357778)
#print(('5/9/2014' in myr_rmb) == False)

#myr_rmb1 = convert('sgd-myr2.csv', 'sgd-rmb.csv')
#print(myr_rmb1['4/30/2014'] == 1.9237253527095648)
#print('5/9/2014' in myr_rmb1)


# Q2c
#print(trade('sgd-myr.csv',100) == 102.88575760417642)
#print(trade('sgd-myr2.csv',100) == 102.88575760417642)
#print(trade('sgd-rmb.csv',50) == 51.53180938046961)




###
### Question 3
###

### Your answer here.



# Tests
def test_q3():
 
    print("Testing Q3")

    logan = Mutant("Wolverine")
    charles = Telepath("Prof. X", 10)
    jean = Telepath("Phoenix", 9)
    psylocke = Telepath("Psylocke", 8)
    emma = Telepath("Frost", 7)

    psylocke.mind_control(logan) # [P -> L]
    print(logan.get_master().get_name() == "Psylocke")
    print(psylocke.get_slave().get_name() == "Wolverine")

    # === jean steals logan from psylocke ===
    jean.mind_control(logan) # [J -> L]
    print(logan.get_master().get_name() == "Phoenix")
    print(jean.get_slave().get_name() == "Wolverine")
    print(psylocke.get_slave() == None)

    charles.mind_control(jean) # [C -> J -> L]
    print(logan.get_master().get_name() == "Phoenix")
    print(jean.get_master().get_name() == "Prof. X")
    print(charles.get_slave().get_name() == "Phoenix")

    # === psylocke fails to steal jean ===
    psylocke.mind_control(jean) # [C -> J -> L]
    print(jean.get_master().get_name() == "Prof. X")

    # === psylocke fails to control charles ===
    psylocke.mind_control(charles) # [C -> J -> L]
    print(charles.get_master().get_name() == "Prof. X")

    charles.release(logan) # [C -> J]
    print(charles.get_slave().get_name() == "Phoenix")
    print(jean.get_slave() == None)
    print(logan.get_master().get_name() == "Wolverine")

    psylocke.mind_control(emma) # [P -> E, C -> J]
    print(emma.get_master().get_name() == "Psylocke")

    charles.mind_control(psylocke) # [C -> J -> P -> E]
    print(emma.get_mastermind().get_name() == "Prof. X")
    print(psylocke.get_mastermind().get_name() == "Prof. X")
    print(jean.get_mastermind().get_name() == "Prof. X")
    print(charles.get_mastermind().get_name() == "Prof. X")

    # === jean cannot release anybody ===
    jean.release(psylocke) # [C -> J -> P -> E]
    print(psylocke.get_master().get_name() == "Phoenix")

    # === emma cannot act ===
    emma.mind_control(logan) # [C -> J -> P -> E]
    print(logan.get_master().get_name() == "Wolverine")

    # === failed cyclic control attempt ===
    charles.mind_control(jean) # [C -> J -> P -> E]
    print(emma.get_slave() == None)

    # === release all ===
    charles.release(jean)
    print(charles.get_master().get_name() == "Prof. X")
    print(jean.get_master().get_name() == "Phoenix")
    print(emma.get_master().get_name() == "Frost")
    print(psylocke.get_master().get_name() == "Psylocke")
    print(logan.get_master().get_name() == "Wolverine")

# Uncomment to test question 3
#test_q3()

