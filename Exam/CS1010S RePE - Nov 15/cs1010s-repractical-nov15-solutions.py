# Question 1
def char_at(char, sentence):
    sentence = sentence.lower()
    result = []
    for i in range(len(sentence)):
        if sentence[i] == char.lower():
            result.append(i)
    return result

def contains_duplicate(sentence):
    d = []
    for s in sentence.lower():
        if s not in d:
            d.append(s)
        else:
            return True
    return False

def duplicate_within(sentence, n):
    d = {}
    for s in sentence.lower():
        if s not in d:
            d[s] = char_at(s, sentence)
    
    for l in d.values():        
        for i in range(len(l)-1):            
            if (l[i+1] - l[i]) <= n:                
                return True
    return False
    
sentence = 'The quick brown fox jumps over the lazy dog.'
def test_q1a():
    print(char_at("e", sentence))
    print(char_at("t", sentence))
    print(char_at("7", sentence))

def test_q1b():
    print(contains_duplicate("abcdefg"))
    print(contains_duplicate("ambidextrously"))
    print(contains_duplicate("Double-dating"))
    print(contains_duplicate("cs1010s"))

def test_q1c():
    print(duplicate_within("Double-dating", 6))
    print(duplicate_within("Double-dating", 7))
    print(duplicate_within("ballooning", 1))
    print(duplicate_within("ballooning", 0))
    print(duplicate_within("ambidextrously", 1))

# Question 2
import csv
def read_csv(csvfilename):
    """
    Reads a csv file and returns a list of list
    containing rows in the csv file and its entries.
    """
    rows = []

    with open(csvfilename) as csvfile:
        file_reader = csv.reader(csvfile)
        for row in file_reader:
            rows.append(row)
    return rows

def time_diff(stime, etime):
    s_sec = int(stime.split(":")[2])
    s_min = int(stime.split(":")[1])
    s_hrs = int(stime.split(":")[0])

    e_sec = int(etime.split(":")[2])
    e_min = int(etime.split(":")[1])
    e_hrs = int(etime.split(":")[0])

    diff = (e_sec - s_sec) + (e_min - s_min)*60 + (e_hrs - s_hrs)*3600
    return diff

def get_connections(mobile_id, time, file_name):
    data = read_csv(file_name)[1:]
    conn_times = []
    
    mobile_data = map(lambda x: time_diff(x[3], x[4]),\
            filter(lambda x: int(x[0]) == mobile_id or int(x[1]) == mobile_id,data))

    return len(list(filter(lambda x: x > time, mobile_data)))

def get_summary(k, file_name):    
    data = read_csv(file_name)
    del data[0]

    mobile_map = {} # key is mobile id, value is time of a connection
    for row in data:
        mobileid_1 = int(row[0])
        mobileid_2 = int(row[1])

        if mobileid_1 not in mobile_map:
            mobile_map[mobileid_1] = []  
        mobile_map[mobileid_1].append(time_diff(row[3], row[4]))

        if mobileid_2 not in mobile_map:
            mobile_map[mobileid_2] = []
        mobile_map[mobileid_2].append(time_diff(row[3], row[4]))

    for mobile in mobile_map:
        conn_list = mobile_map[mobile]
        total_conn = len(conn_list)
        avg_conn_time = sum(conn_list)/total_conn
        mobile_map[mobile] = [total_conn, avg_conn_time]

    # map the data for the format of the question
    summary_list = list(map(lambda x: (x[0], x[1][0], x[1][1]),
        mobile_map.items()))

    # then sort by the no. connections
    summary_list.sort(reverse=True, key=lambda x: x[1])

    # include all the ties
    while k < len(summary_list) and summary_list[k-1][1] == summary_list[k][1]:
        k = k + 1
    
    return summary_list[:k]

def test_q2_a():
    # public test cases
    print(get_connections(34, 120, "connections.csv"))
    print(get_connections(25, 60, "connections.csv"))

    # private test cases
    print(get_connections(30, 360, "connections.csv"))
    print(get_connections(34, 0, "connections.csv"))
    

# Question 3
class Emotion:
    def __init__(self, name):
        self.name = name        

    def create(self, title):
        return Memory(title, self)

    def touch(self, memory):
        if memory.emotion == self:
            return "Nothing happens"
        else:
            memory.emotion = self
            return memory.title + " becomes " + self.name
        

class Memory:
    def __init__(self, title, emotion):
        self.title = title
        self.emotion = emotion
        self.island = None
        self.forgotten = False

    def get_title(self):
        return self.title

    def get_emotion(self):
        return self.emotion.name

    def forget(self):
        if self.forgotten:
            return self.title + " is already forgotten"
        
        if self.island:
            self.island.memories.remove(self)
            self.forgotten = True

        return self.title + " is forgotten"

    def is_forgotten(self):
        return self.forgotten
    


class Island:
    def __init__(self, name):
        self.name = name
        self.memories = []

    def add_memory(self, memory):
        if memory.is_forgotten():
            return memory.title + " has already been forgotten"        
        if memory.island != None:
            return memory.title + " is already part of " + memory.island.name
        
        memory.island = self
        self.memories.append(memory)
        return memory.title + " added to " + self.name

    def get_emotion(self):
        if self.memories:
            d = {}
            for mem in self.memories:
                if mem.emotion not in d:
                    d[mem.emotion] = 0
                d[mem.emotion] += 1            
            return max(d.items(), key=lambda x:x[1])[0].name
        else:
            return None

    def num_memories(self):
        return len(self.memories)

# Test cases
joy = Emotion("happy")
sadness = Emotion("sad")
anger = Emotion("angry")
fear = Emotion("fearful")
digust = Emotion("disgusted")

m1 = joy.create("First day at school")
m2 = joy.create("Scoring a goal")
m3 = sadness.create("Failing an exam")
m4 = joy.create("Playing ice-hockey")
m5 = fear.create("Gossiping with Sharon")

friendship = Island("Friendship")
hockey = Island("Hockey")

test3 = (
m1.get_emotion(),
m1.get_title(),

joy.touch(m1),
sadness.touch(m1),

m1.get_emotion(),
   
friendship.add_memory(m1),
friendship.add_memory(m2),
friendship.add_memory(m3),
friendship.num_memories(),

friendship.get_emotion(),

fear.touch(m1),
fear.touch(m3),
friendship.get_emotion(),

m3.forget(),
friendship.get_emotion(),

friendship.add_memory(m4),
hockey.add_memory(m4),

hockey.add_memory(m3),
hockey.get_emotion()
)

print(test3)
