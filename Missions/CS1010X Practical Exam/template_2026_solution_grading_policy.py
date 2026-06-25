################################
#
# Notes:
#  1. if you are using a function missing in a part, I have added your function for the evaluation
#     So, it should be fair to then judge whether the code is correct or not.
#  2. For codes that run over time, I have tried my best to allow more time by running it on my
#     laptop. Some cases do pass as a result, but I can't wait forever for some codes to complete.
#     So, your grade is based on whatever I am allowed to wait.
#  3. There are some that reach maximum recursion depth. These are considered incorrect.
#  4. Note that evaluation cases are grouped into batches (except for Topic 1). Your program must pass
#     all the evaluation cases within a batch to receive credit for the batch. That is, you should not
#     count how many cases your program has passed to receive credit. The credit is given for each batch.
#     See below: Question (batch of, credit)
#        Q3 (2, 0.5), (2, 0.5), (4, 1.0)
#        Q4 (4, 1.0), (8, 2.0)
#        Q5 (2, 1.0), (4, 2.0)
#        Q6 (3, 1.0), (6, 2.0)
#        Q7 (2, 1.0), (6, 2.0)
#  5. If you want to contest (you have till 5 June 2026), be sure you check carefully the above
#     marking policy that there is likely a wrong marking by us. Should you know clearly that your
#     case is not supported, please do not contest as it will waste time and we reserve the right
#     to check your codes carefully to penalize bad codes. Contest can be done by marking clearly
#     "contest" (with reasoning) in your comment section of your submission. 
#  6. There are a small number of cases (Q6) where our evaluation cases did not catch problems in your
#     code (as your code did not pass all public cases), we have to give you full credit still. 


################################
#
# Topic 1
#
#
# Q1
#
from runes import *

def shooting_star(n, star):
    if n==1:
        return star
    else:
        return beside( star,
                       stack( shooting_star(n-1, star), star))
    

###########################

#show( shooting_star( 2, make_cross(nova_bb)) )

# 0.5 mark for each case
#
#show( shooting_star( 2, make_cross(nova_bb)) ) 
#show( shooting_star( 3, make_cross(rcross_bb)) ) 
#show( shooting_star( 4, make_cross(sail_bb)) )
#show( shooting_star( 5, make_cross(corner_bb)) )
#show( shooting_star( 6, make_cross(heart_bb)) )
#show( shooting_star( 7, make_cross(nova_bb)) ) 

##########################
#
# Q2
#
def shooting_star_s(n, star):
    if n==1:
        return star
    else:
        return beside( stack_frac(1/4, blank_bb, stack_frac(2/3,star, blank_bb)),
                       stack( shooting_star_s(n-1, star), star))

show( shooting_star_s(6, make_cross(nova_bb)) )

# 0.5 mark for each case
#
#show( shooting_star_s( 2, make_cross(nova_bb)) ) 
#show( shooting_star_s( 3, make_cross(rcross_bb)) ) 
#show( shooting_star_s( 4, make_cross(sail_bb)) )
#show( shooting_star_s( 5, make_cross(corner_bb)) )
#show( shooting_star_s( 6, make_cross(heart_bb)) )
#show( shooting_star_s( 7, make_cross(nova_bb)) ) 

#=================================================================
################################
#
# Topic 2 -- time limit is set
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
# Q3 - 2 marks
#
def cut_rod_limits_two_lengths_not_both(x1, num1, x2, num2, n, prices):
    opt1 = cut_rod_limit_len_x_to_num(x1, num1, n, prices)
    opt2 = cut_rod_limit_len_x_to_num(x2, num2, n, prices)
    if opt1 >= opt2:
        return opt1
    else:
        return opt2

print("===== Q3 ======")
prices = {1: 1, 2: 2, 3: 7, 4: 9, 5: 10, 6: 20, 7: 22}
print(cut_rod_limits_two_lengths_not_both(6, 1, 3, 2, 18, prices) == 60 )

# evaluation cases
# Both cases must be correct to receive 0.5 mark
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(8, 2, 9, 1, 26, prices))  # ans: 78, [9, 9, 8]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(9, 1, 8, 2, 25, prices))  # ans: 75, [8, 8, 9]

# Both cases must be correct to receive 0.5 mark
# same condition - make it into 2 groups 
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(8, 0, 9, 0, 25, prices))  # ans: 74, [7, 9, 9]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 14, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(7, 2, 7, 2, 21, prices))   # ans: 62, [5, 8, 8]


# All cases must be correct to receive 1 mark
# robustness testing here on big examples.
# If your program is taking a "long" time for an input, it will fail the test cases too.
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(8, 2, 9, 1, 2600, prices))  # ans: 7800
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(9, 1, 8, 2, 2500, prices)) # ans: 7500
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(8, 0, 9, 0, 2500, prices))  # ans: 7499
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 24, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_not_both(7, 2, 7, 2, 2100, prices))   # ans: 6306


##########################
#
# Q4
#
def cut_rod_limits_two_lengths_together(x1, x2, num, n, prices):
    max_price = 0
    p = prices.copy()
    price_x1 = p[x1]
    price_x2 = p[x2]
    p[x1] = 0
    p[x2] = 0 
    for i in range(num + 1):
        for j in range(num + 1 - i):
            if (n - x1*i - x2*j) >= 0:
                res = cut_rod(n - x1*i - x2*j, p)
                if (res + i*price_x1 + j*price_x2) > max_price:
                    max_price = res + i*price_x1 + j*price_x2

    return max_price

print("===== Q4 ======")
prices = {1: 1, 2: 2, 3: 7, 4: 9, 5: 10, 6: 20, 7: 22}
print( cut_rod_limits_two_lengths_together (6, 3, 3, 18, prices) == 60)
print( cut_rod_limits_two_lengths_together (6, 3, 2, 18, prices) == 53)

# evaluation cases
# Some of you got lucky to pass all cases while the code has problem.
# In particular, the approach to use cut_rod_limit_len_x_to_num should not work
# as the limit is a number below the given num. So, the sum may not be exactly num.
# I shall leave the rest to your thinking. 

# 1 mark
# These are grouped together to give you method mark.
# Failing any case means your code can't pass the basic method mark, and thus receives 0 credit
# 
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 9, 2, 26, prices))  # ans: 76, [1, 7, 9, 9]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(9, 8, 2, 25, prices))  # ans: 74, [7, 9, 9]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 9, 2, 25, prices))  # ans: 74, [7, 9, 9]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 9, 0, 25, prices))  # ans: 69, [4, 7, 7, 7]


# 2 marks
# These are grouped together to test your program.
# Failing any case means your code has problem and will not receive any credit.
# If your program is taking a "long" time for an input, it will fail the test cases too.
#
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 9, 2, 2600, prices))  # ans: 7800
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(9, 8, 2, 2500, prices))  # ans: 7144
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 9, 2, 2500, prices))  # ans: 7144
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 9, 0, 2500, prices))  # ans: 7141

prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 14, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(7, 6, 2, 21, prices))   # ans: 62
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 14, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(7, 6, 2, 2100, prices))   # ans: 6300
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 14, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 7, 2, 21, prices))   # ans: 62
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 14, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_together(8, 7, 2, 2100, prices))   # ans: 6299



##########################
#
# Q5
#
def cut_rod_limits_two_lengths_to_odd_sum(x1, x2, n, prices):
    max_price = 0
    p = prices.copy()
    price_x1 = p[x1]
    price_x2 = p[x2]
    p[x1] = 0
    p[x2] = 0 

    # calculate the largest number for length x1
    num1 = n//x1
    #print("num1:", num1)
    
    for i in range(0, num1 + 1):
        num2 = (n - i*x1)//x2
        if i%2==0:
            start = 1
        else:
            start = 0
        for j in range(start, num2 + 1, 2):
            #print(i, j)
            if (n - x1*i - x2*j) >= 0:
                res = cut_rod(n - x1*i - x2*j, p)

                if (res + i*price_x1 + j*price_x2) > max_price:
                    max_price = res + i*price_x1 + j*price_x2

    return max_price

print("===== Q5 ======")
prices = {1: 1, 2: 2, 3: 7, 4: 9, 5: 10, 6: 20, 7: 22}
print( cut_rod_limits_two_lengths_to_odd_sum(6, 3, 17, prices) == 51)
print( cut_rod_limits_two_lengths_to_odd_sum(4, 5, 17, prices) == 51)

# 1 mark
# These are grouped together to give you method mark.
# Failing any case means your code can't pass the basic method mark, and thus receives 0 credit
# 
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 21, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_to_odd_sum(8, 9, 26, prices))  # ans: 78, [8, 9, 9]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_to_odd_sum(9, 8, 25, prices))  # ans: 75, [9, 8, 8]

# 2 marks
# These are grouped together to test your program.
# Failing any case means your code has problem and will not receive any credit.
# If your program is taking a "long" time for an input, it will fail the test cases too.
#
# large
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_to_odd_sum(8, 9, 240, prices))  # ans: 720, [8, 8, 8, 9, 9, ...]
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_to_odd_sum(7, 6, 240, prices))  # ans: 719, [8, 8, ..., 8, 9, 7]

# larger
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_to_odd_sum(8, 9, 888, prices))  # ans: 2664
prices = {1: 1, 2: 2, 3: 5, 4: 9, 5: 11, 6: 15, 7: 20, 8: 24, 9: 27}
print(cut_rod_limits_two_lengths_to_odd_sum(7, 6, 888, prices))  # ans: 2663


#=================================================================
################################
#
# Topic 3
#
# Q6
#
def check_structure (L1, L2):
    if L1==() and L2==():
        return True
    elif (L1 == () and L2 != ()) or (L1 != () and L2 ==()):
        return False
    else:
        if len(L1) != len(L2):
            return False 
        else:
            #print(L1, L2)
            item1_0 = L1[0]
            item2_0 = L2[0]
            if type(item1_0) != type(item2_0):
                return False # and check_structure(L1[1:], L2[1:])  # the and part is not needed for here
            elif isinstance(item1_0, tuple) or isinstance(item2_0, tuple):
                return check_structure( item1_0, item2_0 ) and check_structure(L1[1:], L2[1:])
            else:
                return check_structure (L1[1:], L2[1:])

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

# 
# 1 mark
# These are grouped together to give you method mark.
# Failing any case means your code can't pass the basic method mark, and thus receives 0 credit
# 
print( check_structure( (2, 3, 4, 1,1,1,1,1,1), (3, 4, 5,2,2,2,2,2,2)) == True)      
print( check_structure( ((2,), 3, (3, 4)), ((3,), 3, (4, 4))) == True)
print( check_structure( (1,1,1,2, 3, 4, 5), (3, 4, 5,1,1,1,1,1)) == False)  

# 2 marks
# Since a program can be lucky to "guess" correctly True or False.
# So, all these cases are grouped together to get rid of "lucky" answer (2^6 choices)
# Failing any case means your code has problem and will not receive any credit.
#
print( check_structure( ( (2,), (3,), (4,) ), ( (3,), (4,), (5,))) == True)        
print( check_structure( (2, ((3, 6), 7), 4, (1,2)), (3, ((4, 6), 8), 5, (1,2))) == True)  
print( check_structure( ((3, 4), 2, 2, (2,2) ), ((3,4), 2,2, (2,2,2))) == False)      

print( check_structure( (2, (3, (31, (311, 312, (1,2), ((1,2),)))), 4, ((1,2),)),
                        (3, (5, (31, (311, 312, (2,2), ((1,2),)))), 6, ((1,2),)) ) == True)         
print( check_structure( (2, (3, (31, (311, 312))), 4, (((2,),),)),
                        (3, (4, (41, (411, (412,))), 5, (((2,),),)))) == False)      
print( check_structure( (2, (3, (31, (311, 312))), 4, (5,5) ),
                        (3, (4, (41, (411, 412))), 4, (5,5) )) == True)    
#########################
#
# Q7
#
def check_count (L1, L2):
    if L1==() and L2==():
        return 0
    elif (L1 == () and L2 != ()) or (L1 != () and L2 ==()):
        return 0  
    else:
        if len(L1) != len(L2): 
            return 0 # check_count(L1[:1], L2[:1]) + check_count(L1[1:], L2[1:])
        else:
            #print(L1, L2)
            item1_0 = L1[0]
            item2_0 = L2[0]
            if type(item1_0) != type(item2_0):
                return 0 + check_count(L1[1:], L2[1:]) # --- different from the check_structure here....
            elif isinstance(item1_0, tuple) or isinstance(item2_0, tuple):
                return check_count( item1_0, item2_0 ) +  check_count(L1[1:], L2[1:])
            else:  # match
                if item1_0 == item2_0:
                    return 1 + check_count(L1[1:], L2[1:])
                else:
                    return check_count(L1[1:], L2[1:])   

#########################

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
                    (2, (5, (31, (311, (312,)))),4))== 4)    # ans: 4, matching 2,31,311,4
print( check_count( (2, (3, (31, (311, 312))), 5),
                    (2, (4, (31, (311, 412, 4))),5)) == 3)   # ans: 3, matching 2,31,5

# 
# 1 mark
# These are grouped together to give you method mark.
# Failing anyone means your code can't pass the basic method mark, and thus receives 0 credit
#
print("====evaluation====")

print( check_count( (2, 3, 4, 5, 6, 7, 8), (2, 5, 1, 1, 1, 1) ) == 0)     
print( check_count( (2, 3, 4, 5, 6, 7), (2, 3, 5, 5, 6, 7) ) == 5)        

# 2 marks
# These are grouped together to test your program.
# Failing anyone means your code has problem and will not receive any credit.
#
print( check_count( (2, 3, 4, 4, 5, 6), (1, (3,), 4, 4, 4, 6) ) == 3)    
print( check_count( (2, (3,), 4), (1, (3,), 5 ) ) == 1) 
print( check_count( (2, (3,), 4, 5), (2, 3, (4,), 5) ) == 2) 
print( check_count( (2, (3, (5, 4)), 4), (2, (3, (5, 4)), 6) ) == 4)

print( check_count( (2, (3, (31, (311, (312,)))), 4),
                    (1, (5, (31, (311, (312,)))), 6 )) == 3)
print( check_count( (12, (3, (31, (311, (312, 3)))),4, (312, 3), 12, (3, (31, (311, (312, 3, 3)))),4, (312, 3)),
                    (22, (5, (31, (311, (312,)))),  4, (312, 3), 22, (3, (31, (311, (312, 3)))),4, (312, 3)) ) == 11)   # ans: 4, matching 2,31,311,4


