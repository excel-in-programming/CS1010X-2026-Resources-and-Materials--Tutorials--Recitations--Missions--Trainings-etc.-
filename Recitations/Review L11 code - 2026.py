# Review L11

################################################################
#
# Python tutor tab #1
#
################################################################
def foo(x):
    for i in x:
        print(i)

print("==== system map is an object/iterator =====")
x2 = map(lambda x:x*x, (1,2,3))
print("first call with foo(x2)")
foo(x2)
print("second call with foo(x2)")
foo(x2)
print("end of second call to foo(x2)")

x2 = map(lambda x:x*x, (1,2,3))
y = (1,4,9)
print(y == x2)
print(y is x2)

#########################################
print("")
print("=== using own map function ====")
def map(fn, seq):
    if seq == ():
        return ()
    else:
        return (fn(seq[0]),) + map(fn, seq[1:])

x2 = map(lambda x:x*x, (1,2,3))
print("first call with foo(x2)")
foo(x2)
print("second call with foo(x2)")
foo(x2)
print("end of second call to foo(x2)")

x2 = map(lambda x:x*x, (1,2,3))
y = (1,4,9)
print(y == x2)
print(y is x2)


###########################################
print("")
print("=== using range object - not an iterator ====")

def foo(x):
    for i in x:
        print(i)

x2 = range(0,5)
print("first call with foo(x)")
foo(x2)
print("second call with foo(x2)")
foo(x2)
print("end of second call to foo(x2)")

x2 = range(0,5) 
y = (0,1,2,3,4)
print(y == x2)
print(y is x2)

## can turn range to an iterator
ir = iter(x2)
print(next(ir))
print(next(ir))
print("ir in a for-loop")
for i in ir:
    print(i)
print("now ir is nothing")
for i in ir:
    print(i)
print("indeed ir is nothing")

