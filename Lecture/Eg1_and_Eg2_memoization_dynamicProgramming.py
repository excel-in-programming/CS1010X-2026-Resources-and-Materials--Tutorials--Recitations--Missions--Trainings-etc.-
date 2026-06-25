######## Example 1

memoize_fib={}
def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    elif n in memoize_fib:
        return memoize_fib[n]
    else:
        result = fib(n-1) + fib(n-2)
        memoize_fib[n] = result
        return result

##for i in range(1000,1010,1):
##    print(fib(i))


def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        table = [0]*(n+1)
        table[1] = 1
        for i in range(2,n+1):
            table[i] = table[i-1] + table[i-2]
        return table[n]

##for i in range(1000,1010,1):
##    print(fib(i))
    
    

######## Example 2

memoize_choose={}
def choose(n,k):                        # treat n as row, and k as column
    if k > n:
        return 0
    elif k==0 or k==n:
        return 1
    elif (n,k) in memoize_choose:
        return memoize_choose[(n,k)]
    else:
        result = choose(n-1, k) + \     # need the row before on the same column
                 choose(n-1,k-1)        # need the row before on the column before
        memoize_choose[(n,k)] = result
        return result




##for i in range(100, 105, 1):
##    for j in range(40, 46, 1):
##        print(choose(i, j))
##        

def choose(n,k):
    row = [1]*(k+1)
    table = []
    for i in range(n+1):
        table.append(row.copy())

    for j in range(1,k+1):
        table[0][j] = 0

    for i in range(1,n+1):
        for j in range(1,k+1):
            table[i][j] = table[i-1][j-1] + \
                          table[i-1][j]
    return table[n][k]

for i in range(100, 105, 1):
    for j in range(40, 46, 1):
        print(choose(i, j))
