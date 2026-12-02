class HashMap:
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
        raise KeyError(key)

    def remove(self, key):
        bucket = self._bucket(key)
        for i, (k,_) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -=1
                return
        raise KeyError

    def _resize(self):
        old_pairs = [pair for bucket in self._buckets for pair in bucket]
        self.capacity *= 2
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



# Tests — including a forced collision and a resize
m = HashMap()
m["a"] = 1
m["a"] = 2
# print(m["a"])
# print(len(m))
assert m["a"] == 2 and len(m) == 1

for i in range(100):                    # forces several resizes
    m[i] = i * i
assert len(m) == 101 and m[99] == 9801 and 50 in m

m.remove("a"); assert "a" not in m and len(m) == 100

m[1.0] = "x"                            # 1 == 1.0, so this must UPDATE key 1, not add a key
assert m[1] == "x" and len(m) == 100

try:
    m["missing"]; assert False
except KeyError:
    pass


# Older impplementation of hashmap
# 4
# Build your own HashMap (this ties Block A and B together; it's a real interview question at Amazon/Microsoft):
# Chaining: self.buckets = [[] for _ in range(8)] (why not [[]] * 8?)
# put(key, value) (update if the key exists), get(key) (raise KeyError if missing), remove(key)
# __len__, __contains__, __getitem__/__setitem__ so m["a"] = 1 and m["a"] work
# Resize to double the buckets when len / buckets > 0.75, re-inserting every pair
# Bucket index: hash(key) % len(self.buckets)
# In a comment: time complexity of get on average and worst case, and why resizing is amortized O(1)

# class HashMap:
#     def __init__(self):
#         self.total_size = 8
#         self.buckets = [[] for _ in range(self.total_size)]
#         self.hashmap_length = 0

#     def load_factor(self):
#         return self.hashmap_length / self.total_size

#     def resize(self):
#         # Resizing is amortized O(1) because it is triggered only when load_factor>0.75,
#         # on avg every put/set operation does not trigger resizing
#         # When it is triggred, a put operation can take O(n) times,
#         # which happens once every n insertions (approx), thus giving amortized O(1)
#         self.total_size *= 2
#         self.new_buckets = [[] for _ in range(self.total_size)]
#         for i in self.buckets:
#             if i != []:
#                 new_hash_index = hash(i[0]) % self.total_size
#                 self.new_buckets[new_hash_index] = i
#         self.buckets = self.new_buckets

#     def put(self, key, value):
#         return self.__setitem__(key, value)

#     def get(self, key):
#         # Time complexity for get is O(1) on avg case
#         return self.__getitem__(key)

#     def remove(self, key):
#         bucket_index = hash(key) % self.total_size
#         if self.buckets[bucket_index] == []:
#             raise KeyError("Key is missing!")
#         else:
#             if self.buckets[bucket_index][0] == key:
#                 self.buckets[bucket_index] = []
#                 self.hashmap_length -= 1
#             else:
#                 raise KeyError("Key is missing!")

#     def __len__(self):
#         return self.hashmap_length

#     def __contains__(self, key):
#         bucket_index = hash(key) % self.total_size
#         if self.buckets[bucket_index] != [] and self.buckets[bucket_index][0] == key:
#             return True
#         else:
#             return False

#     def __getitem__(self, key):
#         bucket_index = hash(key) % self.total_size
#         if self.buckets[bucket_index] != [] and self.buckets[bucket_index][0] == key:
#             return self.buckets[bucket_index][1]
#         raise KeyError("Key is missing!")


#     def __setitem__(self, key, value):
#         bucket_index = hash(key) % self.total_size
#         if self.buckets[bucket_index] == []:
#             self.buckets[bucket_index].append(key)
#             self.buckets[bucket_index].append(value)
#             self.hashmap_length += 1
#         else:
#             if self.buckets[bucket_index][0] == key:
#                 self.buckets[bucket_index][1] = value
#             else:
#                 #this should handle hash collision
#                 #self.hashmap_length+=1
#                 pass

#         if self.load_factor() > 0.75:
#             self.resize()

# Testing Implementation
# h = HashMap()
# h.put(1, 'a')
# print(h.get(1))
# h[1] = "aA"
# print(h.get(1))
# print(h[1])

# # h[2] = 'b'
# # h.get(2)

# present = True if 1 in h else False
# print(present)
# print(len(h))
# h.remove(1)
# print(len(h))
# # h.remove(2)