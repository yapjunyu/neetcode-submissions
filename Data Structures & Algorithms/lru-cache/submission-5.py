class Node:
    def __init__(self, key, value):
        self.key, self.value = key, value
        self.next, self.prev = None, None

class LRUCache:
    # create a left and right dummy node
    # use hash table to keep track of key and pointers
    # create helper function for insert and remove

    def __init__(self, capacity: int):
        self.cap = capacity 
        self.cache = {}
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.right.prev, self.left.next = self.left, self.right
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        node = Node(key, value)
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = node
        self.insert(node)
        if len(self.cache) > self.cap:
            del self.cache[self.left.next.key]
            self.remove(self.left.next)


    def insert(self, node: Node):
        prev = self.right.prev
        self.right.prev, prev.next = node, node
        node.next, node.prev = self.right, prev

    def remove(self, node: Node):
        prev, nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev
        
