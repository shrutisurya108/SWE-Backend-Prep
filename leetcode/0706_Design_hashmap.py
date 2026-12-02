class MyHashMap:
    _INITIAL_CAPACITY = 8
    _MAX_LOAD = 0.75

    def __init__(self):
        self.capacity = self._INITIAL_CAPACITY
        self._buckets = [[] for _ in range(self.capacity)]
        self._size = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % (self.capacity)]

    def put(self, key, value):
        # amortized O(1), each resize is O(n), but resizing doubles the capacity,
        # so resizing happens at O(1) per insert at avg
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._size += 1
        if self._size / self.capacity > self._MAX_LOAD:
            self._resize()

    def get(self, key):
        # O(1) for short chains, worst case O(n), if every key is in same chain
        for k, v in self._bucket(key):
            if k==key:
                return v
        return -1

    def remove(self, key):
        bucket = self._bucket(key)
        for i, (k,_) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -=1
                return
        return

    def _resize(self):
        old_pairs = [pair for bucket in self._buckets for pair in bucket]
        self.capacity *=2
        self._buckets = [[] for _ in range(self.capacity)]
        self._size = 0
        for k, v in old_pairs:
            self.put(k,v)

    def __len__(self):
        return self._size

    def __contains__(self, key):
        try:
            self.get(key)
            return True
        except:
            return False

    def __getitem__(self, key):
        return self.get(key)

    def __setitem__(self, key, value):
        self.put(key, value)


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)