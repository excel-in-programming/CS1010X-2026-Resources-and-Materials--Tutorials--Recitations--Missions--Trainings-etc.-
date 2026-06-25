
################################
#
# Topic 1
#
#
# Q1
#
from runes import *

def shooting_star(n, star):
    pass

##show( shooting_star( 6, make_cross(nova_bb)) ) 

##########################
#
# Q2
#
def shooting_star_s(n, star):
    pass

##show( shooting_star_s( 6, make_cross(nova_bb)) ) 

#=================================================================
################################
#
# Topic 2
#
def cut_rod(n, prices):
    max_price = [0] * (n+1)
    for length in range(1, n+1):    
        for p in prices:            
            if p <= length:         
                max_price[length] = max(max_price[length], prices[p] + max_price[length-p])
    return max_price[n]

#
# The following function use the cut_rod routine to find
# a solution (maximum profit) that limit a particular length,
# say x, of rod to a maximum number, say num. That is, the
# solution from this function does not consider cases with cutting
# the given rod of length n into more than num number of pieces
# of length x rod.
#
def cut_rod_limit_len_x_to_num(x, num, n, prices):
    max_price = 0
    p = prices.copy()
    price_x = p[x]
    p[x] = 0   
    for i in range(num+1):
        if (n - x*i) >= 0:
            res = cut_rod(n - x*i, p)
            if (res + i*price_x) > max_price:
                max_price = res + i*price_x
    return max_price

##########################
#
# Q3
#
def cut_rod_limits_two_lengths_not_both(x1, num1, x2, num2, n, prices):
    pass

print("===== Q3 ======")
prices = {1: 1, 2: 2, 3: 7, 4: 9, 5: 10, 6: 20, 7: 22}
print(cut_rod_limits_two_lengths_not_both(6, 1, 3, 2, 18, prices) == 60 )


##########################
#
# Q4
#
def cut_rod_limits_two_lengths_together(x1, x2, num, n, prices):
    pass

print("===== Q4 ======")
prices = {1: 1, 2: 2, 3: 7, 4: 9, 5: 10, 6: 20, 7: 22}
print( cut_rod_limits_two_lengths_together (6, 3, 3, 18, prices) == 60)
print( cut_rod_limits_two_lengths_together (6, 3, 2, 18, prices) == 53)

##########################
#
# Q5
#
def cut_rod_limits_two_lengths_to_odd_sum(x1, x2, n, prices):
    pass

print("===== Q5 ======")
prices = {1: 1, 2: 2, 3: 7, 4: 9, 5: 10, 6: 20, 7: 22}
print( cut_rod_limits_two_lengths_to_odd_sum(6, 3, 17, prices) == 51)
print( cut_rod_limits_two_lengths_to_odd_sum(4, 5, 17, prices) == 51)


#=================================================================
################################
#
# Topic 3
#
# Q6
#
def check_structure (t1, t2):
    pass

print("===== Q6 ======")
print( check_structure( (2, 3, 4), (3, 4, 5)) == True)      
print( check_structure( (2, 3, 4, 5), (3, 4, 5)) == False)  

print( check_structure( (2, (3, 4), 4), (3, (4, 4), 5)) == True)    
print( check_structure( (2, (3, 4), 4), (3, (4,), 5)) == False)      
print( check_structure( (2, (3,), 4), (3, 4, (5,))) == False)        

print( check_structure( (2, ((3, 6),), 4), (3, ((4, 6),), 5)) == True)  
print( check_structure( (2, (3, (31, (311, 312))), 4),
                        (3, (5, (31, (311, 312))), 6)) == True)         
print( check_structure( (2, (3, (31, (311, 312))), 4),
                        (3, (4, (41, (411, (412,))), 5))) == False)      
print( check_structure( (2, (3, (31, (311, 312))), 4),
                        (3, (4, (41, (411, 412, 413))), 5)) == False)    
#########################
#
# Q7
#
def check_count (t1, t2):
    pass

print("===== Q7 ======")
print( check_count( (2, 3, 4), (2, 3, 5) ) == 2)        # ans: 2, matching 2,3
print( check_count( (2, 3, 4, 5), (2, 3, 5) ) == 0)     # ans: 0 because not same length
print( check_count( (2, 3, 4), (2, (3,), 4 ) ) == 2)    # ans: 2, matching 2,4

print( check_count( (2, (3,), 4), (2, (3,), 5 ) ) == 2) # ans: 2, matching 2,3
print( check_count( (2, (3,), 4), (2, 3, (4,) ) ) == 1) # ans: 1, matching 2
print( check_count( (2, (3, 5), 4), (2, (3,), 6) ) == 1)# ans: 1, matching 2

print( check_count( (2, (3, (31, (311, 312))), 4),
                    (2, (5, (31, (311, 312))), 6 )) == 4)    # ans: 4, matching 2,31,311,312
print( check_count( (2, (3, (31, (311, (312, 3)))),4),
                    (2, (5, (31, (311, (312,)))),4))== 4)   # ans: 4, matching 2,31,311,4
print( check_count( (2, (3, (31, (311, 312))), 5),
                    (2, (4, (31, (311, 412, 4))),5)) == 3)   # ans: 3, matching 2,31,5


