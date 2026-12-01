class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> node

        # Dummy nodes
        self.left = Node(0, 0)   # LRU side
        self.right = Node(0, 0)  # MRU side

        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    def insert(self, node):
        # Insert before right (MRU position)

        prev_right = self.right.prev

        prev_right.next = node
        node.prev = prev_right

        node.next = self.right
        self.right.prev = node

    def get(self, key: int) -> int:

        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Move to most recently used position
        self.remove(node)
        self.insert(node)

        return node.value

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            old_node = self.cache[key]
            self.remove(old_node)
            del self.cache[key]

        new_node = Node(key, value)

        self.insert(new_node)
        self.cache[key] = new_node

        if len(self.cache) > self.capacity:
            # Least Recently Used node
            lru = self.left.next

            self.remove(lru)
            del self.cache[lru.key]