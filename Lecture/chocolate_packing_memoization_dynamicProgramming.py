def make_chocolate(desc, weight, rating):
    return (desc, weight, rating)

def get_description(choc):
    return choc[0]

def get_weight(choc):
    return choc[1]

def get_rating(choc):
    return choc[2]

shirks_chocolates = (make_chocolate('caramel dark', 13, 10),
                      make_chocolate('caramel milk', 13, 3),
                      make_chocolate('cherry dark', 21, 3),
                      make_chocolate('cherry milk', 21, 1),
                      make_chocolate('mint dark', 7, 3),
                      make_chocolate('mint milk', 7, 2),
                      make_chocolate('cashew-cluster dark', 8, 6),
                      make_chocolate('cashew-cluster milk', 8, 4),
                      make_chocolate('maple-cream dark', 14, 1),
                      make_chocolate('maple-cream milk', 14, 1))

############ box
def make_box(list_of_choc,weight,rating):
    return (list_of_choc,weight,rating)

def make_empty_box():
    return make_box((),0,0)

def box_chocolates(box):
    return box[0]

def box_weight(box):
    return box[1]

def box_rating(box):
    return box[2]

def add_to_box(choc, box):
    return make_box(box_chocolates(box)+(choc,),
                    box_weight(box) + get_weight(choc),
                    box_rating(box) + get_rating(choc))

def better_box(box1,box2):
    if box_rating(box1) > box_rating(box2):
        return box1
    else:
        return box2

memoize_table = {}
def pick(chocs,weight_limit):
    if chocs == () or weight_limit==0:
        return make_empty_box()
    elif get_weight(chocs[0]) > weight_limit: # 1st too heavy
        return pick(chocs[1:],weight_limit)
    elif (chocs, weight_limit) in memoize_table:
        return memoize_table[(chocs, weight_limit)]
    else:
        # none of 1st kind
        box1 = pick(chocs[1:],weight_limit)    # at least one of 1st kind
        box2 = add_to_box(chocs[0], pick(chocs, weight_limit - get_weight(chocs[0])))
        memoize_table[(chocs,weight_limit)] = better_box(box1, box2)
        return memoize_table[(chocs, weight_limit)]

result1 = (pick(shirks_chocolates, 1000))
print(result1)

# row 0: weight_limit is zero
# row 1: weight_limit is 1
# row weight_limit is weight_limit
#
# column 0: no chocolate
# column 1: with first chocs
# column 2: with first two chocs
# column len(chocs)+1: with all chocs
def pick(chocs, weight_limit):
    row = [make_empty_box()]*(len(chocs)+1)     # each item is an empty box
    table = []                                  # initially, table is empty
    for i in range(weight_limit+1):             # we have total weight_limit+1 row
        table.append(row.copy())

    for j in range(1,len(chocs)+1):              # current chocs
        for i in range(1, weight_limit+1):       # current weight
            box1 = table[i][j-1]                 # box1 does not use the jth chocolate
            if (i - get_weight(chocs[j-1])) > 0: # notice the jth chocolate is with index j-1
                box2 = add_to_box(chocs[j-1], table[i-get_weight(chocs[j-1])][j])
            else:
                box2 = make_empty_box()          # when no enough weight_limit to include jth chocolate

            table[i][j] = better_box(box1, box2) # between the two possible boxes, take the better one

    return table[weight_limit][len(chocs)]       # return the last entry in the table
   
result2 = (pick(shirks_chocolates, 1000))
print(result2)















