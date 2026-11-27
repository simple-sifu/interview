# Design a time-based key-value data structure that can store multiple values for the same key 
# at different time stamps and retrieve the key's value at a certain timestamp.

# Implement the TimeMap class:

# TimeMap() Initializes the object of the data structure.
# void set(String key, String value, int timestamp) Stores the key key with the value value at the 
# given time timestamp.
# String get(String key, int timestamp) Returns a value such that set was called previously, 
# with timestamp_prev <= timestamp. If there are multiple such values, it returns the value 
# associated with the largest timestamp_prev. If there are no values, it returns "".


# Input: 
# ["TimeMap", "set", ["alice", "happy", 1], "get", ["alice", 1], "get", ["alice", 2], 
#   "set", ["alice", "sad", 3], "get", ["alice", 3]]

# Output:
# [null, null, "happy", "happy", null, "sad"]

# Explanation:
# TimeMap timeMap = new TimeMap();
# timeMap.set("alice", "happy", 1);  // store the key "alice" and value "happy" along with timestamp = 1.
# timeMap.get("alice", 1);           // return "happy"
# timeMap.get("alice", 2);           // return "happy", there is no value stored for timestamp 2, thus we return the value at timestamp 1.
# timeMap.set("alice", "sad", 3);    // store the key "alice" and value "sad" along with timestamp = 3.
# timeMap.get("alice", 3);           // return "sad"

class TimeMap:

    def __init__(self):
        self.storage = {} # name: [value:str, timestamp:int]
                          #        [0,         1]

    
    def set(self, key:str, value: str, timestamp:int) -> None:
        if key not in self.storage:
            self.storage[key] = []

        self.storage[key].append([value, timestamp])



    def get(self, key: str, timestamp: int) -> str:
        # get key from storage
        values = self.storage.get(key, [])
        # initialize left and right ptrs, result
        l, r = 0, len(values) - 1
        value = ""

        # while loop using l, r ptrs
        while l <= r:
            # calculate midpoint
            m = (l+r)//2
            # if midpoint timestamp <= timestamp
            if values[m][1] <= timestamp:
                # save value and move left pointer
                value = values[m][0] 
                l = m + 1
            # else 
            else:
                # move right ptr
                r = m - 1
        # return result
        return value







timeMap = TimeMap()
timeMap.set("alice", "happy", 1);  # store the key "alice" and value "happy" along with timestamp = 1.
timeMap.get("alice", 1);           # return "happy"
timeMap.get("alice", 2);           #return "happy", there is no value stored for timestamp 2, thus we return the value at timestamp 1.
timeMap.set("alice", "sad", 3);    # store the key "alice" and value "sad" along with timestamp = 3.
print("timeMap.get(alice, 3) =", timeMap.get("alice", 3));           # return "sad"




 # ["TimeMap", "set", ["key1", "value1", 10], "get", ["key1", 1], "get", ["key1", 10], "get", ["key1", 11]]



