#######################################
#   CS1010FC AY2014/2015 Semester 2   #
#    Solutions for Practical Exam     #
#######################################

###################
# Q1 - Tree Mania #
###################

# [ Part A ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#       (either some attempt at recursion or the approach is somewhat
#        valid but recursion is missing or badly broken)
#   5 marks if generally correct, but:
#       -0.5 marks for not returning zero on leaves
#       -1 mark for not handling both lists and tuples in some situations
#       -1 mark for not handling empty sequences in some situations
#       -2 marks for not checking all branches
#       -2 marks for not handling arbitrarily deep trees

def depth(tree):
    if type(tree) != list and type(tree) != tuple:
        return 0
    elif len(tree) == 0:
        return 1
    elif type(tree[0]) == list or type(tree[0]) == tuple:
        return max(1 + depth(tree[0]), depth(tree[1:]))
    else:
        return max(1, depth(tree[1:]))

def depth(tree):
    if type(tree) != list and type(tree) != tuple:
        return 0
    elif len(tree) == 0:
        return 1
    else:
        return max(map(depth, tree)) + 1

print("Testing Q1A")
print("depth(()):", depth(()))
print("depth((1,)):", depth((1,)))
print("depth((1,2)):", depth((1,2)))
print("depth((1,2,3)):", depth((1,2,3)))
print("depth((1,(2,3))):", depth((1,(2,3))))
print("depth((1,((2,3),4),(5,6))):", depth((1,((2,3),4),(5,6))))
print("depth((1,(2,(3,)))):", depth((1,(2,(3,)))))
print("depth([1,2,3]):", depth([1,2,3]))
print("depth([1,[2,3]]):", depth([1,[2,3]]))

# Extra evaluation tests
print("depth([]):", depth([]))
print("depth([[]]):", depth([[]]))
print("depth([[[]]]):", depth([[[]]]))
print("depth(1):", depth(1))
print("depth([1,((2,3),4),(5,6)]):", depth([1,((2,3),4),(5,6)]))
print("depth([1,[[2,3],4],[5,6]]):", depth([1,[[2,3],4],[5,6]]))
print("depth([1,[(2,3),4],[5,6]]):", depth([1,[(2,3),4],[5,6]]))
print("depth([1,[[[[[]]]],[2,3],4],[5,6]]):", depth([1,[[[[[]]]],[2,3],4],[5,6]]))
print("depth([1,[([([],)],),[2,3],4],[5,6]]):", depth([1,[([([],)],),[2,3],4],[5,6]]))
print("depth([1,[[[2,3]],4],[5,6]]):", depth([1,[[[2,3]],4],[5,6]]))
print("depth([[[[[1]]]],2]):", depth([[[[[1]]]],2]))
print("depth([1,[[[[2]]]],3]):", depth([1,[[[[2]]]],3]))
print("depth([[5,6],1,[[[[[1]]]],[2,3],4]]):", depth([[5,6],1,[[[[[1]]]],[2,3],4]]))

# [ Part B ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#       (either some attempt at recursion or the approach is somewhat
#        valid but recursion is missing or badly broken)
#   5 marks if generally correct, but:
#       -0.5 marks for not returning zero on leaves
#       -1 mark for not handling both lists and tuples in some situations
#       -1 mark for not handling empty sequences in some situations
#       -2 marks for not checking all branches
#       -2 marks for not handling arbitrarily deep trees

def max_branching(tree):
    if (type(tree) != list and type(tree) != tuple) or len(tree) == 0:
        return 0
    else:
        return max(len(tree), max(map(max_branching, tree)))

print("===============")
print("Testing Q1B")
print("max_branching(()):", max_branching(()))
print("max_branching((1,)):", max_branching((1,)))
print("max_branching((1,2)):", max_branching((1,2)))
print("max_branching((1,3)):", max_branching((1,3)))
print("max_branching((1,(2,3))):", max_branching((1,(2,3))))
print("max_branching((1,((2,3),4),(5,6))):", max_branching((1,((2,3),4),(5,6))))
print("max_branching((1,[(2,3),4],(5,6))):", max_branching((1,[(2,3),4],(5,6))))
print("max_branching((1,(2,(3,)))):", max_branching((1,(2,(3,)))))
print("max_branching([1,2,3]):", max_branching([1,2,3]))
print("max_branching([1,[2,3]]):", max_branching([1,[2,3]]))

# Extra evaluation tests
print("max_branching([]):", max_branching([]))
print("max_branching([[]]):", max_branching([[]]))
print("max_branching([[[]]]):", max_branching([[[]]]))
print("max_branching(1):", max_branching(1))
print("max_branching([1,((2,3),4),(5,6)]):", max_branching([1,((2,3),4),(5,6)]))
print("max_branching([1,[[2,3],4],[5,6]]):", max_branching([1,[[2,3],4],[5,6]]))
print("max_branching([1,[2,3,4,5,6,7],8]):", max_branching([1,[2,3,4,5,6,7],8]))
print("max_branching([1,[[2,3,4,5,6,7]],8]):", max_branching([1,[[2,3,4,5,6,7]],8]))
print("max_branching([1,[[[2,3,4,5,6,7]]],8]):", max_branching([1,[[[2,3,4,5,6,7]]],8]))
print("max_branching([[[[[1]]]],2]):", max_branching([[[[[1]]]],2]))
print("max_branching([1,[[[[2]]]],3]):", max_branching([1,[[[[2]]]],3]))
print("max_branching([1,[5,6],[[[2,3,4,5,6,7]]],8]):", max_branching([1,[5,6],[[[2,3,4,5,6,7]]],8]))
print("max_branching([1,[32,13],[5,6,7,8,8],[12,41,52,67,14,73,88,1,3]]):", max_branching([1,[32,13],[5,6,7,8,8],[12,41,52,67,14,73,88,1,3]]))


############################
# Q2 - The Unbreakable ERP #
############################

# Helper function
def read_csv(filename):
    with open(filename, 'r') as f:
        lines = tuple(f)[1:] # remove header
    entries = map(lambda x: x[:-1].split(','), lines) # split line 
    return list(entries)

# [ Part A ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   0.5-1 marks for the right idea, but still significantly flawed or incomplete
#   2 marks if generally correct, but:
#       -0.5 marks for considering end time as inclusive
#       -0.5 marks for not returning zero if no entry for specified gantry/time
#       -0.5 marks for missing a data row for whatever reason
#       -1 mark if gantry matching is flawed

def gantry_revenue(cars, gantry, time, filename):
    data = read_csv(filename)
    for num, loc, start, end, price in data:
        if gantry == int(num) and int(start) <= time < int(end):
            return cars * float(price)
    return 0

print("===============")
print("Testing Q2A")
print("gantry_revenue(5000, 31, 709, 'erp_rates.csv'):", gantry_revenue(5000, 31, 709, 'erp_rates.csv'))
print("gantry_revenue(1000, 38, 1500, 'erp_rates.csv'):",gantry_revenue(1000, 38, 1500, 'erp_rates.csv'))
print("gantry_revenue(2000, 71, 910, 'erp_rates.csv'):", gantry_revenue(2000, 71, 910, 'erp_rates.csv'))
print("gantry_revenue(1500, 67, 1905, 'erp_rates.csv'):", gantry_revenue(1500, 67, 1905, 'erp_rates.csv'))
print("gantry_revenue(2500, 56, 857, 'erp_rates.csv'):", gantry_revenue(2500, 56, 857, 'erp_rates.csv'))
print("gantry_revenue(480, 90, 732, 'erp_rates.csv'):", gantry_revenue(480, 90, 732, 'erp_rates.csv'))
print("gantry_revenue(3200, 30, 820, 'erp_rates.csv'):", gantry_revenue(3200, 30, 820, 'erp_rates.csv'))
print("gantry_revenue(4650, 42, 923, 'erp_rates.csv'):", gantry_revenue(4650, 42, 923, 'erp_rates.csv'))
print("gantry_revenue(3800, 20, 1900, 'erp_rates.csv'):", gantry_revenue(3800, 20, 1900, 'erp_rates.csv'))
print("gantry_revenue(0, 67, 1959, 'erp_rates.csv'):", gantry_revenue(0, 67, 1959, 'erp_rates.csv'))

# Extra evaluation tests
print("gantry_revenue(0, 10, 809, 'erp_rates2.csv'):", gantry_revenue(0, 10, 809, 'erp_rates2.csv'))
print("gantry_revenue(780, 50, 1500, 'erp_rates2.csv'):",gantry_revenue(780, 50, 1500, 'erp_rates2.csv'))
print("gantry_revenue(1100, 1, 1210, 'erp_rates2.csv'):", gantry_revenue(1100, 1, 1210, 'erp_rates2.csv'))
print("gantry_revenue(1670, 2, 1920, 'erp_rates2.csv'):", gantry_revenue(1670, 2, 1920, 'erp_rates2.csv'))
print("gantry_revenue(2280, 60, 1108, 'erp_rates2.csv'):", gantry_revenue(2280, 60, 1108, 'erp_rates2.csv'))
print("gantry_revenue(2790, 11, 1655, 'erp_rates2.csv'):", gantry_revenue(2790, 11, 1655, 'erp_rates2.csv'))
print("gantry_revenue(3320, 3, 1845, 'erp_rates2.csv'):", gantry_revenue(3320, 3, 1845, 'erp_rates2.csv'))
print("gantry_revenue(3910, 47, 1700, 'erp_rates2.csv'):", gantry_revenue(3910, 47, 1700, 'erp_rates2.csv'))
print("gantry_revenue(4140, 23, 925, 'erp_rates2.csv'):", gantry_revenue(4140, 23, 925, 'erp_rates2.csv'))
print("gantry_revenue(5200, 66, 1957, 'erp_rates2.csv'):", gantry_revenue(5200, 66, 1957, 'erp_rates2.csv'))

print("gantry_revenue(0, 5, 800, 'erp_rates3.csv'):", gantry_revenue(0, 5, 800, 'erp_rates3.csv'))
print("gantry_revenue(1010, 5, 800, 'erp_rates3.csv'):", gantry_revenue(1010, 5, 800, 'erp_rates3.csv'))
print("gantry_revenue(2300, 5, 830, 'erp_rates3.csv'):", gantry_revenue(2300, 5, 830, 'erp_rates3.csv'))
print("gantry_revenue(2760, 5, 832, 'erp_rates3.csv'):", gantry_revenue(2760, 5, 832, 'erp_rates3.csv'))
print("gantry_revenue(3250, 5, 834, 'erp_rates3.csv'):", gantry_revenue(3250, 5, 834, 'erp_rates3.csv'))
print("gantry_revenue(4420, 5, 835, 'erp_rates3.csv'):", gantry_revenue(4420, 5, 835, 'erp_rates3.csv'))
print("gantry_revenue(5690, 5, 900, 'erp_rates3.csv'):", gantry_revenue(5690, 5, 900, 'erp_rates3.csv'))

# [ Part B ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#   4 marks if generally correct, but:
#       -1 mark for considering end time as inclusive and/or double counting
#       -1 mark for counting two or more passes through the same gantry in the same interval as just one pass
#       -1 mark for not returning zero if no matching time entries are found
#       -1 mark for missing a data row for whatever reason
#       -1 mark for coding it in terms of a broken gantry_revenue
#       -1 mark if gantry matching is flawed

def total_price(gantries, filename):
    data = read_csv(filename)
    total = 0
    for num, loc, start, end, price in data:
        for gantry, time in gantries:
            if gantry == int(num) and int(start) <= time < int(end):
                total += float(price)
    return total

def total_price(gantries, filename):
    total = 0
    for num, time in gantries:
        total += gantry_revenue(1, num, time, filename)
    return total

print("===============")
print("Testing Q2B")
print("total_price([(39, 732), (58, 803), (70, 926)], 'erp_rates.csv'):",total_price([(39, 732), (58, 803), (70, 926)], 'erp_rates.csv'))
print("total_price([(31, 925), (52, 1100)], 'erp_rates.csv'):",total_price([(31, 925), (52, 1100)], 'erp_rates.csv'))
print("total_price([(31, 840), (51, 1735), (74,1830)], 'erp_rates.csv'):",total_price([(31, 840), (51, 1735), (74,1830)], 'erp_rates.csv'))
print("total_price([(40, 705), (41, 925), (93, 1033), (53, 1802)], 'erp_rates.csv'):",total_price([(40, 705), (41, 925), (93, 1033), (53, 1802)], 'erp_rates.csv'))
print("total_price([], 'erp_rates.csv'):",total_price([], 'erp_rates.csv'))
print("total_price([(90, 831)], 'erp_rates.csv'):",total_price([(90, 831)], 'erp_rates.csv'))
print("total_price([(67, 1650), (92, 1732), (46, 1930)], 'erp_rates.csv'):",total_price([(67, 1650), (92, 1732), (46, 1930)], 'erp_rates.csv'))
print("total_price([(35, 701), (68, 915)], 'erp_rates.csv'):",total_price([(35, 701), (68, 915)], 'erp_rates.csv'))
print("total_price([(42, 718), (57, 855), (46, 1904), (67, 1956)], 'erp_rates.csv'):",total_price([(42, 718), (57, 855), (46, 1904), (67, 1956)], 'erp_rates.csv'))
print("total_price([(54, 1200), (43, 1410), (71, 1720)], 'erp_rates.csv'):",total_price([(54, 1200), (43, 1410), (71, 1720)], 'erp_rates.csv'))

# Extra evaluation tests
print("total_price([(23, 732), (1, 834), (18, 1355)], 'erp_rates2.csv'):",total_price([(23, 732), (1, 834), (18, 1355)], 'erp_rates2.csv'))
print("total_price([(49, 925), (4, 1100)], 'erp_rates2.csv'):",total_price([(49, 925), (4, 1100)], 'erp_rates2.csv'))
print("total_price([(2, 840), (16, 1341), (49, 1832)], 'erp_rates2.csv'):",total_price([(2, 840), (16, 1341), (49, 1832)], 'erp_rates2.csv'))
print("total_price([(9, 1512), (60, 1727), (47, 1858), (66, 1951)], 'erp_rates2.csv'):",total_price([(9, 1512), (60, 1727), (47, 1858), (66, 1951)], 'erp_rates2.csv'))
print("total_price([], 'erp_rates2.csv'):",total_price([], 'erp_rates2.csv'))
print("total_price([(3, 1326)], 'erp_rates2.csv'):",total_price([(3, 1326)], 'erp_rates2.csv'))
print("total_price([(48, 1201), (10, 1438), (17, 1609)], 'erp_rates2.csv'):",total_price([(48, 1201), (10, 1438), (17, 1609)], 'erp_rates2.csv'))
print("total_price([(11, 1007), (23, 1102)], 'erp_rates2.csv'):",total_price([(11, 1007), (23, 1102)], 'erp_rates2.csv'))
print("total_price([(66, 617), (66, 1744), (63, 1856), (47, 1946)], 'erp_rates2.csv'):",total_price([(66, 617), (66, 1744), (63, 1856), (47, 1946)], 'erp_rates2.csv'))
print("total_price([(3, 1232), (60, 1810), (47, 1951)], 'erp_rates2.csv'):",total_price([(3, 1232), (60, 1810), (47, 1951)], 'erp_rates2.csv'))

print("total_price([(5, 732), (5, 925)], 'erp_rates3.csv'):",total_price([(5, 732), (5, 925)], 'erp_rates3.csv'))
print("total_price([(5, 600)], 'erp_rates3.csv'):",total_price([(5, 600)], 'erp_rates3.csv'))
print("total_price([(5, 830), (5, 834)], 'erp_rates3.csv'):",total_price([(5, 830), (5, 834)], 'erp_rates3.csv'))
print("total_price([(5, 1015), (5, 1105)], 'erp_rates3.csv'):",total_price([(5, 1015), (5, 1105)], 'erp_rates3.csv'))
print("total_price([], 'erp_rates3.csv'):",total_price([], 'erp_rates3.csv'))
      
# [ Part C ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1 mark for some reasonable attempt, but still significantly flawed or incomplete
#   2-3 marks if output fails on other data sets
#   4 marks if all tests passed, but:
#       -2 marks if result is based on no. of entries rather than maximum time
#       -1 mark if duration computation does not consider hours/minutes properly
#       -1 mark if return tuple instead of list

def most_active_gantries(filename):
    def duration(start,end):
        start_h = int(start[:-2])
        start_m = int(start[-2:])
        end_h = int(end[:-2])
        end_m = int(end[-2:])
        if start_h == end_h:
            return end_m - start_m
        else:
            return (end_h - start_h) * 60 + end_m - start_m
        
    data = read_csv(filename)
    active = {}
    for num,loc,start,end,price in data:
        if int(num) in active:
            active[int(num)] += duration(start, end)
        else:
            active[int(num)] = duration(start, end)
    max_duration = max(active.values())
    most_active = list(filter(lambda x: x[1] == max_duration,list(active.items())))
    return list(map(lambda x:x[0], most_active))


def most_active_gantries(filename): # Alternative Version
    def duration(start, end):
        start = int(start)
        end = int(end)
        start = 60 * (start // 100) + start % 100
        end = 60 * (end // 100) + end % 100
        return end - start
    
    data = read_csv(filename)
    active = {}
    for gantry, loc, start, end, price in data:
        gantry = int(gantry)
        active[gantry] = active.get(gantry, 0) + duration(start, end)
    
    max_duration = max(active.values())
    return [x for x in active if active[x] == max_duration]

print("===============")
print("Testing Q2C")
print("most_active_gantries('erp_rates.csv'):", sorted(most_active_gantries('erp_rates.csv')))
print("most_active_gantries('erp_rates2.csv'):", sorted(most_active_gantries('erp_rates2.csv')))
print("most_active_gantries('erp_rates3.csv'):", sorted(most_active_gantries('erp_rates3.csv')))


#########################
# Q3 - Polynomial Mania #
#########################

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   +1 mark for correct degree method
#       -0.5 marks if zero higher-order coefficients are not removed
#   +1 mark for correct coeff method
#   +1 mark for correct add method
#   +1 mark for correct minus method
#   +2 marks for correct times method
#   +2 marks for correct quotient method
#   +2 marks for correct remainder method
#
#   +0.5 marks for a reasonable attempt but wrong solution for 1 mark methods
#   +1 mark for a reasonable attempt but wrong solution for 2 mark methods

class Polynomial(): # Dictionary Version

    def __init__(self, terms):
        self.dmap = {}
        for i in range(len(terms)):
            if terms[i] != 0:
                self.dmap[i] = terms[i]

    def degree(self):
        if not self.dmap:
            return 0
        return max(list(self.dmap.keys()))

    def coeff(self,d):
        return self.dmap.get(d, 0)

    def coefficients(self): # Helper method - returns [a_0, a_1, ..., a_n]
        result = []
        for i in range(self.degree()+1):
            result.append(self.coeff(i))
        return result
            
    def add(self, p):
        result = Polynomial(()) # create empty polynomial
        result.dmap = self.dmap.copy()
        for d in p.dmap:
            if d in result.dmap:
                result.dmap[d] += p.dmap[d]
            else:
                result.dmap[d] = p.dmap[d]
            if result.dmap[d] == 0:
                del result.dmap[d]  # clean out zero terms.
        return result
    
    def minus(self, p):
        result = Polynomial(()) # create empty polynomial
        result.dmap = self.dmap.copy()
        for d in p.dmap:
            if d in result.dmap:
                result.dmap[d] -= p.dmap[d]
            else:
                result.dmap[d] = -p.dmap[d]
            if result.dmap[d] == 0:
                del result.dmap[d]  # clean out zero terms.
        return result
    
    def times(self,p):
        result = Polynomial(()) # create empty polynomial
        for d1 in self.dmap:
            for d2 in p.dmap:
                d = d1+d2
                if d in result.dmap:
                    result.dmap[d] += self.dmap[d1]*p.dmap[d2]
                else:
                    result.dmap[d] = self.dmap[d1]*p.dmap[d2]
                if result.dmap[d] == 0:
                    del result.dmap[d]  # clean out zero terms.
        return result
        
    def quotient(self,p):
        return Polynomial(self.divide_helper(p)[0])

    def remainder(self,p):
        return Polynomial(self.divide_helper(p)[1])
    
    def divide_helper(self,p): # Helper method - returns [quotient, remainder]
        def helper_divide(a,b):
            a.reverse() # Need to reverse first
            b.reverse() # Need to reverse first

            if len(b)>len(a):
                return [[0], a]
            ans = []
            while len(b)<=len(a):
                if a[0] == 0:  # Remove leading zeros
                    ans.append(0)
                    a = a[1:]
                    continue
                temp = a[:len(b)]
                factor = temp[0]/b[0]
                ans.append(factor)
                for i in range(len(b)):
                    temp[i] -= factor*b[i]
                a = temp[1:]+a[len(b):]
            ans.reverse() # reverse back
            a.reverse()   # reverse back
            return [ans, a]

        def helper_divide2(a,b):  # This version does computations in reverse
            if len(b)>len(a):
                return [[0], a]
            ans = []
            while len(b)<=len(a):
                if a[-1] == 0:  # Remove leading zeros
                    ans.insert(0,0)
                    a = a[:-1]
                    continue
                temp = a[len(a)-len(b):]
                factor = temp[-1]/b[-1]
                ans.insert(0,factor)
                for i in range(len(b)):
                    temp[i] -= factor*b[i]
                a = a[:len(a)-len(b)]+temp[:-1]
            return [ans, a]

        a = self.coefficients() 
        b = p.coefficients() 
        return helper_divide(a,b)

    def print(self): # Helper method - pretty prints the polynomial.
        if not self.dmap:
            return "0"

        def print_d(d,c):
            if d == 0:
                return str(c)
            elif c == 1:
                if d == 1:
                    return "x"
                else:
                    return "x^"+str(d)
            else:
                if d == 1:
                    return str(c)+"x"
                else:
                    return str(c)+"x^"+str(d)
        
        degrees = list(self.dmap.keys())
        degrees.sort(reverse=True)
        result = print_d(degrees[0],self.dmap[degrees[0]])
        for d in degrees[1:]:
            if self.dmap[d] > 0:
                result += " + " + print_d(d,self.dmap[d])
            else:
                result += " - " + print_d(d,-self.dmap[d])
        return result



class Polynomial(): # List Version
    
    def __init__(self, terms):
        terms = list(terms)
        while len(terms) > 1 and terms[-1] == 0:
            terms.pop()
        self.terms = terms
    
    def degree(self):
        return len(self.terms) - 1
    
    def coeff(self,d):
        return self.terms[d]
    
    def coefficients(self): # Helper method - returns [a_0, a_1, ..., a_n]
        # Implemented for you - shouldn't need to change code.
        result = []
        for i in range(self.degree()+1):
            result.append(self.coeff(i))
        return result
    
    def add(self, p):
        a = self.coefficients()
        b = p.coefficients()
        min_len = min(len(a), len(b))
        
        result = [a[i] + b[i] for i in range(min_len)]
        result.extend(a[min_len:])
        result.extend(b[min_len:])
        return Polynomial(result)
    
    def minus(self, p):
        a = self.coefficients()
        b = p.coefficients()
        min_len = min(len(a), len(b))
        
        result = [a[i] - b[i] for i in range(min_len)]
        result.extend(a[min_len:])
        result.extend(list(map(lambda x : -x, b[min_len:])))
        return Polynomial(result)
    
    def times(self,p):
        a = self.coefficients()
        b = p.coefficients()
        result = [0] * (len(a) + len(b))
        for i in range(len(a)):
            for j in range(len(b)):
                result[i + j] += a[i] * b[j]
        return Polynomial(result)
    
    def quotient(self,p):
        val = self.coefficients()
        div = p.coefficients()
        cur = val[-len(div):]
        result = []
        for i in range(len(val) - len(div) - 1, -2, -1):
            q = cur[-1] / div[-1]
            result.insert(0, q)
            for j in range(len(div) - 1):
                cur[j] -= q * div[j]
            cur.pop()
            cur.insert(0, val[i])
        return Polynomial(result)
    
    def remainder(self,p):
        return self.minus(self.quotient(p).times(p))



print("===============")
print("Testing Q3")
p1 = Polynomial((1,0,1))  # x^2+1
print("p1.coefficients():",p1.coefficients())
    
p2 = Polynomial((1,1))  # x+1
print("p2.coefficients():",p2.coefficients())

p3 = p1.add(p2)
print("p1 + p2:",p3.coefficients())

p4 = p1.minus(p2)
print("p1 - p2:",p4.coefficients())

p5 = p1.times(p2)
print("p1 * p2:",p5.coefficients())

p6 = Polynomial((-1,1))  # x-1
p7 = p5.times(p6)
print("p1 * p2 * p6:",p7.coefficients())

p8 = Polynomial((-1,0,0,0,1))  # x^4-1
p9 = p7.quotient(p6)
print("p8 / p6:",p9.coefficients())

p10 = p7.remainder(p6)
print("p8 % p6:",p10.coefficients())

p11 = Polynomial((1,0,1,0,1))  # x^4+x^2+1
p12 = p11.quotient(p2)
print("p11 / p2:",p12.coefficients())

p13 = p11.remainder(p2)
print("p11 % p2:",p13.coefficients())

# Extra evaluation tests
q1 = Polynomial((3,))  # 3
print("q1.coefficients():", q1.coefficients())

q2 = Polynomial((5,7))  # 7x + 5
print("q2.coefficients():", q2.coefficients())

q3 = Polynomial((13,17,19))  # 19x^2 + 17x + 13
print("q3.coefficients():", q3.coefficients())

q4 = Polynomial((23,29,31,37))  # 37x^3 + 31x^2 + 29x + 23
print("q4.coefficients():", q4.coefficients())

q5 = Polynomial((0,41,0,43,0,0,47,0,0))  # 47x^6 + 43x^3 + 41x
print("q5.coefficients():", q5.coefficients())

q6 = Polynomial((3127,0,4087,0,5183,0,0,6557,89,0))  # 89x^8 + 6557x^7 + 5183x^4 + 4087x^2 + 3127
print("q6.coefficients():", q6.coefficients())

q7 = q4.times(q3)
print("q7 = q4 * q3:", q7.coefficients())

q8 = q5.times(q6).times(q7)
print("q8 = q5 * q6 * q7:", q8.coefficients())

q9 = q8.add(q7).minus(q2.times(q1)).add(q1)
print("q9 = (q5 * q6 * q7) + q7 - (q2 * q1) + q1:", q9.coefficients())

q10 = q9.remainder(q8)
print("q10 = q9 % q8:", q10.coefficients())

q11 = q9.quotient(q6)
print("q9 / q6:", q11.coefficients())

q12 = q9.quotient(q5).quotient(q7)
print("q12 = (q9 / q5) / q6:", q12.coefficients())

q13 = q12.quotient(q6)
print("q12 / q6:", q13.coefficients())

q14 = q10.add(q1.times(q2)).minus(q1)
print("q10 + (q1 * q2) - q1:", q14.coefficients())

q15 = q6.add(q5).remainder(q6).minus(q5)
print("((q6 + q5) % q6) - q5:", q15.coefficients())

q16 = q4.minus(q3).remainder(q4).minus(q3).quotient(q3)
print("(((q4 - q3) % q4) - q3) / q3:", q16.coefficients())

zero = Polynomial((0,))
one = Polynomial((1,))

print("1 * q3 * 1:", one.times(q3).times(one).coefficients())
print("1 * q6 * 1:", one.times(q6).times(one).coefficients())
print("0 * q3:", zero.times(q3).coefficients())
print("0 * q6:", zero.times(q6).coefficients())
print("q3 * 0:", q3.times(zero).coefficients())
print("q6 * 0:", q6.times(zero).coefficients())
print("0 + q3 + 0:", zero.add(q3).add(zero).coefficients())
print("0 + q6 + 0:", zero.add(q6).add(zero).coefficients())
print("0 - q3 - 0:", zero.minus(q3).minus(zero).coefficients())
print("0 - q6 - 0:", zero.minus(q6).minus(zero).coefficients())
print("q3 / 1:", q3.quotient(one).coefficients())
print("q6 / 1:", q6.quotient(one).coefficients())
print("q3 % 1:", q3.remainder(one).coefficients())
print("q6 % 1:", q6.remainder(one).coefficients())

