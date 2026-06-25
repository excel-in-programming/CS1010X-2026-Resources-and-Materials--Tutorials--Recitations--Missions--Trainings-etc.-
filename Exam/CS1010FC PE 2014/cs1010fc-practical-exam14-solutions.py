# CS1010FC AY2013/2014 Semester 2 
# Solutions for Practical Exam
#

# Problem 1
# ------------
def swap(chars):
    if len(chars)<2:
        return chars
    else:
        return chars[1]+chars[0]+swap(chars[2:])

print("Testing Q1")
print("swap(\"a\"):" + swap("a"))
print("swap(\"ab\"):" + swap("ab"))
print("swap(\"abc\"):" + swap("abc"))
print("swap(\"abcc\"):" + swap("abcc"))
print("swap(\"baabaablack\"):" + swap("baabaablack"))

# Extra evaluation tests

print("swap(\"\"):" + swap(""))
print("swap(\"1\"):" + swap("1"))
print("swap(\"12\"):" + swap("12"))
print("swap(\"123\"):" + swap("123"))
print("swap(\"1234\"):" + swap("1234"))
print("swap(\"12345\"):" + swap("12345"))

def rotate(chars, n, k): 
    def helper(chars): # len(chars)<=n, left shift by k%n
        shift = k%n
        return chars[shift:]+chars[:shift]
    if len(chars)<n:
        return chars
    else:
        return helper(chars[:n]) + rotate(chars[n:],n,k)

print("rotate(\"baabaablack\",2,1):" + rotate("baabaablack",2,1))
print("rotate(\"baabaablack\",3,0):" + rotate("baabaablack",3,0))
print("rotate(\"baabaablack\",3,1):" + rotate("baabaablack",3,1))
print("rotate(\"baabaablack\",3,2):" + rotate("baabaablack",3,2))
print("rotate(\"baabaablack\",3,3):" + rotate("baabaablack",3,3))
print("rotate(\"baabaablack\",3,4):" + rotate("baabaablack",3,4))

# Extra evaluation tests

print("rotate(\"\",2,1):" + rotate("",2,1))
print("rotate(\"\",2,2):" + rotate("",2,2))
print("rotate(\"baabaablack\",4,0):" + rotate("baabaablack",4,0))
print("rotate(\"baabaablack\",4,1):" + rotate("baabaablack",4,1))
print("rotate(\"baabaablack\",4,2):" + rotate("baabaablack",4,2))
print("rotate(\"baabaablack\",4,3):" + rotate("baabaablack",4,3))
print("rotate(\"baabaablack\",4,4):" + rotate("baabaablack",4,4))
print("rotate(\"abcdefg\",1,0):" + rotate("abcdefg",1,0))
print("rotate(\"abcdefg\",1,1):" + rotate("abcdefg",1,1))
print("rotate(\"abcdefg\",1,2):" + rotate("abcdefg",1,2))
print("rotate(\"abcdefg\",3,0):" + rotate("abcdefg",3,0))
print("rotate(\"abcdefg\",3,1):" + rotate("abcdefg",3,1))
print("rotate(\"abcdefg\",3,2):" + rotate("abcdefg",3,2))
print("rotate(\"abcdefg\",3,3):" + rotate("abcdefg",3,3))
print("rotate(\"abcdefg\",3,4):" + rotate("abcdefg",3,4))


# Problem 2
# ------------

# Helper function
def read_csv(filename):
    with open(filename, 'r') as f:
        lines = tuple(f)[1:] # remove header
    entries = map(lambda x: x[:-1].split(','), lines) # split line
    cleaned = map(lambda x: x[0].split() + x[1:], entries) # split date
    return list(cleaned)


# Part A
def average_rate(start_date, end_date, filename):
    data = read_csv(filename)
    count = 0
    total = 0
    start = False
    for date,day,rate,cur1,cur2 in data:
        if date == start_date: # Start counting
            start = True
        if start:
            count += 1
            total += float(rate)
        if date == end_date: # Done counting
            break
    return total/count

print("\nTesting Q2")
print(average_rate('11/26/2013', '1/31/2014', 'sgd-rmb.csv') == 4.798673749999999)
print(average_rate('11/26/2013', '5/23/2014', 'sgd-myr.csv') == 2.59280477124183)
print(average_rate('11/26/2013', '1/31/2014', 'sgd-myr.csv') == 2.5881937931034478)
print(average_rate('11/26/2013', '1/31/2014', 'sgd-myr2.csv') == 2.5880032142857137)

# Extra evaluation tests
print(average_rate('2/13/2014', '2/13/2014', 'sgd-rmb.csv') == 4.79213)
print(average_rate('2/13/2014', '5/13/2014', 'sgd-rmb.csv') == 4.90968552631579)


# Part B
def convert(AB_filename, AC_filename):
    ab_data = read_csv(AB_filename)
    ab_dict = {}
    for date,day,rate,cur1,cur2 in ab_data:
        ab_dict[date] = float(rate)

    ans = {}
    ac_data = read_csv(AC_filename)
    for date,day,rate,cur1,cur2 in ac_data:
        if date in ab_dict:
            ans[date] = float(rate)/ab_dict[date]
    return ans


myr_rmb = convert('sgd-myr.csv', 'sgd-rmb.csv')
print(myr_rmb['4/29/2014']==1.9136195527357778)
print(('5/9/2014' in myr_rmb) == False)

myr_rmb1 = convert('sgd-myr2.csv', 'sgd-rmb.csv')
print(myr_rmb1['4/30/2014'] == 1.9237253527095648)
print('5/9/2014' in myr_rmb1)

# Extra evaluation tests
rmb_myr = convert('sgd-rmb.csv', 'sgd-myr.csv')
print(rmb_myr['2/24/2014'] == 0.5383530581182245)
print(('3/16/2014' in rmb_myr) == False)
print(('5/9/2014' in rmb_myr) == False)


# Part C

def trade(filename, amt):
    data = read_csv(filename)
    rates = list(map(lambda x: float(x[2]), data))
    num_entries = len(rates)
    max_amt = amt
    for i1 in range(num_entries - 1):
        for i2 in range(i1 + 1, num_entries):
            end_amt = amt * rates[i1] / rates[i2]
            if end_amt > max_amt:
                max_amt = end_amt
    return max_amt

print(trade('sgd-myr.csv',100) == 102.88575760417642)
print(trade('sgd-myr2.csv',100) == 102.88575760417642)
print(trade('sgd-rmb.csv',50) == 51.53180938046961)

# Extra evaluation tests
print(trade('sgd-rmb.csv',1000) == 1030.6361876093922)
print(trade('sgd-rmb2.csv',1000) == 1000)
print(trade('sgd-rmb3.csv',1000) == 1000)


# Problem 3
# ------------
class Mutant():
    def __init__(self, name):
        self.name = name
        self.master = self

    def get_name(self):
        return self.name
    def get_master(self):
        return self.master
    def is_slave(self):
        return self.get_master() is not self
    def set_master(self, master):
        self.master = master
        
    def free(self):
        if self.is_slave():
            self.master.set_slave(None)
            self.master = self
        
    def get_mastermind(self):
        mas = self.get_master()
        return self if mas is self else mas.get_mastermind()

class Telepath(Mutant):
    def __init__(self, name, strength):
        self.strength = strength
        self.slave = None
        super().__init__(name)
        
    def get_strength(self):
        return self.strength    
    def get_slave(self):
        return self.slave
    def set_slave(self, s):
        self.slave = s
        
    def present_body(self):
        body = self
        while isinstance(body, Telepath) and body.slave:
            body = body.slave
        return body
    
    def control(self, m):
        m.free()
        m.set_master(self)
        self.set_slave(m)
        
    def mind_control(self, m):
        m_mm = m.get_mastermind()
        if (self.is_slave() or
            m_mm is self.get_mastermind() or
            (isinstance(m_mm, Telepath) and
             m_mm.get_strength() >= self.get_strength())):
            return
        tail_mutant = self.present_body()
        if isinstance(tail_mutant, Telepath):
            tail_mutant.control(m)
        

    def release(self, *target):
        if (self.is_slave() or
            not self.slave or
            (target and target[0] is self) or
            (target and target[0].get_mastermind() is not self)):
            return
        new_last_body = target[0].get_master() if target else self
        while self.present_body() is not new_last_body:
            self.present_body().free()

# Marks Distribution
# ------------------

print("Q3 Grading Tests")

# =======

# Abbrevs.
# M - Mutant
# T - Telepath
# _s .s - 's slave
# _m .m - 's master
# _mm .mm - 's mastermind
# ctrl - mind_control
# rel - release

# helpers
def str_M(m):
    return m.get_name() if isinstance(m,Mutant) else (str(m) + "("+ str(type(m)) +")")
def Telepaths(seq):
    telepaths = []
    for name, lvl in seq:
        telepaths.append(Telepath(name, lvl))
    return telepaths
def chain(*seq):
    if len(seq) == 1: seq = seq[0]
    A = seq[0]
    for t in seq[1:]:
        A.mind_control(t)
    return seq
def get_m(*Ms):
    return tuple(map(lambda x: x.get_master(), Ms))
def get_s(*Ts):
    return tuple(map(lambda x: x.get_slave(), Ts))

# tests

def test_M_init_get_m():
    A = Mutant("A")
    A_m, name = A.get_master(), A.get_name()
    output = ((name == 'A') and (A_m is A))
    err_str = "name=" + name + ", A.m=" + str_M(A_m)
    return output if output else err_str

def test_T_init_get_s():
    B = Telepath("B", 10)
    name = B.get_name()
    B_m, B_s = B.get_master(), B.get_slave()
    is_M = isinstance(B,Mutant)
    output = ((name == 'B') and is_M and
              (B_m is B) and (B_s == None))
    err_str = "name=" + name + ", B.m=" + str_M(B_m) + \
              ", B.s=" + str_M(B_s) + ", is_M=" + str(is_M)
    return output if output else err_str

def test_M_mm_init():
    A = Mutant("A")
    A_mm = A.get_mastermind()
    output = A_mm is A
    err_str = "A.mm=" + str_M(A_mm)
    return output if output else err_str

def test_T_ctrl_M():
    A, B = chain([Telepath('A', 1), Mutant('B')])
    A_s, B_m = A.get_slave(), B.get_master()
    output = (A_s is B) and (B_m is A)
    err_str = '[A->B] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m)
    return output if output else err_str

def test_T_ctrl_T():
    # check compare level
    A, B, C, D = Telepaths((('A',2),('B',1),('C',2),('D',3)))
    A, B = chain((A, B))
    C, D = chain((C, D))
    A_s, B_m = A.get_slave(), B.get_master()
    C_s, D_m = C.get_slave(), D.get_master()
    output = (A_s is B) and (B_m is A) and (C_s == None) and (D_m is D)
    err_str = '[A->B;C;D] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m) + \
              ', C.s=' + str_M(C_s) + \
              ', D.m=' + str_M(D_m)
    return output if output else err_str

def test_T_ctrl_mm():
    # depends on test_T_ctrl_1M
    # chain should remain intact
    A, B, C = Telepaths([('A',3),('B',2),('C',1)])
    B, C = chain(B, C)
    A, B = chain(A, B) # hijack mm
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is B) and (B_m is A) and (B_s is C) and (C_m is B)
    err_str = '[A->B->C] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m) + \
              ', B.s=' + str_M(B_s) + \
              ', C.m=' + str_M(C_m)
    return output if output else err_str

def test_T_ctrl_slave():
    A, B, C = Telepaths([('A',10),('B',9),('C',8)])
    B, C = chain(B, C)
    A, C = chain(A, C)
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is C) and (C_m is A) and (B_s == None)
    err_str = '[B A->C] A.s=' + str_M(A_s) + \
              ', C.m=' + str_M(C_m) + \
              ', B.s=' + str_M(B_s)
    return output if output else err_str

def test_mm_ctrl():
    # checks if last slave is used
    A, B, C = chain(Telepaths([('A',10),('B',9),('C',8)]))
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is B) and (B_m is A) and (B_s is C) and (C_m is B)
    err_str = '[A->B->C] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m) + \
              ', B.s=' + str_M(B_s) + \
              ', C.m=' + str_M(C_m)
    return output if output else err_str

def test_T_ctrl_enslaved():
    A, B, C = Telepaths([('A',10),('B',9),('C',8)])
    A, B = chain(A, B)
    B, C = chain(B, C)
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is B) and (B_m is A) and (B_s == None) and (C_m is C)
    err_str = '[A->B C] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m) + \
              ', B.s=' + str_M(B_s) + \
              ', C.m=' + str_M(C_m)
    return output if output else err_str

def test_T_ctrl_cyclic():
    A, B, C, D, E = chain(Telepaths([('A',10),('B',9),('C',8),('D',7),('E',6)]))
    A.mind_control(C)
    A_s, B_s, C_s, D_s = get_s(A, B, C, D)
    B_m, C_m, D_m, E_m = get_m(B, C, D, E)
    output = (A_s is B) and (B_s is C) and (C_s is D) and (D_s is E) and \
             (B_m is A) and (C_m is B) and (D_m is C) and (E_m is D)
    err_str = '[A->B->C->D->E] A.s=' + str_M(A_s) + \
              ', B.s=' + str_M(B_s) + \
              ', C.s=' + str_M(C_s) + \
              ', D.s=' + str_M(D_s) + \
              ', B.m=' + str_M(B_m) + \
              ', C.m=' + str_M(C_m) + \
              ', D.m=' + str_M(D_m) + \
              ', E.m=' + str_M(E_m)
    return output if output else err_str

def test_T_ctrl_tail_non_T():
    A, B = Telepaths([('A',10),('B',9)])
    C = Mutant('C')
    chain([A, C, B])
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is C) and (C_m is A) and (B_m is B)
    err_str = '[B A->C] A.s=' + str_M(A_s) + \
              ', C.m=' + str_M(C_m) + \
              ', B.m=' + str_M(B_m)
    return output if output else err_str
    


def test_T_rel_single():
    # need to check if test_T_ctrl_T passes
    A, B = Telepaths([('A',10),('B',9)])
    chain(A, B)
    A.release()
    A_s, B_m = A.get_slave(), B.get_master()
    output = (A_s == None) and (B_m is B)
    err_str = '[A;B] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m)
    return output if output else err_str
    

def test_T_rel_chosen():
    A, B, C, D = chain(Telepaths([('A',10),('B',9),('C',8),('D',7)]))
    A.release(C)
    A_s, B_s, C_s = get_s(A, B, C)
    B_m, C_m, D_m = get_m(B, C, D)
    output = (A_s is B) and (B_s == None) and (C_s == None) and \
             (B_m is A) and (C_m is C) and (D_m is D) 
    err_str = '[A->B C D] A.s=' + str_M(A_s) + \
              ', B.s=' + str_M(B_s) + \
              ', C.s=' + str_M(C_s) + \
              ', B.m=' + str_M(B_m) + \
              ', C.m=' + str_M(C_m) + \
              ', D.m=' + str_M(D_m)
    return output if output else err_str
     

def test_T_rel_all():
    A, B, C= chain(Telepaths([('A',10),('B',9),('C',8)]))
    A.release()
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s == None) and (B_s == None) and \
             (B_m is B) and (C_m is C)
    err_str = '[A B C] A.s=' + str_M(A_s) + \
              ', B.s=' + str_M(B_s) + \
              ', B.m=' + str_M(B_m) + \
              ', C.m=' + str_M(C_m)
    return output if output else err_str

def test_T_rel_enslaved():
    A, B, C= chain(Telepaths([('A',10),('B',9),('C',8)]))
    B.release()
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is B) and (B_s is C) and \
             (B_m is A) and (C_m is B)
    err_str = '[A->B->C] A.s=' + str_M(A_s) + \
              ', B.s=' + str_M(B_s) + \
              ', B.m=' + str_M(B_m) + \
              ', C.m=' + str_M(C_m)
    return output if output else err_str

def test_T_rel_non_s():
    A, B = chain(Telepaths([('A',10),('B',9)]))
    C = Mutant('C')
    A.release(C)
    A_s, B_s = get_s(A, B)
    B_m, C_m = get_m(B, C)
    output = (A_s is B) and (B_m is A) and (B_s == None) and (C_m is C)
    err_str = '[A->B C] A.s=' + str_M(A_s) + \
              ', B.m=' + str_M(B_m) + \
              ', B.s=' + str_M(B_s) + \
              ', C.m=' + str_M(C_m)
    return output if output else err_str

def test_T_rel_no_s():
    A = Telepath('A',1)
    A.release()
    A_s, A_m = A.get_slave(), A.get_master()
    output = (A_s == None) and (A_m is A)
    err_str = '[A] A.s = ' + str_M(A_s) + \
              ', A.m=' + str_M(A_m)
    return output if output else err_str
    

def test_all():
    test_names = ( # to preserve ordering
        'test_M_init_get_m',
        'test_T_init_get_s',
        'test_M_mm_init',
        'test_T_ctrl_M',
        'test_T_ctrl_T',
        'test_T_ctrl_mm',
        'test_T_ctrl_slave',
        'test_mm_ctrl',
        'test_T_ctrl_enslaved',
        'test_T_ctrl_cyclic',
        'test_T_ctrl_tail_non_T',
        'test_T_rel_single',
        'test_T_rel_chosen',
        'test_T_rel_all',
        'test_T_rel_enslaved',
        'test_T_rel_non_s',
        'test_T_rel_no_s'
        )
    tests = {
        'test_M_init_get_m' : test_M_init_get_m,
        'test_T_init_get_s' : test_T_init_get_s,
        'test_M_mm_init' : test_M_mm_init,
        'test_T_ctrl_M' : test_T_ctrl_M,
        'test_T_ctrl_T' : test_T_ctrl_T,
        'test_T_ctrl_mm' : test_T_ctrl_mm,
        'test_T_ctrl_slave' : test_T_ctrl_slave,
        'test_mm_ctrl' : test_mm_ctrl,
        'test_T_ctrl_enslaved' : test_T_ctrl_enslaved,
        'test_T_ctrl_cyclic' : test_T_ctrl_cyclic,
        'test_T_ctrl_tail_non_T' : test_T_ctrl_tail_non_T,
        'test_T_rel_single' : test_T_rel_single,
        'test_T_rel_chosen' : test_T_rel_chosen,
        'test_T_rel_all' : test_T_rel_all,
        'test_T_rel_enslaved' : test_T_rel_enslaved,
        'test_T_rel_non_s' : test_T_rel_non_s,
        'test_T_rel_no_s' : test_T_rel_no_s
        }
    for t in test_names:
        print(t+ ': ' + str(tests[t]()))
        
test_all()

print("\nTesting Q3")

logan = Mutant("Wolverine")
charles = Telepath("Prof. X", 10)
jean = Telepath("Phoenix", 9)
psylocke = Telepath("Psylocke", 8)
emma = Telepath("Frost", 7)

print("=== psylocke controls logan ===")
psylocke.mind_control(logan)
print("[P -> L]")
print("logan.get_master().get_name():" + logan.get_master().get_name())
print("psylocke.get_slave().get_name():" + psylocke.get_slave().get_name())

print("\n=== jean steals logan from psylocke ===")
jean.mind_control(logan)
print("logan.get_master().get_name():" + logan.get_master().get_name())
print("jean.get_slave().get_name():" + jean.get_slave().get_name())
print("psylocke.get_slave():" + str(psylocke.get_slave()))
print("[J -> L]")

print("\n=== charles controls jean ===")
charles.mind_control(jean)
print("logan.get_master().get_name():" + logan.get_master().get_name())
print("jean.get_master().get_name():" + jean.get_master().get_name())
print("charles.get_slave().get_name():" + charles.get_slave().get_name())
print("[C -> J -> L]")

print("\n=== psylocke fails to steal jean ===")
psylocke.mind_control(jean)
print("jean.get_master().get_name():" + jean.get_master().get_name())
print("[C -> J -> L]")

print("\n=== psylocke fails to control charles ===")
psylocke.mind_control(charles)
print("charles.get_master().get_name():" + charles.get_master().get_name())
print("[C -> J -> L]")

print("\n=== charles release logan ===")
charles.release(logan)
print("charles.get_slave().get_name():" + charles.get_slave().get_name())
print("jean.get_slave():" + str(jean.get_slave()))
print("logan.get_master().get_name():" + logan.get_master().get_name())
print("[C -> J]")

print("\n=== psylocke controls emma ===")
psylocke.mind_control(emma)
print("emma.get_master().get_name():" + emma.get_master().get_name())

print("\n=== charles controls chains merge ===")
charles.mind_control(psylocke)
print("emma.get_mastermind().get_name():" + emma.get_mastermind().get_name())
print("psylocke.get_mastermind().get_name():" + psylocke.get_mastermind().get_name())
print("jean.get_mastermind().get_name():" + jean.get_mastermind().get_name())
print("charles.get_mastermind().get_name():" + charles.get_mastermind().get_name())
print("[C -> J -> P -> E]")

print("\n=== jean cannot release ===")
jean.release(psylocke)
print("psylocke.get_master().get_name():" + psylocke.get_master().get_name())
print("[C -> J -> P -> E]")

print("\n=== emma cannot act ===")
emma.mind_control(logan)
print("logan.get_master().get_name():" + logan.get_master().get_name())
print("[C -> J -> P -> E]")

print("\n=== failed cyclic control attempt ===")
charles.mind_control(jean)
print("emma.get_slave():" + str(emma.get_slave()))
print("[C -> J -> P -> E]")

print("\n=== release all ===")
charles.release()
print("charles.get_master().get_name():" + charles.get_master().get_name())
print("jean.get_master().get_name():" + jean.get_master().get_name())
print("emma.get_master().get_name():" + emma.get_master().get_name())
print("psylocke.get_master().get_name():" + psylocke.get_master().get_name())
print("logan.get_master().get_name():" + logan.get_master().get_name())

##################
# GRADING SCHEME #
##################

"""
==== Q1 ====
swap , rotate
[4/5] only “” fails
[3/5] for minor error in correctness
[1/5] if obviously wrong, but passes at least a couple of test cases

==== Q2 ====

average
[2/4] if passed all given test cases, but fail evaluation cases.

convert
[1/3] if answer is wrong but did something like sum/len somewhere
[0/3] if none of the values match, even if all keys are found.

trade
[1/3] if time-dependency violated, i.e. max/min
    - trade('sgd-rmb.csv',1000) == 1005.8.. not  1030..
[2/3] if result cannot fall below ‘amt'
[2/3] if result can fall below input amt
    - ie. trade('sgd-rmb2.csv',1000) == 1002.798.. not 1000

==== Q3 ====

Overall
    = [-2 Max] Costs if grader has to fix stuff that has not been penalized
         = [-0.5 Max] Syntax error: omitted self in function argument
         = [-0.5 Max] Syntax error: omitted self while trying to call object’s own function
         = [-0.5 each] Minor logical errors (that have to be fixed) 
    = Round up grade

[2.5] Mutant
    = [0.5] Existence
         = Correct name.
         = Inherits from object class
         = has at least the three required function stubs with correct arguments
    = [0.5] Init and get_name
         = Init takes in correct args
         = get_name works correctly.
    = [0.5] get_master
         = Returns either a Mutant, Telepath or None.
         = Returns correct item based on chosen state.
    = [1] get_mastermind
         = [0.5] Returns self when just initialized.
         = [0.5] Correct behavior

[7.5 Max; 0.5 leeway] Telepath
    = [0.5] Existence
         = Correct name.
         = Inherits from Mutant class
         = has at least the three required function stubs with correct arguments
    = [0.5] Init and get_slave
         = Init takes in correct args
         = calls super()
    = [4; 0.5 each] mind_control
         = Correctly control individual non-telepath
         = Correctly control individual telepath
            = Need to compare strength (< !=)
         = Correctly control head of chain
            = Whole chain should remain intact
         = Correctly control slave (i.e. steal)
            = Should break into two chains.
            = Need to compare strength (< !=)
         = Mastermind uses last body
         = No action if enslaved
         = No cyclic control
         = No action if last controlled is non-telepath
    = [3; 0.5 each] release
         = Correct behavior when there is a single slave
         = Correct behavior for targeted release
         = Correct behavior for chain release
         = No action if enslaved
         = No action if illegal target
            = Target need to be mind-controlled by self
            = Target cannot be self. 
         = No action if no slave
"""

