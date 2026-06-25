# Question 1
def dec_to_base(dec, base):
    lst = []
    while dec:
        lst.append(dec % base)
        dec //= base
    res = 0
    for x in lst[-1::-1]:
        res *= 10
        res += x
    return res

print('=' * 9, 'Question 1', '=' * 9)
print(dec_to_base(123, 5))
print(dec_to_base(443, 9))


# Question 2
def encode(S, base_lst):
    res = []
    idx = 0
    for c in S:
        res.append('#' + str(base_lst[idx]))
        res.append('#' + str(dec_to_base(ord(c), base_lst[idx])))
        idx += 1
        idx %= len(base_lst)
    return ''.join(res)

print('=' * 9, 'Question 2', '=' * 9)
print(encode('hello', [5, 3, 7]))


# Question 3
def base_to_dec(num, base):
    res = 0
    power = 1
    while num:
        x = num % 10
        num //= 10
        res += x * power
        power = power * base
    return res

print('=' * 9, 'Question 3', '=' * 9)
print(base_to_dec(11010, 3))


# Question 4
def decode(S):
    res = []
    lst = S.split('#')
    for i in range(1, len(lst), 2):
        res.append(base_to_dec(int(lst[i + 1]), int(lst[i])))
    return ''.join(map(lambda x: chr(x), res))

print('=' * 9, 'Question 4', '=' * 9)
print(decode('#5#404#3#10202#7#213#5#413#3#11010'))


# Question 5
class stack(object):
    def __init__(self):
        self.lst = []
    def pop(self):
        return self.lst.pop(-1)
    def push(self, x):
        self.lst.append(x)
    def top(self):
        return self.lst[-1]
    def length(self):
        return len(self.lst)
    def output(self):
        print(self.lst)

def arrange(car_lst, commands):
    res = []
    idx = 0
    stk = stack()
    for cmd in commands:
        if cmd == 'Q':
            res.append(car_lst[idx])
            idx += 1
        elif cmd == 'P':
            stk.push(car_lst[idx])
            idx += 1
        else:
            res.append(stk.pop())
    return list(reversed(res))

print('=' * 9, 'Question 5', '=' * 9)
print(arrange([1, 4, 7, 9, 11, 15], ['P', 'Q', 'PQ', 'Q', 'P', 'P', 'Q', 'PQ', 'PQ']))


# Question 6
def check(car_lst_in, car_lst_out):
    stk = stack()
    dic = dict()
    idx = 0
    for x in reversed(car_lst_out):
        dic[x] = False
        if x == car_lst_in[idx]:
            idx += 1
            continue
        if x > car_lst_in[idx]:
            while car_lst_in[idx] != x:
                if dic.get(car_lst_in[idx], True):
                    stk.push(car_lst_in[idx])
                idx += 1
        else:
            if x != stk.pop():
                return 'impossible'
    return 'possible'

print('=' * 9, 'Question 6', '=' * 9)
print(check([1, 4, 7, 23, 45, 67], [67, 45, 23, 7, 4, 1]))
print(check([1, 2, 4, 6, 7, 9, 11, 15, 16], [4, 6, 16, 7, 15, 9, 11, 2, 1]))
print(check([1, 2, 4, 6, 7, 9, 11, 15, 16], [4, 7, 16, 6, 15, 9, 11, 2, 1]))


# Question 7
def ACB_bf(lst):
    n = len(lst)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if lst[i] < lst[k] and lst[k] < lst[j]:
                    return True
    return False

print('=' * 9, 'Question 7', '=' * 9)
# print(ACB([1, 2, 3, 4, 5, 6, 7, 8]))
# print(ACB([1, 2, 3, 4, 7, 8, 9 ,5]))


# Question 8
def ACB(lst):
    n = len(lst)
    prefix = [0] * n
    prefix[0] = lst[0]
    for i in range(1, n):
        prefix[i] = min(prefix[i - 1], lst[i])
    st = stack()
    st.push(lst[-1])
    for i in range(n - 2, 0, -1):
        while st.length() > 0 and st.top() <= prefix[i]:
            st.pop()
        if st.length() > 0 and st.top() < lst[i]:
            return True        
        st.push(lst[i])
    return False


def ACB_n2(lst):
    n = len(lst)
    prefix = [0] * n
    prefix[0] = lst[0]
    for i in range(1, n):
        prefix[i] = min(prefix[i - 1], lst[i])
    for i in range(1, n):
        for j in range(i + 1, n):
            if lst[i] > lst[j] and lst[j] > prefix[i - 1]:
                return True
    return False


print('=' * 9, 'Question 8', '=' * 9)
# print(ACB([1, 2, 3, 4, 5, 6, 7, 8]))
# print(ACB([1, 2, 3, 4, 7, 8, 9 ,5]))
