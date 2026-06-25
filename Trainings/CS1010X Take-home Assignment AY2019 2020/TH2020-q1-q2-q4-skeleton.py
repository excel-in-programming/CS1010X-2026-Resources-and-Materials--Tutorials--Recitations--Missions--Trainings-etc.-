########################################################
## Question 1
##
def fun(n, m):
    if n==0:
        return 0
    elif n%m==0:
        return n + fun((n-1)//m, m)
    else:
        return n + fun(n-1, m)

#########################################################
## Question 1A. 
##  explain your answer in the box provided in coursemology
print("======== Question 1A =========")
print("explain your answer in the box provided in coursemology")
print("")

##########################################################
## Question 1B. Write your Python code and cut-and-paste to coursemology 
##
print("======== Question 1B =========")
print("write your code and cut-and-paste to coursemology")
print("")
def fun_itr(n, m):
    pass

##########################################################
## Question 1C. 
##  explain your answer in the box provided in coursemology
##
print("======== Question 1C =========")
print("explain your answer in the box provided in coursemology")    
print("")
def fact(n):
    if n == 1:
        return 1
    else:
        return n * fact(n-1)

def fun2(n):
    result = 0
    for i in range(1, n):
        fact_i = fact(i)
        for j in range(1, i):
            result += fact_i + fact(j)
    return result 

##########################################################
## Question 1D. Write your Python code and cut-and-paste to coursemology 
##
print("======== Question 1D =========")
print("write your code and cut-and-paste to coursemology")
print("")
def fun2_better(n):  
    pass


########################################################
## Question 2
##
def new_fold(op, f, t, next, condition):
    if condition(t) < 1:
        return 0
    else:
        return op( f(t), new_fold(op, f, next(t), next, condition) )


##
## Question 2A. Write your Python code and cut-and-paste to coursemology 
##
print("======== Question 2A =========")
print("write your code and cut-and-paste to coursemology")
print("")
def cross_sum( t1, t2 ):
    # return new_fold (lambda x,y: x+y, 
                        # T1
                        # T2
                        # T3
                        # T4
    pass
##
## Question 2B. Write your Python code and cut-and-paste to coursemology 
##
##
print("======== Question 2B =========")
print("write your code and cut-and-paste to coursemology")
print("")
def cross_sum_back( t1, t2 ):
    # return new_fold (lambda x,y: x+y, 
                        # T5
                        # T6
                        # T7
                        # T8
    pass


########################################################
## Question 3
##
## see a separate file TH2020-Q3.py
##
print("======== Question 3 =========")
print("see another file: TH2020-Q3-skeleton.py")
print("")

########################################################
## Question 4
##
##
def dp_cc(a, d):
    table = []
    oneline = [0]*(d+1)
    for i in range(a+1):
        table.append(list(oneline))
    for i in range(1,d+1):
        table[0][i] = 1
    for col in range(1, d+1): 
        for row in range(1, a+1): 
            if (row - coins[col-1]) < 0:   
                table[row][col] = table[row][col-1]
            else: 
                table[row][col] = table[row][col-1] + table[row-coins[col-1]][col] 
    return table

def print_table(table):
    for i in range(len(table)):
        print(i, ":", table[i])

coins = [1, 5, 10, 20, 50]
magic_table = dp_cc(100, 5)

print("======== Question 4 =========")
print("Magic Table as follows:")
print_table( magic_table )

print("")
print("======== Question 4A =========")
print("explain your answer in the box provided in coursemology")    
print("")
##
## Question 4B. Write your Python code and cut-and-paste to coursemology 
##
##
print("======== Question 4B =========")
print("write your code and cut-and-paste to coursemology")
print("")
def cc_5cent_limited_to(num, magic_table, amount):
    pass


## BONUS
##
## Question 4C. Write your Python code and cut-and-paste to coursemology 
##
##
print("======== Question 4C (Bonus) =========")
print("write your code and cut-and-paste to coursemology")
print("")

def cc_10cent_limited_to(num, magic_table, amount):
    pass

def cc_5cent_10cent_limited_to(num1, num2, mtable, amount):
    pass
    
