# Python Tutor Tab 1

##################################### Tuple
print("========= tuple =========")
t = ("1", "2", "3", "4", "5")
print("tuple", id(t))
for i in t:
    print (i)
t = ("1", "2", "3", "4", "5", "6")
print("tuple", id(t))

#################################### List
print("========= list =========")
lst = [1, 2, 3, 4, 5]
print("list", id(lst))
for i in lst:
    print(i)
lst.append(6)
print("list", id(lst))

#################################### Set
print("========= set =========")
# set is unordered as shown here.

s = { "a", "ab", "ac", "d"}  
print("set", id(s))
for i in s:
    print("set", i)
s.add("dd")
print("set after adding dd", id(s))
for i in s:
    print("set", i)

#################################### dict
print("========= dict =========")
print("dict is like array with index not necessary number")
dic = {44:"1", 11: "2", 299: "3", 3:"4" }
print("dic", id(dic))
for i in dic:           # just the key - same as dic.keys()
    print("dic", i)
print("value")
for i in dic.values():
    print("value", i)
#
dic[88] = "8"
#
print("dic after adding")
print(id(dic))
for i in dic:           # just the key - same as dic.keys()
    print("dic", i)
print("value")
for i in dic.values():
    print("value", i)

print( dic.pop(299) )
print("dic after pop", id(dic))
for i in dic:           # just the key - same as dic.keys()
    print("dic", i)
print("value")
for i in dic.values():
    print("value", i)



##################### BELOW NOT USED =====================
#
#
### since 3.6, dic is an ordered collection
# s = {"apple", "banana", "cherry"}
##


##people = {3: "Jim", 2: "Jack", 4: "Jane", 1: "Jill"}
##sorted_people = sorted(people.items(), key=lambda item: item[1])
##sorted_people_dict = {}
##for key, value in sorted_people:
##    sorted_people_dict[key] = value
##print(sorted_people_dict)
##



