class Node:
    def __init__(self, key, value):
        self.key = key; self.value = value
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity; self.cache = {}
        self.start, self.end = Node(0, 0), Node(0, 0)
        self.start.next, self.end.prev = self.end, self.start

    def insert(self, node):
        prev, nxt = self.end.prev, self.end
        node.next, node.prev = nxt, prev
        prev.next = nxt.prev = node

    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            lru = self.start.next
            self.remove(lru)
            del self.cache[lru.key]
        
