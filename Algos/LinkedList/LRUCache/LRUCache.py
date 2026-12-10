# Implement the Least Recently Used (LRU) cache class LRUCache. 
# The class should support the following operations

# LRUCache(int capacity) Initialize the LRU cache of size capacity.
# int get(int key) Return the value corresponding to the key if the key exists, otherwise return -1.
# void put(int key, int value) Update the value of the key if the key exists. Otherwise, 
# add the key-value pair to the cache. If the introduction of the new pair causes the cache 
# to exceed its capacity, remove the least recently used key.
# A key is considered used if a get or a put operation is called on it.

# Ensure that get and put each run in O(1)
# O(1) average time complexity.

from platform import node

class Node:
    def __init__(self, key=0, value=0):
        # key
        # value
        # prev
        # next
        self.key = key
        self.value = value
        self.prev = self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        # left, right ptrs should be connected
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left


    # remove node from linked list
    def remove(self, node) -> None:
        # prev and next node
        prev = node.prev
        next = node.next
        # prev node should connect to next
        prev.next = next
        # next node should connect to prev
        next.prev = prev

    # insert Node into linked list
    def insert(self, node) -> None:
        # get prev, next node from right
        prev = self.right.prev
        next = self.right
        # node is linked to prev, next
        node.prev = prev
        node.next = next
        # last node and right ptr are connected to node
        next.prev = prev.next = node
  
    def get(self, key: int) -> int:
        # if key in cache
        # remove from linked list
        # insert into linked list
        # return value from cache
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
            

    def put(self, key: int, value: int) -> None:
        # if found, remove node from linkedlist
        if key in self.cache:
            self.remove(self.cache[key])

        # create node and add to cache
        # insert into linked list
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])
            
        # if overcapacity
        if len(self.cache) > self.cap:
             # get lru node
             # remove lru node from linked list
             # remove lru key from cache
             lru = self.left.next
             self.remove(lru)
             del self.cache[lru.key]


# Input:
["LRUCache", [2], "put", [1, 10],  "get", [1], "put", [2, 20], "put", [3, 30], "get", [2], "get", [1]]

# Output:
# [null, null, 10, null, null, 20, -1]

# Explanation:
# LRUCache lRUCache = new LRUCache(2);
# lRUCache.put(1, 10);  // cache: {1=10}
# lRUCache.get(1);      // return 10
# lRUCache.put(2, 20);  // cache: {1=10, 2=20}
# lRUCache.put(3, 30);  // cache: {2=20, 3=30}, key=1 was evicted
# lRUCache.get(2);      // returns 20 
# lRUCache.get(1);      // return -1 (not found)