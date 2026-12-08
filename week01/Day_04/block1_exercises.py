# Exercises -  Block 1

# Exercise 1
# parse_log(line) -> dict | None
# using the compiled regex in §1.2: returns {"date", "level", "service", "user_id": int | None}.
# Returns None for lines that don't match. Test with an extra-spaces line and a garbage line.
import re
def parse_log(line):
    reg_pattern = r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>[\d:]+) (?P<level>[A-Z]+) "r"\[(?P<service>[\w-]+)\] (?P<message>.*)"
    LOG = re.compile(reg_pattern)
    m = LOG.match(line)
    if m is None:
        return None
    user_id_pattern = r"user_id=(\d+)"
    user_id = re.findall(user_id_pattern, line)[0]
    log_dict = {"date": m["date"],
                "level": m["level"],
                "service": m["service"],
                "user_id": user_id}
    return log_dict

line = "2026-10-19 15:37:02 ERROR [payment-service] Card declined for user_id=4821"
assert (parse_log(line)) == {'date': '2026-10-19', 'level': 'ERROR', 'service': 'payment-service', 'user_id': '4821'}
line2= "            2026-10-19 15:37:02 ERROR [payment-service] Card declined for user_id=4821               "
assert (parse_log(line2)) == None
line3= "2026-10-19     15:37:02   ERROR [payment-service]    Card declined for  user_id=4821"
assert (parse_log(line3)) == None
line4= "2026-10-     15:37:02   v4iobni4tnbbn"
assert (parse_log(line4)) == None


# Exercise 2
# run_length_encode("aaabccdddd") -> "a3b1c2d4" and run_length_decode. Assert decode(encode(s)) == s for several strings, including "".
def run_length_encode(s):
    seq = False
    encode = ""
    if len(s) == 1:
      return "".join([s, 1])
    if len(s) == 0:
        return encode
    check_char = s[0]
    count = 1

    for ch in s[1:]:
        if ch == check_char:
            count += 1
        else:
            encode = "".join([encode, check_char, str(count)])
            check_char = ch
            count = 1
    encode = "".join([encode, check_char, str(count)])
    return encode

def run_length_decode(s):
    decode = ""
    for i in range(len(s)):
        if i%2 == 0:
            ch = s[i]
        if i%2 == 1:
            freq = int(s[i])
            decode = "".join([decode, ch*freq])
    return decode

assert (run_length_encode("aaaabccdddd")) == "a4b1c2d4"
assert (run_length_decode("a1b2c3d1")) == "abbcccd"
assert (run_length_decode(run_length_encode("aabbddffxx"))) == "aabbddffxx"
assert (run_length_decode(run_length_encode(""))) == ""

# Exercise 3
# parse_query_string("limit=10&page=2&tag=a&tag=b") -> {"limit": "10", "page": "2", "tag": ["a", "b"]}: repeated keys become lists. (The reverse of Day 2's build_url.)
s = "limit=10&page=2&tag=a&tag=b"
def parse_query_string(s):
    if '=' not in s:
        return {}
    query_list = s.split('&')
    query_dict = {}
    for query in query_list:
        k, v = query.split('=')
        if k in query_dict:
            if isinstance(query_dict[k], list):
                query_dict[k].append(v)
            else:
                query_dict[k] = [query_dict[k], v]
        else:
            query_dict[k] = v
    return query_dict

assert (parse_query_string(s)) == {'limit': '10', 'page': '2', 'tag': ['a', 'b']}
assert (parse_query_string("limit10")) == {}
assert (parse_query_string("")) == {}
assert (parse_query_string("limit=19")) == {'limit':'19'}

# Exercise 4
# RangeStats(nums) class: __init__ builds prefix sums; sum(l, r) and avg(l, r) are O(1). Raise IndexError for an invalid range.
class RangeStats:
    def __init__(self, nums):
        self.nums = nums
        self.prefix = [0]
        for i,n in enumerate(self.nums):
            self.prefix.append(self.prefix[i]+n)
        print(self.prefix)

    def sum(self, l, r):
        if l > r or l < 0 or r > len(self.nums) or l > len(self.nums) or r < 0:
            raise IndexError("Invalid range!")
        else:
            return (self.prefix[r+1] - self.prefix[l])

    def avg(self, l, r):
        if l > r or l < 0 or r > len(self.nums) or l > len(self.nums) or r < 0:
            raise IndexError("Invalid range!")
        else:
            return ((self.prefix[r+1] - self.prefix[l]) / (r-l+1))

nums = [1,2,3,4,5,6,7,8]
obj = RangeStats(nums)
assert (obj.sum(2,4)) == 12
assert (obj.avg(2,4)) == 4.0
nums = [1,2,3,4,5,6,7,8]
obj = RangeStats(nums)
assert (obj.sum(2,11)) == 12 # Gives ValueError as expected
nums = []
obj = RangeStats(nums)
assert (obj.sum(0,0)) == 12  # Gives ValueError as expected
assert (obj.avg(0,0)) == 4.0 # Gives ValueError as expected

# Check — Block 1
# Why is s[1:] inside a loop over s an O(n²) trap?
"""
Assume n = len(s)
A loop over s means the loop runs n times
Inside the loop, s[1:] creates a new string every time, and every string slicing operation runs for (n-1) times
therefore, overall time complexity = n(n-1) = O(n^2)
"""

# match vs search vs fullmatch?
"""
match looks for the expression in the beginning of the string only, so if the matchiing string is present but does not start at index 0, it will return False.
search looks for the expression anywhere in the string, not just in the beginning of the string.
fullmatch matches the exact expression to the entire string, from the beginning to end and returns True only if the complete string matches the expression.
"""

# Why seen = {0: 1} in LC 560? Why doesn't sliding window work there?
# I have not fully understood the concept of sliding window, so pls review second part of this answer carefully.
"""
Initializing seen = {0:1} ensures that we never miss a subarray that begins at index 0, if we remove this, we will miss those subarrays that start at index 0
Sliding window does not work there because the array may contain negative numbers as well.
"""

# What does the leading 0 in a prefix array buy you?
# I have not completely sure of this answer, so pls review this answer carefully.
"""
Leading 0 in prefix arrays helps in calculating range sum from r-th position to l-th position without subtracting the number at l-th position also.
"""