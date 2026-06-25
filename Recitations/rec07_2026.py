#
# Q1
#
def  make_matrix ( seq ):
    mat = []
    for row in seq:
        mat.append ( list ( row ))
    return  mat

seq1 = ([1,2,3], [4,5,6], [7,8,9], [10, 11, 12])
seq2 = ((1,2,3), (4,5,6), (7,8,9), (10, 11, 12))
seq3 = ((1,2,3), (4,5,6), [7,8,9], [10, 11, 12])
seq4 = [[1,2,3], [4,5,6], [7,8,9], [10, 11, 12]]
m1 = make_matrix(seq1)
m2 = make_matrix(seq2)
m3 = make_matrix(seq3)
m4 = make_matrix(seq4)

#
def rows(m):
    return len(m)

def cols (m):
    return len(m[0])

# 
def get(m, x, y):
    return m[x][y]

def set(m, x, y, val):
    m[x][y] = val

def print_matrix (mat):
    for row in mat:
        print (row)   # can still improve

print_matrix(m1)

def transpose(m):
    transposed = []
    for i in range(cols(m)):
        column = []
        for j in range(rows(m)):
            column.append(m[j][i])
        transposed.append(column)
    m.clear()
    m.extend(transposed)

print("before transpose")
print_matrix(m1)
transpose(m1)
print("after transpose")
print_matrix(m1)

print("=========")


###########################################
# 
# testing map, and transpose using higher order function
#

def sumT(t, term, next):
    if t ==[]:
        return []
    else:
        return term(t) + sumT(next(t), term, next)

def map(f, t):   # as given in the lecture note (also it is a built-in function)
    if t==[]:
        return []
    else:
        return [f(t[0])] + map(f, t[1:])

# write map in terms of sumT
def map(f, t):
    return sumT( t, lambda t: [f(t[0])]  , lambda x: x[1:] )

print( "squaring", map( lambda x: x*x, [1,2,3,4,5] ))

# now give this
def  make_matrix ( seq ):
    mat = []
    for row in seq:
        mat.append ( list ( row ))
    return  mat

seq = [[1,2,3], [4,5,6], [7,8,9], [10, 11, 12]]
m = make_matrix(seq)

# write transpose  with sumT and map
def transpose(t):
    # fill in the blank here with sumT, and map
    result = sumT(  t ,lambda N: [map(lambda row: row[0], N)],
                            lambda N: map(lambda row: row[1:], N ) if len(N[0])>1 else []  )
    t.clear()
    t.extend(result)

print("before transpose - using sumT and map")
print_matrix(m)
transpose(m)
print("after transpose - using sumT and map")
print_matrix(m)
print("=========")

#########################################################
#
#  Q2
#
seq = [ [1,0,3],[4,0,0],[7,0,0],[0,0,0], [0,0,15] ]

def make_matrix (seq):
    data = []
    for i in range (len(seq)):
        for j in range (len(seq[0])):
            if seq[i][j] != 0:
                data.append([i,j, seq[i][j]])
    return [len(seq), len(seq[0]), data]

seq = [ [1,0,3],[4,0,0],[7,0,0],[0,0,0], [0,0,15] ]
m = make_matrix(seq)

print("========= Q2 ==========")
print(m)
print(" the above is our matrix ")

def rows(m):  
    return m[0]

def cols(m):  
    return m[1]

def get(m, x, y):
    for x1, y1, val in m[2]:
        if x==x1 and y==y1:
            return val
    return 0

# how about using filter, etc. higher order function
def get(m, x, y):
    return  (lambda lst:0 if lst==[] else lst[0][2])(list(filter(lambda s: s[0]==x and s[1]==y, m[2])))

print("Q2: testing get")
print( get(m, 1, 0 ) ) # ans 4
print( get(m, 4, 2 ) )  # ans 15
print( get(m, 1, 2 ) ) # ans 0
print(" =========== ")

# understand the various cases first...
# assume x and y are valid row and col number
def set(m, x, y, val):
    for record in m[2]:
        if x==record[0] and y==record[1]:
            if val==0:
                m[2].remove(record)  # case #1
            else:
                record[2] = val   # easy case #2
            return
    if val==0:
        return    # case #3
    m[2].append([x,y,val])  # case #4, assuming valid row number and column number


print("Q2: testing set")
set(m, 1, 0, 0 )        # 1 remove (1,0,4)
print(m)
set(m, 4, 2, 11 )       # 2 update with (4, 2, 11)
print(m)
set(m, 1, 2, 2 )        # 3 added (1, 2, 2)
print(m)
set(m, 1, 3, 0 )        # 4 no change
print(m)
print(" =========== ")

def print_matrix (m):
    result = []
    zeros = [0]*cols(m)
    for i in range(rows(m)):
        result.append(list(zeros))
    for x,y,val in m[2]:
        result[x][y] = val
    for row in result:
        print(row)

print( " printing of matrix in a naive way")
print_matrix(m)

def transpose(m):  
    m[0], m[1] = m[1], m[0]
    for record in m[2]:
        record[0],record[1] = record[1], record[0]

print("Q2: testing transpose")
print(" before transpose")
print(m)
transpose(m)       
print(" after transpose")
print(m)

print("=================")

print_matrix(m)
        
    


