# data structure: tuple, list, dict
# use of different kind of parentheses
# can we live with no dictionary ? (simulate a tuple pair)

## 3 strategies for creating generic operators:
##    1. Dispatching on type: check the type, then pick the right fn to do
##    2. Data-directed programming: table lookup
##    3. Message passing: tell what the data to do, it will do...
##              functions are already a part of the data and it will do what you said


## Python tutor can 
#
# Q1 - understand the use of dictionary as in page 1 of the recitation
#  modified Q1 -- slightly different from that given in the recitation
#
a = (("apple", 2), ("orange", 4), (5,7))
b = dict(a)

a = (("apple", 2), ("orange", 4), [5,7])
b = dict(a)

print( b[5] )
print( len(b) )
#b[2] # error
print( b.get(2) )
print( b.get(2, 0) )
print( b.get(2, "not found") )
b[2] = 100
print( b['apple'] )
print( b['orange'])
print( len(b) )

a = (("apple", 2), [5,7], ("orange", 4), ["grapes", 22], [5,99], ["pineapple", 11] )
b = dict(a)

del b["orange"]

print( 2 in b )
print( 5 in b )
for i in b:
    print (i)

for i in b.keys():
    print (i)

for i in b.items():
    print (i)
    
for i in b.values():
    print (i)

# no ordering in listing

c = list(b.items())


# Q2 : function is put inside the object. when you need to call the function,
# ask the object to operate on itself by sending itself a message
# implement it with a list
#
# LIFO: unlike queue which is FIFO


def make_stack():
    stuff = []
    def helper(op):
        if op == "is_empty":
            return stuff == []
        elif op == "push":
            def push(x):       # can also be: return lambda x: stuff.append(x)
                stuff.append(x)
            return push
        elif op == "pop":
            if not stuff:
                return None
            return stuff.pop()
        elif op == "peek":
            if not stuff:
                return None
            return stuff[-1]
        elif op == "clear":
            stuff = [] #.clear()
        else:
            print("Command not recognized")
            
    return helper

print("======== Q2 ========")   
s = make_stack()
print(s("is_empty"))
s("push")(1)
s("push")(2)
print(s("peek"))   # ans: 2
print((s("pop")))  # ans: 2
print((s("pop")))  # ans: 1
print((s("pop")))  # ans: None
s("push")(3)
s("push")(4)
s("clear")
print("stack should be empty now")
print(s("peek"))
s("xxx")

# the many arguments are taken as 1 tuple, but containing many elements
def manyArgs(*arg):
  print ("I was called with", len(arg), "arguments:", arg)

manyArgs(1)                                # 1
manyArgs(1, 2, 3)                          # 3
manyArgs(1, "a", (2,3), (3,), 4, 5, 6)     # 7 
manyArgs(1, ("a", (2,3), (3,), 4, 5, 6))   # 2

#####################
# alternative
#
def make_stack():
    stuff = []
    def helper(op, *x ):
        if op == "is_empty":
            return stuff == []
        elif op == "push":
            stuff.extend(x)  # append vs extend....if this is append,
                             # then the peek is a tuple out...
                             # remove this line to put into Python Tutor
        elif op == "pop":
            if not stuff:
                return None
            return stuff.pop()
        elif op == "peek":
            if not stuff:
                return None
            return stuff[-1]
        elif op == "clear":
            stuff.clear()
        else:
            print("Command not recognized")
            
    return helper

print("========= Q2 (alternative) =======")
s = make_stack()
print(s("is_empty"))  # True  
s("push",1)           # stack has [1]
s("push",2)           # stack has [1, 2]
s("push", "3", 4)     # stack has [1, 2, "3", 4]
print(s("peek"))
print(s("pop")) # 4, stack has [1, 2, "3"]
print(s("pop")) # "3", stack has [1, 2]
s("clear")
print(s("pop")) # None
print(s("pop")) # None


##################################
# try with append for the above (replace extend)
##################################

########################################
#
# Q3 : not a good question to return a stack...aliasing problem
#

print(" ========== Q3 Q4 ==========")
def push_all(s, seq):
    s("push", *seq)    # the second use of * to scatter the seq into individual item
    return s

##def push_all(s, seq):
##    for e in seq:
##        s("push")(e)
##    return s

########################################
#
# Q4 -- same for both versions
#
def pop_all(s):
    result = []
    while not s("is_empty"):
        result.append(s("pop"))
    return result

a = [1,2,3,4,5]
s = make_stack()
push_all(s, a)  # this is different from s("push", a), which has
                # only a single entry a to be pushed
print(pop_all(s)) # reversing the list

################################################
#
# Q5
#
# infix for human
# postfix for machine
#
def make_calculator (): #an RPN calculator
    stack = make_stack ()
    ops = {'+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y}

    def oplookup (msg, *arg):
        if msg == "ANSWER":
            return stack("peek")
        elif msg == "NUMBER_INPUT":
            stack("push", arg[0]) # because arg is tuple
        elif msg == "OPERATION_INPUT":
            op = arg[0]
            y = stack("pop")  # should NOT be x
            x = stack("pop")  # should NOT be y
            stack("push", ops[op](x,y))
        elif msg == "CLEAR":
            stack("clear")
        else :
            raise Exception (" calculator doesn't " + msg )
    return oplookup

c = make_calculator ()
print (c('ANSWER')) # empty_stack
print (c('NUMBER_INPUT',4)) # pushed
print (c('ANSWER')) # 4
print (c('NUMBER_INPUT',5)) # pushed
print (c('ANSWER')) # 5
print (c('OPERATION_INPUT','+')) # pushed
print (c('ANSWER')) # 9
print (c('NUMBER_INPUT',7)) # pushed
print (c('OPERATION_INPUT','-')) # pushed
print (c('ANSWER')) # 2
print (c('CLEAR')) # cleared
print (c('ANSWER')) # empty_stack

