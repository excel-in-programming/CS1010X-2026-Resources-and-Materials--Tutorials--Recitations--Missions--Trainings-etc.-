
###################################################
#
# Q1
#

def cc(a, d):
    global count
    count += 1
    if a < 0 or d == 0:
        return 0
    elif a==0:
        return 1
    else:
        return cc(a - coins[d-1],d) + cc(a, d-1)

coins = [1, 5, 10, 20, 50]
count = 0
print("cc, 1,5,10,20,50")
print(cc(100,5))
print(count)

count = 0
coins = [50, 20, 10, 5, 1]
print("cc, 50,20,10,5,1")
print(cc(100,5))
print(count)

print("===  memo  ======")
seen = {}
count2 = 0
count3 = 0
def memo_cc(a, d):
    global count2, count3
    count2 += 1

    if (a,d) in seen:   # done more for 50,20,... (3915 vs 413)
        return seen[(a,d)]

    if a < 0 or d == 0:
        return 0
    elif a==0:
        return 1
    else:               # done more for 50, 20, ... (5000 vs 1418)
        count3+= 1
        ans = memo_cc(a - coins[d-1],d) + memo_cc(a, d-1)
        seen[(a,d)] = ans
        return ans

def print_seen(seen):
    count = 0
    for item in seen.items():
        if item[1] != 0:
            count += 1
            #print(item)
    print("non empty count:", count)  # this seems to be the same for either case

seen = {}
count2 = 0
count3 = 0
print("==== 1, 5, 10, 20, 50")
coins = [1, 5, 10, 20, 50]
print(memo_cc(1000,5))
print_seen(seen)
print ("count2:", count2)
print ("count3:", count3)


print("==== 50, 20, 10, 5, 1")
count2 = 0
count3 = 0
seen = {}
coins = [50, 10, 20, 5, 1]
print(memo_cc(1000,5))
print_seen(seen)
print ("count2:", count2)
print ("count3:", count3)

##
#######################################################
#
# DP
#

print("====== dynamic programming ====")
def print_table(table, flag):  # flag = 0 just answer, 1 the whole table
    if flag:
        for i in range(len(table)):
            print(i, ":", table[i])
    else:
        print("ans:", table[-1])

def dp_cc(a, d):
    table = []
    oneline = [0]*(d+1)
    for i in range(a+1):
        table.append( list(oneline) )

    for i in range(1, d+1):
        table[0][i] = 1

    # col by col
##    for col in range(1, d+1):
##        for row in range(1, a+1):
##            if row - coins[col-1] < 0:
##                table[row][col] = table[row][col-1]
##            else:
##                table[row][col] = table[row-coins[col-1]][col] + \
##                                table[row][col-1]
    # row by row
    for row in range(1, a+1):
        for col in range(1, d+1):
            if row - coins[col-1] < 0:
                table[row][col] = table[row][col-1]
            else:
                table[row][col] = table[row-coins[col-1]][col] + \
                                table[row][col-1]

            
    print_table(table, 0)
    return table

coins = [1, 5, 10, 20, 50]
dp_cc(100,5)


coins = [50, 20, 10, 5, 1]
dp_cc(100,5)


#################################################################
#################################################################
#################################################################
##
#################################################################
### Q2
###

print("==== Recursive Version ====")
count = 0
def cut_rod(n, prices):
    global count
    count += 1

    if n <= 0:
        return 0
    else:
        max_price = 0
        for p in prices: # p is the key of the dictionary
            if p <= n:
                max_price = max( max_price, prices[p] + cut_rod(n-p, prices))
    return max_price

prices1 = {10: 30, 9: 24, 8: 20, 7: 17, 6: 17, 5: 10, 4: 9, 3: 8, 2: 5, 1: 1}
prices2 = {1: 1, 2: 5, 3: 8, 4: 9, 5: 10, 6: 17, 7: 17, 8: 20, 9: 24, 10: 30}
print(cut_rod(10,prices1))
print("count:", count)
count = 0

print(cut_rod(10,prices2))
print("count:",count)
count = 0

print(cut_rod(20,prices1))
print("count:",count)
count = 0

print(cut_rod(20,prices2))
print("count:",count)
count = 0

##print(cut_rod(100,prices1) )   # this is commented out as it is taking too long to compute
##print(count)
##count = 0
##
##print(cut_rod(100,prices2) )   # this is commented out as it is taking too long to compute
##print(count)
##count = 0
##
##### B. memo solution
##
##print("")
print("==== Memoization Version ====")
seen = {}
count = 0
def cut_rod(n, prices):
    global count
    count += 1
    if n in seen:
        return seen[n]

    if n <= 0:
        return 0
    else:
        max_price = 0
        for p in prices: # p is the key of the dictionary
            if p <= n:
                max_price = max( max_price, prices[p] + cut_rod(n-p, prices))
    seen[n] = max_price
    return max_price

prices1 = {10: 30, 9: 24, 8: 20, 7: 17, 6: 17, 5: 10, 4: 9, 3: 8, 2: 5, 1: 1}
prices2 = {1: 1, 2: 5, 3: 8, 4: 9, 5: 10, 6: 17, 7: 17, 8: 20, 9: 24, 10: 30}
seen = {}  # reset this for next test
count = 0

print(cut_rod(10,prices1) == 30)
print(count)
seen = {}  # reset this for next test
count = 0

print(cut_rod(10,prices2) == 30)
print(count)
seen = {}  # reset this for next test
count = 0

print(cut_rod(20,prices1) == 60)
print(count)
seen = {}  # reset this for next test
count = 0

print(cut_rod(20,prices2) == 60)
print(count)
seen = {}  # reset this for next test
count = 0

print(cut_rod(100,prices1) == 300 )   # now this can be computed
print(count)
seen = {}  # reset this for next test
count = 0

print(cut_rod(100,prices2) == 300 )   # now this can be computed
print(count)
seen = {}  # reset this for next test
count = 0

print(cut_rod(200,prices1) == 600 )   # now this can be computed
print(count)
seen = {}  # reset this for next test
count = 0
print(cut_rod(200,prices2) == 600 )   # now this can be computed

##################################################################
###
### C. Dynamic programming solution #1
###
##
print("")
print("==== Dynamic Programming ====")
def cut_rod(n, prices):
    max_price = [0] * (n+1)

    for length in range(1, n+1):   # simulate the recursion without going into the recursion
        for p in prices: # p is the key of the dictionary
            if p <= length:
                max_price[length] = max( max_price[length],
                                         prices[p] + max_price[length-p])

    print(max_price)
    return max_price[n]


prices1 = {10: 30, 9: 24, 8: 20, 7: 17, 6: 17, 5: 10, 4: 9, 3: 8, 2: 5, 1: 1}
prices2 = {1: 1, 2: 5, 3: 8, 4: 9, 5: 10, 6: 17, 7: 17, 8: 20, 9: 24, 10: 30}
##print(cut_rod(10,prices1) == 30)
##print(cut_rod(10,prices2) == 30)
##print(cut_rod(20,prices1) == 60)
##print(cut_rod(20,prices2) == 60)
print(cut_rod(100,prices1) == 300 )   # now this can be computed
##print(cut_rod(100,prices2) == 300 )   # now this can be computed
##print(cut_rod(200,prices1) == 600 )   # now this can be computed
##print(cut_rod(200,prices2) == 600 )   # now this can be computed

