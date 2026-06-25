# distribute papers - sorting of human on the spot
# talking more than coding directly
#https://www.toptal.com/developers/sorting-algorithms
#https://visualgo.net/bn/sorting

# python tutor
a=[1,[2],3]
b = [a]*3 # [a] + [a] + [a]
b[0][1] = "z"
print (b)
print (a)

x=[1,[2],3]
y = x*3   # not the same as y = [x]*3, this is y = x + x + x
#y[0][1] = "z"
print(y)
print(x)
x[1][0] = 99
print(y)
print(x)

# what is:
w = (x)*3
z = [x] + (x) + [x]*2
print(z)
#zz = [x] + (x,) + [x]*2

########################
#
# Q1
#

many_things = [1, 'a', ('I', 'can ', 'have ', 'tuples ', 'in ', 'lists ')]
print ( many_things )

numbers = [2, 3, 4]
print ( numbers )

concatenated = many_things + numbers
print ( concatenated )

appended = many_things.append ( numbers )
print ( appended )
print ( many_things )

extended = many_things.extend ( numbers )
print ( extended )
print ( many_things )

many_things [0] = 7
print ( many_things )

can_be_indexed = concatenated [2]
print ( can_be_indexed )

can_be_indexed_multiple_times = concatenated [2][1]
print ( can_be_indexed_multiple_times )

a_shallow_copy = concatenated [:]
print ( a_shallow_copy )
print ( a_shallow_copy == concatenated )
print ( a_shallow_copy is concatenated )

woops = a_shallow_copy [2]
print ( woops )
print ( woops is can_be_indexed )

singleton = ['blah ']
print ( singleton )

##############################################################
#
# Q2 time O(n^2) space O(1)
#
print("Bubble sort - version 1")
#
def bubble(lst):
    if len(lst) < 2:
        return
    while True:
        changed = False
        for i in range(len(lst)-1):
            if lst[i] > lst[i+1]:
                lst[i], lst[i+1] = lst[i+1], lst[i]
                changed = True
        if not changed:
            break

print("inefficiency")
a = [4,1,7,3,8,2]
print(a)
bubble(a)
print(a)
print("=== done ===")

#################################################################
#
# Q2  time O(n^2), space O(1)
#
print("Bubble sort - verion 2")

def bubble(lst):
    for j in range(len(lst) - 1):
        for i in range(len(lst) - j - 1):
            #print(j, i, lst)
            if lst[i] > lst[i+1]:
                lst[i],lst[i+1] = lst[i+1], lst[i]

a = [4,1,7,3,8,2]
print(a)
bubble(a)
print(a)
##b = (4,1,7,3,8,2)
##print(b)
##bubble(b)
##print(b)

#################################################################
#
# Q2  time O(n^2), space O(1)
#
print("Bubble sort - verion 3")
# can't be swee-swee for all, can be half-way....
def bubble(lst):
    last_change = len(lst) - 1
    for j in range(len(lst) - 1):
        if j >= last_change:
            break
        new_j = last_change
        for i in range(new_j):
            print(j, i, lst)
            if lst[i] > lst[i+1]:
                lst[i],lst[i+1] = lst[i+1], lst[i]
                last_change = i
                print("last_change:", last_change)

#a = [4,1,3,2,7,8]
a = [2,1,7,4,3,8]
bubble(a)
print(a)

#################################################################
#
# Q2  time O(n^2), space O(1)
# though of the same time and space complexity, it is particularly fast for
# some scenario - e.g. for nearly sorted case
# other cases: see https://www.toptal.com/developers/sorting-algorithms
# different cases: random, nearly sorted, reversed, few unique
#
print("Bubble sort - verion 4 (same as version 3 in spirit")
# can't be swee-swee for all, can be half-way....
def bubble(lst):
    last_change = len(lst) - 1
    while last_change != 0:
        new_j = last_change
        last_change = 0
        for i in range(new_j):
            if lst[i] > lst[i+1]:
                lst[i],lst[i+1] = lst[i+1], lst[i]
                last_change = i
            print(i, lst)
        print("last_change:", last_change)

#a = [4,1,3,2,7,8]
a = [2,1,7,4,8,3]
print("ver4:", a)
bubble(a)
print(a)

# is buble sort stable? Yes, as long as we don't swap when equal in value

##################################################
#
# Q3 time O(n^2), space O(1)
#
# Lecture note has a version using Not in-place
#
print(" ==== Q3 Selection sort as given in lecture =====")
def selection_sort(a):
    sorted = []
    unsorted = a.copy()
    while unsorted:
        smallest = unsorted[0]
        for element in unsorted[1:]:
            if element < smallest:
                smallest = element
        unsorted.remove(smallest)
        sorted.append(smallest)
    return sorted

a = [10,2,5,12,6,7,8]
sorted_a = selection_sort(a)
print(sorted_a)

print("no free lunch for in-place -- not stable") 
print(" ==== Q3 Selection sort (in place) =====")
def selection(lst):
    for i in range(len(lst) - 1):
        for j in range(i+1, len(lst)):
            print(i, j, lst)
            if lst[i] > lst[j]:
                lst[i], lst[j] = lst[j], lst[i]

a = [10,2,5,12,6,7,8]
print(a)
selection(a)
print(a)



# question a: stable? No.
# question b: can make it stable? Not this one
# question c: give an example why it is not stable.

# demo on not stable
a = [5, 3, 3, 2, 4]
print(a)
selection(a)
print(a)


###################################
#
# Q4: using the system sort
#
# demo that tuple does not work. Use first students, then students_2, then students_3
#
students_3 = (
    ['jane ', 'B', 10],
    ['ben ', 'C', 8],
    ['tiffany ', 'A', 15],
    ['simon ', 'A', 21],
    ['john ', 'A', 15],
    ['jimmy ', 'F', 1],
    ['charles ', 'C', 9],
    ['freddy ', 'D', 4],
    ['dave ', 'B', 12] )

students_2 = [
    ['jane ', 'B', 10],
    ['ben ', 'C', 8],
    ['tiffany ', 'A', 15],
    ['simon ', 'A', 21],
    ['john ', 'A', 15],
    ['jimmy ', 'F', 1],
    ['charles ', 'C', 9],
    ['freddy ', 'D', 4],
    ['dave ', 'B', 12] ]

students = [
    ('jane', 'B', 10),
    ('ben', 'C', 8),
    ('tiffany', 'A', 15),
    ('simon', 'A', 21),
    ('john', 'A', 15),
    ('jimmy', 'F', 1),
    ('charles', 'C', 9),
    ('freddy', 'D', 4),
    ('dave', 'B', 12) ]

# a

students.sort(key=lambda x:x[0], reverse=True)
print(students)

# b
# wrong
print("")
print("wrong")
students.sort(key=lambda x:x[1])  # sort the grade
students.sort(key=lambda x:x[0])  # sort the grade, then the name
print(students)

# correct
print("")
print("correct")
students.sort(key=lambda x:x[0])  # sort the name
students.sort(key=lambda x:x[1])  # sort the grade, then the name
print(students)

students = [
    ('jane', 'B', 10),
    ('ben', 'C', 8),
    ('tiffany', 'A', 15),
    ('simon', 'A', 21),
    ('john', 'A', 15),
    ('jimmy', 'F', 1),
    ('charles', 'C', 9),
    ('freddy', 'D', 4),
    ('dave', 'B', 12) ]

print("sorting with a key-pair")
students.sort(key=lambda x: (x[1], x[0]) )
print("testing correct:", students)

print("====================")

# c
s = filter(lambda x: len(x[0])<6, students)
st = tuple(map(lambda x: x[0], s))
print("q4, (c)", st)

print("q4, (c)", tuple(map(lambda x: x[0], filter(lambda x: len(x[0])<6, students))))

u = map(lambda x: x[0], students)
v = tuple(filter(lambda x: len(x) < 6, u))
print("q4, (c)", v)
print("q4, (c)", tuple(filter(lambda x: len(x)<6, map(lambda x: x[0], students))))


# d
students = [
    ('jane', 'B', 10),
    ('ben', 'C', 8),
    ('tiffany', 'A', 15),
    ('simon', 'A', 21),
    ('john', 'A', 15),
    ('jimmy', 'F', 1),
    ('charles', 'C', 9),
    ('freddy', 'D', 4),
    ('dave', 'B', 12) ]


# not recursive call, but must sort for sure
def count(students):
    grades = list(map(lambda x:x[1], students))
    grades.sort(key=lambda x: x)
    cur_g = grades[0]
    count = 0
    ans = ()
    for g in grades:
        if g == cur_g:
            count += 1
        else:
            ans += ((cur_g, count),)
            count = 1
            cur_g = g
    ans += ((cur_g, count),)
    return ans

print ("q4, count (iterative, with sorting), d:", count(students))

# recursive call
def count(students):
    grades = list(map(lambda x:x[1], students))
    #grades.sort()
    def count_freq(grades):
        if grades == ():
            return ()
        else:
            first = grades[0]
            count = len(tuple(filter(lambda x: x==first, grades)))
            rest = tuple(filter(lambda x: x!= first, grades))
            return ((first, count),) + count_freq(rest)
    return count_freq(grades)

print("q4, count (recursive without sorting), d:", count(students))
# interesting time complexity....O( k n ) cp to with sorting O(n log n)
# where k is the number of grades

# recursive call, don't need to sort
def count(lst):
    if lst == []:
        return ()
    else:
        num = len(list(filter(lambda x: x[1]==lst[0][1], lst)))
        return ((lst[0][1], num),) + count(list(filter(lambda x: x[1]!=lst[0][1],lst)))

print("q4, count (short and sweet, recursive), d:", count(students))

