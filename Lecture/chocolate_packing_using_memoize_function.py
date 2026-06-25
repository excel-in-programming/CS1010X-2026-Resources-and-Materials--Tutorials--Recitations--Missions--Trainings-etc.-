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

def pick(chocs,weight_limit):
    if chocs == () or weight_limit==0:
        return make_empty_box()
    elif get_weight(chocs[0]) > weight_limit: # 1st too heavy
        return pick(chocs[1:],weight_limit)
    else:
        # none of 1st kind
        box1 = pick(chocs[1:],weight_limit)    # at least one of 1st kind
        box2 = add_to_box(chocs[0], pick(chocs, weight_limit - get_weight(chocs[0])))
        return better_box(box1,box2)

#################### memoize function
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

# Example 3: Chocolate Packing - using memoize function

def pick(chocs,weight_limit):
    def pick_helper(chocs,weight_limit):
        if chocs == () or weight_limit==0:
            return make_empty_box()
        elif get_weight(chocs[0]) > weight_limit:  
            return pick(chocs[1:],weight_limit)  
        else:
            box1 = pick(chocs[1:],weight_limit)  
            box2 = add_to_box(chocs[0],pick(chocs, weight_limit-get_weight(chocs[0])))
            return better_box(box1,box2)
    return memoize(pick_helper)(chocs, weight_limit)


