# visualization: https://visualgo.net/en/sorting
#    -- selection sort here is in-place. Ours below code is not.
#    -- merge sort can show the "depth" in the animation. 
#
# https://www.programiz.com/dsa/bubble-sort - this site has all the codes
# https://www.toptal.com/developers/sorting-algorithms
#
#
# In fact, to come up with the time and space complexity of your algorithms, we are also talking about some form of proof
# as we need to argue line by line on the usage and then sum them up (like what we have been doing since young).
#
###########################################################################
#
#  Demonstration on proof 
#
# Condition 1: the sortA has all the same set of elements in the input list bLst 
# Condition 2: the sortA indeed is arranged in an increasing order

# missing: algorithm terminates or not. We need this to achieve the "FULL" proof.
# in doing time complexity, we are actually doing termination proof. 

def selection_sort(bLst):
    aLst = bLst.copy()  # making a copy so that we don't destory bLst
                        # 1.1  aLst is the same as bLst
    sortA = []          # 1.2  (sortA U aLst) == bLst  .... invariants (always true)
    while aLst:
        smallest = 9999999999  # assuming all numbers are no larger than 9999999999
        # 2.1 aLst contains all the numbers larger than those in sortA (this is true initially as sortA is empty)
        # 2.2 sortA has the numbers already sorted before entering the for-loop (this is true as sortA is empty initially)
        for element in aLst:   
            if element < smallest:
                smallest = element
        # 2.3 at the end of the for-loop, smallest is the number in aLst which is indeed no larger than all those other guys in aLst
        # 2.4 since numbers in aLst are all no smaller than those in sortA, the smallest we found is still no smaller than all numbers in sortA
        aLst.remove(smallest)     # 1.3. whatever we remove from aLst, it is added immediately into sortA
        sortA.append(smallest)    #      so, we can confirm that (sortA U aLst) == bLst
        # 2.5. smallest is now added to sortA. This addition maintains the order of items in sortA
        #      because the new guy that just got appended is no smaller than than all those guys already in sortA

        # 2.6. for the very first time, when it is removed and added into sortA, it indeed has the smallest from bLst/aLst
        #      Then, from one round to the next round (while-loop), we get the next number which is still >= those in sortA
        #      but <= all those still in aLst, and added it into sortA.

        # 2.7. Summary: We maintain sortA sorted, and all elements in aLst still no smaller than those in sortA.
        
    # 1.4 Exiting the while-loop, aLst is empty
    # 1.5 as we always maintain that (sortA U aLst) == bLst, since aLst is empty, we now have sortA==bLst (condition 1), AND
    # 2.8 since aLst is empty, sortA==bLst and sortA is sorted (condition 2) 
    return sortA   # 1.5 & 2.8 mean the return here is a return of elements in bLst in a sorted order (smallest to largest) 

b = [4,12,3,1,11,1,5,8,2,3]
print(selection_sort(b))

############################################################################


def merge_sort(lst):
    # when there is just 1 or 0 item, then we are done correctly.
    if len(lst) < 2:  
        return lst
    #
    # by inductive assumption, the following are correctly done for the left and for the right
    left = merge_sort(lst[:len(lst)//2])   
    right = merge_sort(lst[len(lst)//2:])
    return merge(left,right)  # here is the heavy machinery.

# 2 conditions still:
# Condition 1. the results has all the elements in the union of left and right
# Condition 2. elements in the results are indeed sorted
#
def merge(left,right):
    results = []

    # left is sorted with smallest in the front
    # right is sorted with smallest in the front
    # 1.1.  (results U left U right) == (input_left) U (input_right)  
    while left and right:
        # 2.1. at this point, both left and right are not empty. So we can have left[0] and right[0]
        #    then, we also know that left[0] is the smallest of all element in the left
        #    same for right[0] is the smallest of all elements in the right 
        if left[0] < right[0]:        # 2.2 this means that left[0] is the smallest among all in left and right 
            results.append(left[0])   # 2.3 so, this is to add the smallest into results, while this is still
                                      #      larger than all those added into results earlier on.
                                      #      in saying so, we are asserting that results is sorted with the new addition
                                      # 2.4 numbers in results are still no larger than those in left and right thru each loop
            left.remove(left[0])
            # 1.2 append to results followed immediately by removing from the left, so
            #      we maintain (results U left U right) == (input_left) U (input_right) 
        else:
            results.append(right[0])  # 2.2a symmetrical case
            right.remove(right[0])    # 2.3a symmetrical case
                                      # 2.4a symmetrical case
            # 1.2a symmetrical case

    # 1.3 at this point, we still have (results U left U right) == (input_left) U (input_right)
    #     also,
    # 2.5 results remain sorted in increasing order 
    #     also, we know that either left or right is now empty
    if left:                # 1.4 this means that right is empty. This also means that results has all the element from right already
                            # 1.5, so (results U left U emptyset) is the union of (input_left) U (input_right)
        results.extend(left)#     now we put everything in left into results, so, results == (input_left) U (input_right)
              # 2.6.....results remain sorted because it is extended with those numbers in left that are sorted and these
              #         numbers are actually larger than those in results. 
    elif right:                 # 1.4a symmetrical case
                                # 1.5a: same here for the symmetrical case
        results.extend(right)   #       symmetrical case
              # 2.6a....symmetrical case              
    return results  # 1.6 so, results == (input_left) U (input_right) in either case...condition 1.
                    # 2.7 after the extension (2.6, 2.6a), results indeed is sorted for its members. 

a = [4,12,3,1,11,1,5,8,2,3]
print(merge_sort(a))

###########################################################
#
# coin change
#
def cc(a, n):
    if a==0:
        return 1
    elif a<0:
        return 0
    elif n==0:
        return 0
    else:
        return cc(a - denomination(n), n) + cc(a, n-1)

# proof of correctness
# base cases - all correct
# proof by induction
#    cc(a - denomination(n), n) is the number of ways to change (a - denomination(n)) with n different coins
#    cc(a, n-1) is the number of ways to change (a) with n-1 different coins, excluding the nth coin
#
# The number of ways to change amount a with n coins,
# is the sum of
#   the number of ways to change amount a without the coin of denomination(n).....(A),
#     plus
#   the number of ways to change a with one or more coins of denomination(n)....(B)
#
# (A) is exactly cc(a, n - 1)
# (B) is to use at least 1 coin of denomination(n), and thus it is equal to
#     the number of ways to change (a-denomination(n)) since we now confirm to use denomination(n),
#     with still using n coins.
# Thus, the needed number is (A) + (B), which is as specified. 

denom = (1, 5, 10, 20, 50)
def denomination(n):
    return denom[n-1]

print(cc(100, 5))

#####################################################################################
#
# Recitation #4, Q4, (f)
# Implement an improved version of credit_limit that will return
# a schedule with a total number of units is less than or equal to max_credits,
# but with the maximal number of classes.
#
def credit_limit ( schedule , max_credits ):
    if ( total_scheduled_units(schedule) <= max_credits ):  # if schedule==(), 
        return schedule                                     # it will return here if max_credits > 0
    elif max_credits < 0: # don't need to check schedule==() as it is taken care in the above
        return ()         # No solution
    else :
        # Find best schedule by dropping the first course
        schedule1 = credit_limit ( schedule [1:], max_credits )

        # Find best schedule without dropping the first course
        new_max_credits = max_credits - get_units (schedule [0])
        schedule2 = (schedule[0],) + credit_limit (schedule [1:], new_max_credits )

        # Choose the schedule with more courses
        if (len(schedule1) >= len(schedule2)):
            return schedule1
        else :
            return schedule2


### Efficient one by dropping the largest etc.
def credit_limit(schedule, max_credits):
    total = total_scheduled_units(schedule) 

    # go through a loop to delete largest credit guy
    while (total > max_credits):
        largest_so_far = 0
        inx = 0
        # find the largest to remove (no sorting done here)
        for i in schedule:
            t_u = get_module_total_units(i)
            if get_module_total_units(i) > largest_so_far:
                largest_so_far = t_u
                inx = i
        total -= get_units(schedule[inx])
        schedule = schedule[:inx] + schedule[inx+1:]
    return schedule



