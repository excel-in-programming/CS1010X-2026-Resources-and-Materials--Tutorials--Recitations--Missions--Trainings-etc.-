# A stack class which you can use when you implement your functions.
# If you use this class in your solutions, please copy and paste the code to Coursemology as well.
class stack(object):
    def __init__(self):
        self.lst = []
    def push(self, x): # push an element to the stack
        self.lst.append(x)
    def pop(self): # pop the top element in the stack
        return self.lst.pop(-1)
    def top(self): # get the top element in the stack
        return self.lst[-1]
    def size(self): # get the size of the stack
        return len(self.lst)
    def empty(self): # return True if the stack is empty, otherwise False
        return self.size() == 0


# Q1
from string import ascii_lowercase as lowercase

def generate_key(s):
    freq = list(map(lambda c: (c, s.count(c)), lowercase))
    ans = sorted(freq, key=lambda x: (-x[-1], x[0]))
    ans = map(lambda x: x[0], ans)
    return ''.join(ans)

print('=' * 9, 'Question 1', '=' * 9)
print(generate_key("the lazy fox jumps over a brown dog"))


# Q2
def encrypt(msg, s):
    keys = dict(map(lambda x: (chr(x[0] + ord('a')), x[1]), enumerate(generate_key(s))))
    ans = map(lambda x: keys.get(x, x), msg)
    return ''.join(ans)

print('=' * 9, 'Question 2', '=' * 9)
print(encrypt("##Hello World!!", "the lazy fox jumps over a brown dog"))


# Q3
def decrypt(msg, s):
    keys = dict(map(lambda x: (x[1], chr(x[0] + ord('a'))), enumerate(generate_key(s))))
    ans = map(lambda x: keys.get(x, x), msg)
    return ''.join(ans)

print('=' * 9, 'Question 3', '=' * 9)
print(decrypt("##Hbmms Wsvmr!!", "the lazy fox jumps over a brown dog"))


# Q4
def leader(A):
    stk = stack()
    ans = []
    for x in reversed(A):
        while not stk.empty() and stk.top() <= x:
            stk.pop()
        if stk.empty():
            ans.append(x)
        else:
            ans.append(stk.top())
        stk.push(x)
    return list(reversed(ans))

print('=' * 9, 'Question 4', '=' * 9)
print(leader([1, 2, 1, 3, 2, 4, 5, 7, 6]))


# Q5
def k_leader(A, k):
    stk = stack()
    ans = []
    A = list(reversed(A))
    for i in range(len(A)):
        if i < k:
            ans.append(A[i])
            continue
        x = A[i-k]
        while not stk.empty() and stk.top() <= x:
            stk.pop()
        stk.push(x)
        l, r  = 0, len(stk.lst)
        while l < r - 1:
            m = (l + r) // 2
            if stk.lst[m] <= A[i]:
                r = m
            else:
                l = m
        if stk.lst[l] <= A[i]:
            ans.append(A[i])
        else:
            ans.append(stk.lst[l])
    return list(reversed(ans))

print('=' * 9, 'Question 5', '=' * 9)
print(k_leader([1, 2, 1, 3, 2, 4, 5, 7, 6], 2))


# Q6
def minimum(A):
    x = A[len(A) // 2]
    return sum(map(lambda y: abs(x - y), A))

print('=' * 9, 'Question 6', '=' * 9)
print(minimum([1, 2, 3, 5, 6, 7]))


# Q7
def constrained_minimum(A, k):
    def cost(lst, x):
        return sum(map(lambda y: abs(x - y), lst))
    ans = float('inf')
    for a in range(-k, 11 + k):
        for b in range(-k, 11 + k):
            if abs(a - b) < k:
                continue
            for c in range(-k, 11 + k):
                if abs(b - c) < k:
                    continue
                c_cost = cost(A[0], a) + cost(A[1], b) + cost(A[2], c)
                ans = min(ans, c_cost)
    return ans

print('=' * 9, 'Question 7', '=' * 9)
print(constrained_minimum([[1, 2, 3, 5, 6, 7], [2, 2, 3, 3, 6, 7], [1, 1, 3, 5, 5]], 2))
print(constrained_minimum([[4], [5], [6]], 10))

# Q8
def constrained_minimum_adv(A, k):
    def cost(lst, x):
        return sum(map(lambda y: abs(x - y), lst))
    dp = [dict() for i in range(len(A))]
    for x in range(-k, 11 + k):
        dp[0][x] = cost(A[0], x)
    for i in range(1, len(A)):
        for x in range(-k, 11 + k):
            c_cost = cost(A[i], x)
            c_min = float('inf')
            for y in range(-k, 11 + k):
                if abs(x - y) < k:
                    continue
                c_min = min(c_min, dp[i - 1].get(y, float('inf')))
            dp[i][x] = c_min + c_cost
    return min(dp[len(A) - 1].values())

print('=' * 9, 'Question 8', '=' * 9)
print(constrained_minimum_adv([[1, 2, 3, 5, 6, 7], [2, 2, 3, 3, 6, 7], [1, 1, 3, 5, 5], [1, 2, 5, 8, 9]], 2))
print(constrained_minimum_adv([[4], [5], [6], [7]], 10))
