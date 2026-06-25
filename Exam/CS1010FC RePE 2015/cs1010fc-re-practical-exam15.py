#######################################
#   CS1010FC AY2014/2015 Semester 2   #
#   Solutions for Re-Practical Exam   #
#######################################

###############################
# Q1 - Number Generator Mania #
###############################

# [ Part A ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#       qualification: must access generator at least once and/or
#                      use parameter n with either recursion/iteration
#   5 marks if generally correct, but:
#       -0.5 marks for not handling n=0 case (no reason not to)
#       -0.5 marks for handling only numbers or only NumGen (no reason to)
#       -1 mark for not returning a list
#       -1 mark for not calling get() exactly n times
#       -2 marks for breaking abstraction (accessing .num on generator)

class NumGen:
    def __init__(self):
        self.num  = 0
        
    def get(self):
        self.num += 1
        return self.num

def mass_get(generator, n):
    result = []
    for i in range(n):
        result.append(generator.get())
    return result

a = NumGen()
print("mass_get(a,10)",mass_get(a,10))
print("mass_get(a,10)",mass_get(a,10))

#Extra evaluation tests

class RandomGen:
    def __init__(self, seed):
        self.seed = seed
    def get(self):
        self.seed = (1140671485 * self.seed + 12820163) & 0xFFFFFF
        return self.seed & 0xFFFF

class StringGen:
    def __init__(self, alpha):
        self.alpha = alpha
        self.counters = [0]
    def get(self):
        c = self.counters
        result = "".join(map(lambda i: self.alpha[i], c))
        i = len(c)
        while i > 0:
            i -= 1
            c[i] += 1
            if c[i] < len(self.alpha): break
            c[i] = 0
        else:
            c.append(0)
        return result

rg = RandomGen(124)
sg = StringGen("xyz")
print("mass_get(rg,0)",mass_get(rg,0))
print("mass_get(rg,1)",mass_get(rg,1))
print("mass_get(rg,5)",mass_get(rg,5))
print("mass_get(rg,11)",mass_get(rg,11))
print("mass_get(sg,15)",mass_get(sg,15))


# [ Part B ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#       qualification: must recognize that a new generator class is required
#                      and demonstrate sensible filtering logic
#   5 marks if a new generator with a get() method is returned, but:
#       -0.5 marks for handling only numbers or only NumGen (no reason to)
#       -1 mark for minor bugs in filtering logic
#       -2 marks for breaking abstraction (accessing .num on generator)
#                or assuming that generator works in a certain way

def gfilter(generator, f):
    class FilterGen:
        def __init__(self, generator, f):
            self.generator = generator
            self.f = f

        def get(self):
            num = self.generator.get()
            while not self.f(num):
                num = self.generator.get()
            return num
    return FilterGen(generator, f)

a = NumGen()
print("a.get()",a.get())
print("a.get()",a.get())
b = gfilter(a, lambda x: x%2==0)
print("b.get()",b.get())
print("b.get()",b.get())

#Extra evaluation tests

rg = RandomGen(4589)
frg = gfilter(rg, lambda x: (x // 100) % 100 == 55)
print("frg.get()",frg.get())
print("frg.get()",frg.get())
ffrg = gfilter(frg, lambda x: x % 10 == 3)
print("ffrg.get()",ffrg.get())
print("ffrg.get()",ffrg.get())
sg = StringGen("JFK")
fsg = gfilter(sg, lambda x: len(x) > 2 and x[-1] == 'F')
print("fsg.get()",fsg.get())
print("fsg.get()",fsg.get())
print("fsg.get()",fsg.get())


########################
# Q2 - Online Shopping #
########################

# Helper function
import csv
def read_csv(filename):
    """
    Reads a csv file and returns a list of list
    containing rows in the csv file and its entries.
    """
    with open(filename, 'r') as f:
        lines = tuple(f)[1:] # remove header
    entries = map(lambda x: x[:-1].split(','), lines) # split line 
    return list(entries)

# [ Part A ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#   5 marks if generally correct, but:
#       -1 mark for removing first data row (not reflected in tests)
#       -1 mark for only ever returning one category or code for handling
#               more than one category is broken (not reflected in tests)
#       -2 for comparing percentages as strings instead of numbers

def most_pop_categories(year, age_group, filename):
    # Two pass approach
    data = read_csv(filename)
    max_percent = 0
    for y,age,pop,cat,percent in data:
        if age_group == age and year == int(y):
            if int(percent) > max_percent:
            	max_percent = int(percent)
    result = []
    for y,age,pop,cat,percent in data:
    	if age_group == age and year == int(y) and int(percent) == max_percent:
    		result.append(cat)
    return result

def most_pop_categories(year, age_group, filename):
    # Single pass approach
    data = read_csv(filename)
    max_percent = 0
    result = []
    for y,age,pop,cat,percent in data:
        if age_group == age and year == int(y):
            if int(percent) > max_percent:
                max_percent = int(percent)
                result = [cat]
            elif int(percent) == max_percent:
                result.append(cat)
    return result

print("===============")
print("Testing Q2A")
print("most_pop_categories(2008, '15-24 YEARS', 'shopping.csv'):", most_pop_categories(2008, '15-24 YEARS', 'shopping.csv'))
print("most_pop_categories(2009, '25-34 YEARS', 'shopping.csv'):", most_pop_categories(2009, '25-34 YEARS', 'shopping.csv'))
print("most_pop_categories(2010, '35-49 YEARS', 'shopping.csv'):", most_pop_categories(2010, '35-49 YEARS', 'shopping.csv'))
print("most_pop_categories(2011, '50-59 YEARS', 'shopping.csv'):", most_pop_categories(2011, '50-59 YEARS', 'shopping.csv'))
print("most_pop_categories(2012, '60 YEARS & ABOVE', 'shopping.csv'):", most_pop_categories(2012, '60 YEARS & ABOVE', 'shopping.csv'))
print("most_pop_categories(2008, '25-34 YEARS', 'shopping.csv'):", most_pop_categories(2008, '25-34 YEARS', 'shopping.csv'))
print("most_pop_categories(2009, '35-49 YEARS', 'shopping.csv'):", most_pop_categories(2009, '35-49 YEARS', 'shopping.csv'))
print("most_pop_categories(2010, '50-59 YEARS', 'shopping.csv'):", most_pop_categories(2010, '50-59 YEARS', 'shopping.csv'))
print("most_pop_categories(2011, '60 YEARS & ABOVE', 'shopping.csv'):", most_pop_categories(2011, '60 YEARS & ABOVE', 'shopping.csv'))
print("most_pop_categories(2012, '15-24 YEARS', 'shopping.csv'):", most_pop_categories(2012, '15-24 YEARS', 'shopping.csv'))

# Extra evaluation tests
print("most_pop_categories(2013, '15-24 YEARS', 'shopping2.csv'):", most_pop_categories(2013, '15-24 YEARS', 'shopping2.csv'))
print("most_pop_categories(2013, '25-34 YEARS', 'shopping2.csv'):", most_pop_categories(2013, '25-34 YEARS', 'shopping2.csv'))
print("most_pop_categories(2013, '35-49 YEARS', 'shopping2.csv'):", most_pop_categories(2013, '35-49 YEARS', 'shopping2.csv'))
print("most_pop_categories(2013, '50-59 YEARS', 'shopping2.csv'):", most_pop_categories(2013, '50-59 YEARS', 'shopping2.csv'))
print("most_pop_categories(2013, '60 YEARS & ABOVE', 'shopping2.csv'):", most_pop_categories(2013, '60 YEARS & ABOVE', 'shopping2.csv'))
print("most_pop_categories(2014, '15-24 YEARS', 'shopping2.csv'):", most_pop_categories(2014, '15-24 YEARS', 'shopping2.csv'))
print("most_pop_categories(2014, '25-34 YEARS', 'shopping2.csv'):", most_pop_categories(2014, '25-34 YEARS', 'shopping2.csv'))
print("most_pop_categories(2014, '35-49 YEARS', 'shopping2.csv'):", most_pop_categories(2014, '35-49 YEARS', 'shopping2.csv'))
print("most_pop_categories(2014, '50-59 YEARS', 'shopping2.csv'):", most_pop_categories(2014, '50-59 YEARS', 'shopping2.csv'))
print("most_pop_categories(2014, '60 YEARS & ABOVE', 'shopping2.csv'):", most_pop_categories(2014, '60 YEARS & ABOVE', 'shopping2.csv'))


# [ Part B ]

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#   5 marks if generally correct, but:
#       -1 mark for removing first data row
#       -1 mark for comparing percentages as strings instead of numbers
#       -1 mark for keeping some categories that are not increasing
#       -1 mark for not returning multiple categories as a list

def increasing_trend(age_group, filename):
    data = read_csv(filename)
    data.sort(key = lambda row: int(row[0]))
    cat_dict = {} # will store category: [last_percent, status]
    for y,age,pop,cat,percent in data:
        if age_group == age:
            if cat in cat_dict:
                cat_value = cat_dict[cat]
                if cat_value[1]:
                    if int(percent) > cat_value[0]:
                        cat_value[0] = int(percent)
                    else:
                        cat_value[1] = False
            else:
                cat_dict[cat] = [int(percent), True]
    result = []
    for cat in cat_dict.keys():
        if cat_dict[cat][1]:
            result.append(cat)
    return result


print("===============")
print("Testing Q2B")
print("increasing_trend('15-24 YEARS', 'shopping.csv'):", increasing_trend('15-24 YEARS', 'shopping.csv'))
print("increasing_trend('25-34 YEARS', 'shopping.csv'):", increasing_trend('25-34 YEARS', 'shopping.csv'))
print("increasing_trend('35-49 YEARS', 'shopping.csv'):", increasing_trend('35-49 YEARS', 'shopping.csv'))
print("increasing_trend('50-59 YEARS', 'shopping.csv'):", increasing_trend('50-59 YEARS', 'shopping.csv'))
print("increasing_trend('60 YEARS & ABOVE', 'shopping.csv'):", increasing_trend('60 YEARS & ABOVE', 'shopping.csv'))

# Extra evaluation tests
print("increasing_trend('15-24 YEARS', 'shopping2.csv'):", sorted(increasing_trend('15-24 YEARS', 'shopping2.csv')))
print("increasing_trend('25-34 YEARS', 'shopping2.csv'):", sorted(increasing_trend('25-34 YEARS', 'shopping2.csv')))
print("increasing_trend('35-49 YEARS', 'shopping2.csv'):", sorted(increasing_trend('35-49 YEARS', 'shopping2.csv')))
print("increasing_trend('50-59 YEARS', 'shopping2.csv'):", sorted(increasing_trend('50-59 YEARS', 'shopping2.csv')))
print("increasing_trend('60 YEARS & ABOVE', 'shopping2.csv'):", sorted(increasing_trend('60 YEARS & ABOVE', 'shopping2.csv')))


################################
# Q3 - Avengers: Age of Ultron #
################################

# GRADING SCHEME:
#   0 marks if fundamentally wrong or no attempt
#   1-2 marks for the right idea, but still significantly flawed or incomplete
#
#   +3 marks for correct AI base class
#       0.5 marks for get_name()
#       0.5 marks for get_health()
#           No marks if method can ever return < 0
#       1 mark for is_dead()
#
#   +5 marks for correct EvilAI class
#       2 marks for clone()
#           -1 mark if clone is not at full health
#           -1 mark if dead copy can still clone
#       2 marks for count_copies()
#           -1 mark if works only on select clones
#       0.5 marks for is_dead()
#       0.5 marks for attack(target)
#
#   +2 marks for correct SuperAI class
#       1 mark for attack(target)
#       1 mark for cripple(target)
#           -0.5 marks if EvilAI target can still clone
#
#   (-0.5 marks on attack methods that do not check if
#     attacker is alive or deduct wrong amount of health)

class AI:

    def __init__(self, name, health):
        self.name = name
        self.health = health

    def get_name(self):
        return self.name

    def get_health(self):
        return self.health

    def is_dead(self):
        return self.get_health() <= 0

    # Adding a damage method here makes it easier to manage attacks
    def damage(self, amount):
        self.health = max(self.health - amount, 0)


class EvilAI(AI):
    
    def __init__(self, name, health):
        super().__init__(name, health)
        self.full_health = health
        self.cloneable = True
        self.copies = [self]
    
    def clone(self):
        if not super().is_dead() and self.cloneable:
            clone = EvilAI(self.get_name(), self.full_health)
            clone.copies = self.copies
            self.copies.append(clone)
            return clone
        return None
    
    def count_copies(self):
        return len(self.copies)
    
    def is_dead(self):
        return len(self.copies) == 0

    def attack(self, target):
        if not super().is_dead():
            target.damage(1)
            
    def damage(self, amount, cripple = False):
        if cripple:
            self.cloneable = False
        was_alive = not super().is_dead()
        try:
            super().damage(amount)
        finally:
            if was_alive and super().is_dead():
                self.copies.remove(self)


class SuperAI(AI):

    def __init__(self, name, health):
        super().__init__(name, health)

    def attack(self, target):
        if not self.is_dead():
            target.damage(5)

    def cripple(self, target):
        if not self.is_dead():
            if isinstance(target, EvilAI):
                target.damage(1, cripple = True)
            else:
                target.damage(1)


print("===============")
print("Testing Q3")

jarvis = AI("Jarvis", 2)
ultron = EvilAI("Ultron", 10)
vision = SuperAI("Vision", 5)

ultron.attack(jarvis)
print("jarvis.get_health():", jarvis.get_health())
ultron.attack(jarvis)
print("jarvis.is_dead():", jarvis.is_dead())

u1 = ultron.clone()
u2 = ultron.clone()
u3 = ultron.clone()
print("ultron.count_copies():", ultron.count_copies())

vision.attack(u1)
vision.attack(u2)
vision.attack(u1)
print("u1.is_dead():", u1.is_dead())
print("ultron.count_copies():", ultron.count_copies())

ultron.attack(vision)
u1.attack(vision)
u2.attack(vision)
print("vision.get_health():", vision.get_health())

vision.attack(ultron)
vision.attack(ultron)
print("ultron.is_dead():", ultron.is_dead())

vision.cripple(u2)
u4 = u2.clone()
vision.attack(u2)
print("u2.get_health():", u2.get_health())
print("u3.count_copies():", u3.count_copies())


#Extra evaluation tests

make_bishop = lambda: AI("Bishop",7)
make_hal = lambda: EvilAI("HAL",11)
make_gort = lambda: SuperAI("Gort",13)
make_kitt = lambda: AI("KITT",3)
make_glados = lambda: EvilAI("GLaDOS",20)
make_data = lambda: SuperAI("Data",5)

def do_clone(ai, n):
    if n <= 0:
        return ai
    else:
        return do_clone(ai, n-1).clone()
    
def do_action(target, action):
    action(target)
    return target

print("make_bishop().get_name():", make_bishop().get_name())
print("make_bishop().get_health():", make_bishop().get_health())
print("make_bishop().is_dead():", make_bishop().is_dead())

print("make_hal().get_name():", make_hal().get_name())
print("make_hal().get_health():", make_hal().get_health())
print("make_hal().is_dead():", make_hal().is_dead())
print("make_hal().count_copies():", make_hal().count_copies())
print("do_action(make_data(), lambda t: make_hal().attack(t)).get_health():", do_action(make_data(), lambda t: make_hal().attack(t)).get_health())

print("isinstance(make_hal().clone(),EvilAI):", isinstance(make_hal().clone(),EvilAI))
print("make_hal().clone().get_name():", make_hal().clone().get_name())
print("make_hal().clone().get_health():", make_hal().clone().get_health())
print("make_hal().clone().is_dead():", make_hal().clone().is_dead())
print("make_hal().clone().count_copies():", make_hal().clone().count_copies())
print("do_action(make_glados(), lambda t: make_hal().clone().attack(t)).get_health():", do_action(make_glados(), lambda t: make_hal().clone().attack(t)).get_health())

print("do_clone(make_glados(),3).get_name():", do_clone(make_glados(),3).get_name())
print("do_clone(make_glados(),3).get_health():", do_clone(make_glados(),3).get_health())
print("do_clone(make_glados(),3).is_dead():", do_clone(make_glados(),3).is_dead())
print("do_clone(make_glados(),3).count_copies():", do_clone(make_glados(),3).count_copies())
print("do_action(make_kitt(), lambda t: do_clone(make_glados(),3).attack(t)).get_health():", do_action(make_kitt(), lambda t: do_clone(make_glados(),3).attack(t)).get_health())

print("make_gort().get_name():", make_gort().get_name())
print("make_gort().get_health():", make_gort().get_health())
print("make_gort().is_dead():", make_gort().is_dead())
print("do_action(make_data(), lambda t: make_gort().attack(t)).get_health():", do_action(make_data(), lambda t: make_gort().attack(t)).get_health())
print("do_action(make_glados(), lambda t: make_gort().attack(t)).get_health():", do_action(make_glados(), lambda t: make_gort().attack(t)).get_health())
print("do_action(make_bishop(), lambda t: make_gort().attack(t)).get_health():", do_action(make_bishop(), lambda t: make_gort().attack(t)).get_health())
print("do_action(make_data(), lambda t: make_gort().cripple(t)).get_health():", do_action(make_data(), lambda t: make_gort().cripple(t)).get_health())
print("do_action(make_glados(), lambda t: make_gort().cripple(t)).get_health():", do_action(make_glados(), lambda t: make_gort().cripple(t)).get_health())
print("do_action(make_bishop(), lambda t: make_gort().cripple(t)).get_health():", do_action(make_bishop(), lambda t: make_gort().cripple(t)).get_health())

def _test_attack_health():
    failures = []
    for attacker in (make_hal(),make_gort()):
        for target in (make_kitt(),make_glados(),make_data()):
            damage = 5 if type(attacker) is SuperAI else 1
            health = target.get_health()
            attacker.attack(target)
            assert target.get_health() < health, "attack fail"
            for i in range(health // damage):
                attacker.attack(target)
            if target.get_health() != 0:
                failures.append("health:" + attacker.__class__.__name__ + "->" + target.__class__.__name__) 
            if not target.is_dead():
                failures.append("dead:" + attacker.__class__.__name__ + "->" + target.__class__.__name__) 
    return failures if failures else "PASS"

def _test_cripple_health():
    failures = []
    attacker = make_gort()
    for target in (make_kitt(),make_glados(),make_data()):
        health = target.get_health()
        attacker.cripple(target)
        assert target.get_health() < health, "cripple fail"
        for i in range(health):
            attacker.cripple(target)
        if target.get_health() != 0:
            failures.append("health:" + attacker.__class__.__name__ + "->" + target.__class__.__name__) 
        if not target.is_dead():
            failures.append("dead:" + attacker.__class__.__name__ + "->" + target.__class__.__name__) 
    return failures if failures else "PASS"

def _test_zombie_attack():
    failures = []
    hero = make_glados()
    for target in (make_bishop(),make_hal(),make_gort()):
        health = target.get_health()
        a = EvilAI("Zomaye", 1)
        b = SuperAI("Zombie", 1)
        hero.attack(a)
        hero.attack(b)
        assert a.is_dead() and b.is_dead(), "undead"
        a.attack(target)
        b.attack(target)
        b.cripple(target)
        if target.get_health() != health:
            failures.append(target.__class__.__name__)
    return failures if failures else "PASS"

def _test_zombie_clone():
    data = make_data()
    zombie = EvilAI("Zombie", 5)
    data.attack(zombie)
    assert zombie.is_dead(), "undead"
    result = zombie.clone()
    if result is None:               
        try:
            return "PASS" if zombie.count_copies() == 0 else "FAIL: count_copies"
        except BaseException as e:
            return "FAIL: count_copies " + str(e)
    return "FAIL: " + str(type(result))

def _test_cripple_clone():
    data = make_data()
    hal = make_hal()
    data.cripple(hal)
    assert not hal.is_dead(), "dead"
    result = hal.clone()
    if result is None:
        try:
            return "PASS" if hal.count_copies() == 1 else "FAIL: count_copies"
        except BaseException as e:
            return "FAIL: count_copies " + str(e)
    return "FAIL: " + str(type(result))

def _test_clone_health():
    clones = []
    g0 = make_glados()
    g1 = g0.clone()
    full_health = g0.get_health()

    clones.append(g0.clone())
    clones.append(g1.clone())

    gort = make_gort()
    gort.attack(g0)
    gort.attack(g1)
    assert g0.get_health() == g1.get_health() == full_health - 5, "attack0"
    
    clones.append(g0.clone())
    clones.append(g1.clone())
    for i in range(len(clones)):
        clones.append(clones[i].clone())
    
    gort.attack(g1)
    assert g0.get_health() == full_health - 5, "attack1"
    assert g1.get_health() == full_health - 10, "attack2"
    
    for i in range(len(clones)):
        clones.append(clones[i].clone())
    for c in clones:
        if c.get_health() != full_health:
            return "FAIL"
    return "PASS"

def _test_evil_dead():
    gort = make_gort()    
    h = [make_hal()]
    h.append(h[0].clone())
    h.append(h[1].clone())
    h.append(h[0].clone())
    h.append(h[1].clone())
    h.append(h[2].clone())
    copies = len(h)
    for hal in h:
        if hal.count_copies() != copies:
            return "FAIL: start count"
        
    for target in h:
        for hal in h:
            if hal.count_copies() != copies:
                return "FAIL: mid count"
            if hal.is_dead():
                return "FAIL: dead too soon"        
        gort.attack(target)
        gort.attack(target)
        gort.attack(target)
        assert target.get_health() == 0, "attack"
        copies -= 1

    for hal in h:
        if hal.count_copies() != 0:
            return "FAIL: end count"
        if not hal.is_dead():
            return "FAIL: all dead"
    return "PASS"

def _test_evil_suicide():
    g0 = make_glados()
    g1 = g0.clone()
    g1.clone()
    g0.clone()
    
    for i in range(g0.get_health()):
        g1.attack(g0)
    if g0.get_health() > 0:
        return "FAIL: clone kill"
    if g0.count_copies() != 3:
        return "FAIL: clone kill copies"
    
    for i in range(g1.get_health()):
        g1.attack(g1)
    if g1.get_health() > 0:
        return "FAIL: self kill"
    if g1.count_copies() != 2:
        return "FAIL: self kill copies"
    return "PASS"

def _test_super_suicide():
    gort = make_gort()
    full_health = gort.get_health()
    gort.attack(gort)
    gort.cripple(gort)
    if gort.get_health() != full_health - 6:
        return "FAIL: self attack"
    gort.attack(gort)
    gort.attack(gort)
    if gort.get_health() != 0 or not gort.is_dead():
        return "FAIL: self kill"
    return "PASS"

print("_test_attack_health():", _test_attack_health())
print("_test_cripple_health():", _test_cripple_health())
print("_test_zombie_attack():", _test_zombie_attack())
print("_test_zombie_clone():", _test_zombie_clone())
print("_test_cripple_clone():", _test_cripple_clone())
print("_test_clone_health():", _test_clone_health())
print("_test_evil_dead():", _test_evil_dead())
print("_test_evil_suicide():", _test_evil_suicide())
print("_test_super_suicide():", _test_super_suicide())


'''
##################
# GRADING SCHEME #
##################
'''
