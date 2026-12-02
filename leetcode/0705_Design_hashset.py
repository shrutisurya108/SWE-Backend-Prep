class MyHashSet:
    _INITIAL_CAPACITY = 8
    _MAX_LOAD = 0.75

    def __init__(self):
        self.capacity = self._INITIAL_CAPACITY
        self._buckets = [[] for _ in range(self.capacity)]
        self._size = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % (self.capacity)]

    def add(self, key):
        # amortized O(1), each resize is O(n), but resizing doubles the capacity,
        # so resizing happens at O(1) per insert at avg
        bucket = self._bucket(key)
        for element in bucket:
            if element == key:
                return
        bucket.append(key)
        self._size += 1
        if self._size / self.capacity > self._MAX_LOAD:
            self._resize()

    def remove(self, key):
        bucket = self._bucket(key)
        for i, k in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -=1
                return
        return

    def _resize(self):
        old_elements = [elem for bucket in self._buckets for elem in bucket]
        self.capacity *=2
        self._buckets = [[] for _ in range(self.capacity)]
        self._size = 0
        for v in old_elements:
            self.add(v)

    def __len__(self):
        return self._size

    def contains(self, key):
        bucket = self._bucket(key)
        for k in bucket:
            if k == key:
                return True
        return False

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)