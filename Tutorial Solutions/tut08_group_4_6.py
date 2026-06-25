def make_accumulator():
    total = [0]
    def accumulator(n):
        total[0] += n
        return total[0]
    return accumulator

# A = make_accumulator()
# print(A(10))
# print(A(10))
# B = make_accumulator()
# print(B(30))
# print(B(-10))


# print("00".join(['a', 'bxyz', 'c']))
