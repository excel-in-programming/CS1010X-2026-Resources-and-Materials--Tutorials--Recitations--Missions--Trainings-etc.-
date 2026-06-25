# Question 1
def dec_to_base(dec, base):
    pass

print('=' * 9, 'Question 1', '=' * 9)
print(dec_to_base(123, 5))
print(dec_to_base(443, 9))


# Question 2
def encode(S, base_lst):
    pass

print('=' * 9, 'Question 2', '=' * 9)
print(encode('hello', [5, 3, 7]))


# Question 3
def base_to_dec(num, base):
    pass

print('=' * 9, 'Question 3', '=' * 9)
print(base_to_dec(11010, 3))


# Question 4
def decode(S):
    pass

print('=' * 9, 'Question 4', '=' * 9)
print(decode('#5#404#3#10202#7#213#5#413#3#11010'))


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


# Question 5
def arrange(car_lst, commands):
    pass

print('=' * 9, 'Question 5', '=' * 9)
print(arrange([1, 4, 7, 9, 11, 15], ['P', 'Q', 'PQ', 'Q', 'P', 'P', 'Q', 'PQ', 'PQ']))


# Question 6
def check(car_lst_in, car_lst_out):
    pass

print('=' * 9, 'Question 6', '=' * 9)
print(check([1, 4, 7, 23, 45, 67], [67, 45, 23, 7, 4, 1]))
print(check([1, 2, 4, 6, 7, 9, 11, 15, 16], [4, 6, 16, 7, 15, 9, 11, 2, 1]))
print(check([1, 2, 4, 6, 7, 9, 11, 15, 16], [4, 7, 16, 6, 15, 9, 11, 2, 1]))


# Question 7
def ACB(lst):
    pass

print('=' * 9, 'Question 7', '=' * 9)
print(ACB([1, 2, 3, 4, 5, 6, 7, 8]))
print(ACB([1, 2, 3, 4, 7, 8, 9 ,5]))


# Question 8
def ACB(lst):
    pass

print('=' * 9, 'Question 8', '=' * 9)
print(ACB([1, 2, 3, 4, 5, 6, 7, 8]))
print(ACB([1, 2, 3, 4, 7, 8, 9 ,5]))
