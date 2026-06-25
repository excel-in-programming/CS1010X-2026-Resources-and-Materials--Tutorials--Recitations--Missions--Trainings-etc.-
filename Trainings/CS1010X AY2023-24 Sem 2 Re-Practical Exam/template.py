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
def generate_key(s):
    pass

print('=' * 9, 'Question 1', '=' * 9)
print(generate_key("the lazy fox jumps over a brown dog"))


# Q2
def encrypt(msg, s):
    pass

print('=' * 9, 'Question 2', '=' * 9)
print(encrypt("##Hello World!!", "the lazy fox jumps over a brown dog"))


# Q3
def decrypt(msg, s):
    pass

print('=' * 9, 'Question 3', '=' * 9)
print(decrypt("##Hbmms Wsvmr!!", "the lazy fox jumps over a brown dog"))


# Q4
def leader(A):
    pass

print('=' * 9, 'Question 4', '=' * 9)
print(leader([1, 2, 1, 3, 2, 4, 5, 7, 6]))


# Q5
def k_leader(A, k):
    pass

print('=' * 9, 'Question 5', '=' * 9)
print(k_leader([1, 2, 1, 3, 2, 4, 5, 7, 6], 2))


# Q6
def minimum(A):
    pass

print('=' * 9, 'Question 6', '=' * 9)
print(minimum([1, 2, 3, 5, 6, 7]))


# Q7
def constrained_minimum(A, k):
    pass

print('=' * 9, 'Question 7', '=' * 9)
print(constrained_minimum([[1, 2, 3, 5, 6, 7], [2, 2, 3, 3, 6, 7], [1, 1, 3, 5, 5]], 2))
print(constrained_minimum([[4], [5], [6]], 10))


# Q8
def constrained_minimum_adv(A, k):
    pass

print('=' * 9, 'Question 8', '=' * 9)
print(constrained_minimum_adv([[1, 2, 3, 5, 6, 7], [2, 2, 3, 3, 6, 7], [1, 1, 3, 5, 5], [1, 2, 5, 8, 9]], 2))
print(constrained_minimum_adv([[4], [5], [6], [7]], 10))
