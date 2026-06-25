############## TOPIC 1 ###############
#
# Question 1
def make_mtf():
    pass

##m = make_mtf()
##m("append",3)
##m("append", 5)
##m("append", 55)
##m("append", 66)
##print(m("list"))          # Ans: [3, 5, 55, 66]
##print(m("find", 55))      # Ans: 2
##print(m("list"))          # Ans: [55, 3, 5, 66]
##print(m("movement"))      # Ans: 2
##print(m("find", 66))      # Ans: 3
##print(m("list"))          # Ans: [66, 55, 3, 5]
##print(m("find", 56))      # Ans: -1
##m("remove", 5)            # 5 in m is removed
##m("remove", 56)           # No change to m
##print(m("list"))          # Ans: [66, 55, 3]
##print(m("movement"))      # Ans: 5


############## TOPIC 2 ###############
#   
# Question 2
#
from runes import *
def center_pic( pic1, pic2):
    return beside(stack(pic1, pic2), stack(pic2, pic1))

def side(pic, n):
    pass

##show(side(heart_bb, 3))

#################
# Question 3
#
def top(pic, n):
    pass

##show(top(heart_bb, 3))

##############
# Question 4
#
def egyptian_with_corners ( ribbon_pic, center_pic, n):
    pass

##show(egyptian_with_corners( heart_bb, \
##                            center_pic(make_cross(nova_bb), make_cross(heart_bb)), 7))

##show(egyptian_with_corners( heart_bb, \
##                            center_pic(make_cross(nova_bb), make_cross(heart_bb)), 3))
     
############## TOPIC 3 ###############
#   
# Question 5
#

def cut_rod_mm(n, prices):
    pass

##print(cut_rod_mm(45, {1:1, 2:5, 3:8, 4:9, 5:10, 6:17, 7:17, 8:20, 9:24, 10:30}))
##print(cut_rod_mm(58, {1:1, 2:5, 3:8, 4:9, 5:10, 6:17, 7:17, 8:20, 9:24}))

############## 
#   
# Question 6
#
def cut_rod_limit_10m (m, n, prices):
# parameter m is the limit on length 10, where n is the input rod length
    pass

##print(cut_rod_limit_10m(3, 45, {1:1, 2:5, 3:8, 4:9, 5:10, 6:17, 7:17, 8:20, 9:24, 10:30}))
##print(cut_rod_limit_10m(2, 58, {1:1, 2:5, 3:8, 4:9, 5:10, 6:17, 7:17, 8:20, 9:24, 10:30}))

############## 
#   
# Question 7
#
def cut_rod_limit_10m_6k(m, k, n, prices):
# Be careful: parameter m is for length 10, and k is for length 6. DO NOT MIX UP.
    pass

##print(cut_rod_limit_10m_6k(2, 2, 45, {1:1, 2:5, 3:6, 4:9, 5:10, 6:17, 7:17, 8:20, 9:25, 10:30}))
##print(cut_rod_limit_10m_6k(2, 2, 58, {1:1, 2:5, 3:6, 4:9, 5:10, 6:17, 7:17, 8:20, 9:25, 10:30}))



############## TOPIC 4 ###############
#   
# Question 8
#
class nearest_neighbor(object):
    def __init__(self):
        pass
	
    def data(self):
        pass
	
    def add_data(self, new_data):
        pass

    def find_nearest_neighbor(self, point):
        pass

##ps = nearest_neighbor()
##ps.add_data(3.4) # first point added
##ps.add_data(3.7) # second point added
##ps.add_data(6.6) # third point added
##ps.add_data(5.0) # fourth point added
##ps.add_data(6.6) # duplicated point, so not added
##print(ps.data())
###
### Ans: (4, {3.7,3.4,5.0,6.6}, {3: [3.4,3.7], 4: [3.4,3.7], 6: [6.6], 7: [6.6], 5:[5.0]})
##
##print(ps.find_nearest_neighbor(7))          # Ans: [6.6]
##print(ps.find_nearest_neighbor(7.7))        # Ans: None
##print(ps.find_nearest_neighbor(3.54999999)) # Ans: [3.4]
##print(ps.find_nearest_neighbor(3.55000001)) # Ans: [3.7]
##print(ps.find_nearest_neighbor(3.55))       # Ans: [3.4,3.7]
##






