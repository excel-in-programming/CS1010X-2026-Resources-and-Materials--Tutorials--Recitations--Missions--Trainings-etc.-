# Part 1
#
# WORKING WITH TUPLE
x = (1,2,3)
y=[x,x]
#-------
#-------
print(x[1])    # print the element at index 1
#
#x[1] ="b"
# - error as tuple can't do assignment like list can
#
x =(1,"b",3)
# does not change y at all
print(y)
print(x.count(3))
print(x.index(3))
print(x.index("b"))
#
#print(x.index(2))
#- error as 2 is not found in x

# WORKING WITH LIST
x = [1,2,3]
y=[x,x]
x[1] = "b"
print(y)

#--------
y[0][0] = ("c")
print(y)
print(x)

w = [y, y]
y[0]=[]
# direct assignment is possible here but not for tuple
print(x)
print(y)
print(w)
#y = y[0].append("a")
# - this is not what you wanted for y
print(y)
y[0].append("a")
print(y)
print(w)

# WORKING WITH LIST
s = [1,2,3,4]
print( s.append(5) )
print( s.remove(3) )
print( s.insert(1, "11") )
print( s.insert(10, "99") )
print( s.pop(0) )
print( s.pop(-1) )
print( s.pop() )
# without saying is popping the last one



######################

# Part 2
#
# illustration to show passing by value
def f(x):
    x = "new"
    return

a = 10
f(a)
print(a)

a = "xyz"
f(a)
print(a)

a = (10, 20)
f(a)
print(a)

# -- let do the assigment as tuple still to see how.
def g(x):
    print(id(a))
    print(id(a) == id(x))
    x = (10,40)  
    print(id(x))
    print(id(a) == id(x))
    return

a = (10, 30) # this is actually a new tuple as compare to the previous one of the same value
b = a
g(b)
print(a)
print(id(a) == id(b))


##############################
# illustration to show passing by object reference
# do x, then y, then z one-by-one

x = ["a"]
y = ["a"]
z = ["a"]
def f(x1,y1,z1):
    x1.append(2)
    print(x1)
    print(x)
    y1 = ["a", 2]
    print(y1)
    print(y)
    z1 = z1.append(2)
    print(z1)
    print(z)
    # if Python is call by reference (which is false), z outside will be empty too
    return

f(x,y,z)

######### End of 3rd tab ###############

# Part 3
#
# recursive with different data type
#

# ver 1...tuple
# time O(?)
# space O(?)
def product_tuple (t):  
    if t==():
        return 0
    elif len(t) == 1: # t[1:]==()
        return t[0]
    else:
        return t[0]*product_tuple(t[1:])

ztuple = (1, 3, 5, 1, 3, 5)
#print(product_tuple(ztuple))

############################################################
#
# ver 2....list
# time O(?)
# space O(?)
# issue? 
def product_list(t):  
    if t==[]:
        return 0
    elif len(t) == 1:
        return t[0]
    else:
        return t[0] * product_list(t[1:])  # create new list

zlist = [1, 3, 5, 1, 3, 5]
# print(product_list(zlist)) 

###########################################################
#
# ver 3
# time O(?)
# space O(?)
# issue still?
def product_list(t): 
    if t==[]:
        return 0
    elif len(t) == 1:
        return t[0]
    else:
        return t.pop[-1] * product_list(t)  # does not create new list

zlist = [1, 3, 5, 1, 3, 5]
#print(product_list(zlist))

###########################################################
#
# ver 4
# time O(?)
# space O(?)
# ver 4
def product_list(t):  
    def helper(t):
        if t==[]:
            return 0
        elif len(t) == 1:
            return t[0]   # this is better than pop(0)
        else:
            return t.pop(-1) * helper(t)
    temp = t.copy()
    return helper(temp)

zlist = [1, 3, 5, 1, 3, 5]
#print(product_list(zlist))



