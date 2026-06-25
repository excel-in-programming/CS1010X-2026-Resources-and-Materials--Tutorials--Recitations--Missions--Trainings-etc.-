
####################### memoize
memoize_table = {}   # dict of dictionaries
                     # each dictionary is for different function
def memoize(f):
    name = f.__name__             # to get the name of the function
    if name not in memoize_table: # is this name already in the dict?
        memoize_table[name] = {}  # if no, create a dictionary within the dict
    table = memoize_table[name]   # this is the dictionary for this function  
    def helper(*args):
        if args in table:
            return table[args]
        else:
            result = f(*args)
            table[args] = result
            return result
    return helper


memoize_table = {}
def memoize(f):
    name = f.__name__             
    if name not in memoize_table: 
        memoize_table[name] = {}  
    table = memoize_table[name]     
    def helper(*args):
        if args in table:
            return table[args]
        else:
            result = f(*args)
            table[args] = result
            return result
    return helper

################ version 1
def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        result = fib(n-1) + fib(n-2)
        return result

fib = memoize(fib)

################ version 2
@memoize
def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        result = fib(n-1) + fib(n-2)
        return result

################# version 3
def fib(n):
    def fib_helper(n):
        if n==0:
            return 0
        elif n==1:
            return 1
        else:
            result = fib(n-1) + fib(n-2)
            return result
    return memoize(fib_helper)(n)


############### n choose k

def choose(n,k):
    if k > n:
        return 0
    elif k==0 or k==n:
        return 1
    else:
        result = choose(n-1,k) + choose(n-1,k-1)
        return result

# version 1
choose = memoize(choose)

# version 2
@memoize
def choose(n,k):
    if k > n:
        return 0
    elif k==0 or k==n:
        return 1
    else:
        result = choose(n-1,k) + choose(n-1, k-1)
        return result

# version 3
def choose(n,k):
    def choose_helper(n,k):
        if k > n:
            return 0
        elif k==0 or k==n:
            return 1
        else:
            result = choose(n-1,k) + choose(n-1, k-1)
            return result
    return memoize(choose_helper)(n, k)











