

#############
# Solutions #
#############

# Q1
def accumulate(op, init, seq):
    if not seq:
        return init
    else:
        return op(seq[0], accumulate(op, init, seq[1:]))

def accumulate_n(op, init, sequences):
    if (not sequences) or (not sequences[0]):
        return list()
    else:
        return list(accumulate(op, init, list(map(lambda seq: seq[0], sequences)))) \
            + accumulate_n(op, init, list(map(lambda seq: seq[1:], sequences)))

s = [[1,2,3],[4,5,6],[7,8,9],[10,11,12]]

# # Q2b
# print(accumulate_n(lambda x,y: x+y, 0, list(zip(*s))))

# Q3
def str_to_rep(s):
    return list(map(list, s.split()))

# print(str_to_rep('i like pie'))

# # Count all the letters in each word
# print(accumulate(lambda x, y: len(x) + y, 0, str_to_rep('i like pie')))

# Q3a
def count_sentence(s):
    words = 0
    letters = 0
    for word in s:
        words += 1
        for char in word:
            letters += 1
        letters += 1 # space after word
    return [words, letters-1] # -1 to remove space after last word

# Q3b
def letter_count(s):
    pairs = []
    for word in s:
        for letter in word:
            flag = False
            for pair in pairs:
                if pair[0] == letter:
                    pair[1] += 1
                    flag = True
                    break
            if not flag:
                pairs.append([letter, 1])
    return pairs

# print(letter_count(str_to_rep("she likes pies")))

# Alternate using modern python syntax
def letter_count(s):
    freq = []
    for word in s:
        for char in word:
            for pair in freq:
                if pair[0] == char:
                    pair[1] += 1
                    break
            else: # for loop completes without break
                freq.append([char, 1])
    return freq

# Using dictionary
def letter_count(s):
    freq = {}
    for word in s:
        for char in word:
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1
    return list(map(list, freq.items()))

# Q3c
def most_frequent_letters(s):
    pairs = letter_count(s)
    max_freq = max(map(lambda pair: pair[1], pairs))
    return list(map(lambda pair: pair[0], filter(lambda pair: pair[1] == max_freq, pairs)))

# print(most_frequent_letters(str_to_rep("she likes pies")))


# Q4
def make_queue():
    return []

def enqueue(q, item):
    q.append(item)

def dequeue(q):
    return q.pop(0)

def size(q):
    return len(q)

# # Q4 Approach 2
# def make_queue(n):
#     return [[None] * n, 0, 0, 0] # queue, head, tail, size

# def enqueue(q, item):
#     queue, head, tail, size = q
#     if len(queue) == size:
#         raise ValueError("Queue is full")
#     queue[tail] = item
#     q[2] = (tail + 1) % len(queue) # update tail
#     q[3] = size + 1

# def dequeue(q):
#     queue, head, tail, size = q
#     if size == 0:
#         raise ValueError("Queue is empty")
#     item = queue[head]
#     q[1] = (head + 1) % len(queue) # update head
#     q[3] = size - 1
#     return item

# def size(q):
#     return q[3]


def who_wins(m, players):
    bomb = 0
    while len(players) >= m:
        bomb = (bomb + m) % len(players)
        players.pop(bomb)
    return players

def who_wins(m, players):
    queue = make_queue()
    for player in players:
        enqueue(queue, player)

    while size(queue)>=m:
        for i in range(m):
            enqueue(queue, dequeue(queue))
        dequeue(queue)

    # Use the dequeue method to extract elements, cannot assume it is a list
    return [dequeue(queue) for _ in range(size(queue))]

# print(who_wins(3, ['val', 'hel', 'jam', 'jin', 'tze', 'eli', 'zha', 'lic']))
