class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cacheMemory = {}
        

    def get(self, key: int) -> int:
        if key in self.cacheMemory:
            value = self.cacheMemory.pop(key)
            self.cacheMemory[key] = value
            return value
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cacheMemory:
            self.cacheMemory.pop(key)
        elif len(self.cacheMemory) == self.capacity:
                lru_key = next(iter(self.cacheMemory))
                self.cacheMemory.pop(lru_key)
        self.cacheMemory[key] = value

