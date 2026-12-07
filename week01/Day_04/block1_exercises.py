# parse_log(line) -> dict | None
# using the compiled regex in §1.2: returns {"date", "level", "service", "user_id": int | None}.
# Returns None for lines that don't match. Test with an extra-spaces line and a garbage line.
# run_length_encode("aaabccdddd") -> "a3b1c2d4" and run_length_decode. Assert decode(encode(s)) == s for several strings, including "".
# parse_query_string("limit=10&page=2&tag=a&tag=b") -> {"limit": "10", "page": "2", "tag": ["a", "b"]}: repeated keys become lists. (The reverse of Day 2's build_url.)
# RangeStats(nums) class: __init__ builds prefix sums; sum(l, r) and avg(l, r) are O(1). Raise IndexError for an invalid range.

import re
line = 'line = "2026-10-19 15:37:02 ERROR [payment-service] Card declined for user_id=4821"'
def parse_log(line):
    reg_pattern = r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>[\d:]+) (?P<name>[A-Za-z]+)"