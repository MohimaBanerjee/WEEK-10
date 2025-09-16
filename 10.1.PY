from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        # Move the key to the end to mark it as recently used
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # Update the value and mark as recently used
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            # Pop the first item (least recently used)
            self.cache.popitem(last=False)

# Example usage:
def process_queries(cap, queries):
    lru_cache = LRUCache(cap)
    output = []
    for query in queries:
        if query[0] == "PUT":
            _, x, y = query
            lru_cache.put(x, y)
        elif query[0] == "GET":
            _, x = query
            output.append(lru_cache.get(x))
    return output

# Test case 1
cap1 = 2
queries1 = [["PUT", 1, 2], ["GET", 1]]
print(process_queries(cap1, queries1))  # Output: [2]

# Test case 2
cap2 = 2
queries2 = [["PUT", 1, 2], ["PUT", 2, 3], ["PUT", 1, 5], ["PUT", 4, 5], ["PUT", 6, 7], ["GET", 4], ["PUT", 1, 2], ["GET", 3]]
print(process_queries(cap2, queries2))  # Output: [5, -1]