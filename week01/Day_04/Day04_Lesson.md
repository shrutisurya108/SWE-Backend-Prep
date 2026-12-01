# Day 4 — Strings, Prefix Sums & Advanced Python

**~7.5 hrs · Finishes the Python skill → Skill Questionnaire 1 (`SQ1_Python.md`)**

### New day format (as you asked)
Every concept block is self-contained: **Learn → LeetCode on that concept → Exercises → Check questions**, all the same day. LeetCode is no longer limited to the morning DSA block. Engineering topics like generators and decorators get LeetCode practice too, wherever a problem genuinely uses them.

| Time | Block |
|---|---|
| 0:00–1:00 | **Catch-up** — Day 3 fixes |
| 1:00–3:00 | **Block 1** — Strings, regex & prefix sums |
| — | Break |
| 3:00–4:15 | **Block 2** — `collections`, `itertools` & exceptions |
| 4:15–6:15 | **Block 3** — Iterators, generators, decorators, context managers |
| 6:15–7:00 | **Block 4** — Modules, venv/pip, file I/O |
| 7:00–7:30 | Commit + submit · SQ1 tonight or first thing tomorrow (45 min) |

Files: `week01/Day_04/block1.py` … `block4/`, LeetCode in `leetcode/`, answers in `Day04_Submission.md`.
**New rule (from the Day 3 review):** every function/method you write gets ≥ 1 normal `assert` and ≥ 1 edge-case `assert`.

---

# Catch-up (60 min)

1. Rebuild `HashMap` with chaining (type the model from `Day03_Review.md` §1 yourself, then run its tests).
2. Port it into **LC 706 Design HashMap**: same idea, but `get` returns `-1` instead of raising.
3. Fix the Cart (compute totals on demand) and run the driver; output must match the spec **exactly**.
4. Fix `BankAccount`, `Stack`, `Point` and add the asserts that would have caught each bug.
5. Fix the complexity comments on LC 1365 and 347.

---

# Block 1 — Strings, Regex & Prefix Sums (2 hrs)

## 1.1 String toolkit (what you'll reach for in interviews)
```python
s = "Order-4821 shipped"
s.isalnum(), s.isalpha(), s.isdigit(), s.isspace()     # character classes
s.startswith("Order"), s.endswith("ed")
s.find("ship")      # 11; returns -1 if missing
s.index("ship")     # 11; raises ValueError if missing
s.count("p")        # 2
s.lower().split("-", 1)                 # ['order', '4821 shipped'] — maxsplit=1
ord("a"), chr(97)                       # 97, 'a' — char ↔ int (you used this in LC 49)
ord(ch) - ord("a")                      # 0..25 index for lowercase letters

# f-string format spec: {value:spec}
f"{1234567.891:,.2f}"   # '1,234,567.89'   thousands + 2 decimals
f"{5:02d}"              # '05'             zero-pad (your format_money bug)
f"{'id':>6}|"           # '    id|'        right-align in width 6
f"{0.256:.1%}"          # '25.6%'
```
**Complexity facts interviewers check:** strings are immutable, so `s[i:j]` copies (O(j−i)), `s1 + s2` copies (O(len)), and `in` on a string is O(n). Build with a list + `"".join(parts)`.

**Real world:** normalizing user input before storing it (`email.strip().lower()`), building cache keys (`f"user:{user_id}:profile"`), and slugs for URLs.

## 1.2 Regex essentials (`re`)
Regex finds and extracts patterns from text. Day 1's log parser used fragile indexes; this is the robust version.
```python
import re

LOG = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>[\d:]+) (?P<level>[A-Z]+) "
    r"\[(?P<service>[\w-]+)\] (?P<msg>.*)"
)
line = "2026-10-19 15:37:02 ERROR [payment-service] Card declined for user_id=4821"
m = LOG.match(line)
m["level"], m["service"]                          # 'ERROR', 'payment-service'
re.findall(r"user_id=(\d+)", line)                # ['4821']
re.sub(r"\d{16}", "****", "card 4111111111111111")  # mask card numbers in logs
```
| Token | Means | Token | Means |
|---|---|---|---|
| `\d` | digit | `+` | 1 or more |
| `\w` | letter/digit/_ | `*` | 0 or more |
| `\s` | whitespace | `?` | optional |
| `.` | any char | `{4}` | exactly 4 |
| `[A-Z]` | char range | `(?P<name>…)` | named group |
| `^ $` | start / end | `\[` | literal `[` |

Always use **raw strings** `r"..."` so `\d` isn't treated as a Python escape. Use `re.compile` once for patterns used in a loop. `match` anchors at the start; `search` finds it anywhere; `fullmatch` requires the whole string.

## 1.3 Prefix sums
You already used them in LC 1480 and 303. Here's the general tool.

**Idea:** precompute `prefix[i]` = sum of the first `i` elements, with **`prefix[0] = 0`**. Then any range sum is one subtraction.
```python
nums   = [3, 1, 4, 1, 5]
prefix = [0, 3, 4, 8, 9, 14]          # len n+1
# sum(nums[l..r]) inclusive = prefix[r+1] - prefix[l]
# sum(nums[1..3]) = prefix[4] - prefix[1] = 9 - 3 = 6   (1+4+1 ✓)

from itertools import accumulate
prefix = [0, *accumulate(nums)]      # one-liner
```
The leading 0 removes every `if i == 0` special case, as in your 303 solution.

### The big pattern: prefix sum + hash map
*"Count subarrays whose sum equals k"* (LC 560, very frequently asked):
- A subarray `nums[i..j]` sums to k ⇔ `prefix[j+1] - prefix[i] == k` ⇔ `prefix[i] == prefix[j+1] - k`.
- So as you walk, keep a **dict: prefix value → how many times seen**. At each step, add `seen[running - k]` to the answer.
- It's **Two Sum's complement trick applied to prefix sums.** Start with `seen = {0: 1}` (the empty prefix). Why does that matter for `nums=[3], k=3`?
- This works with **negative numbers**, unlike sliding window (Day 7). Know that distinction.

**Real world:** dashboards answering "revenue between day 30 and day 90" in O(1) from precomputed cumulative totals; DB "running total" window functions (Day 9, `SUM() OVER (ORDER BY …)`).

## 1.4 LeetCode — Block 1

| # | Problem | Diff | Concept / Hint |
|---|---|---|---|
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Compare column by column; stop at the first mismatch or shortest word. Complexity in terms of n words × m length. |
| 387 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | Easy | Count pass, then index pass. Why is space O(1)? |
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy | Two dicts (s→t **and** t→s). Find the input that breaks a one-dict solution. |
| 724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy | `left_sum == total - left_sum - nums[i]`. O(1) extra space. |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | ⭐ Brute O(n²) first, then prefix + dict O(n) (§1.3). |
| 525 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | ⭐ stretch. Treat 0 as −1 → "longest subarray with sum 0". Store the **first index** of each prefix sum. |

## 1.5 Exercises — Block 1
1. **`parse_log(line) -> dict | None`** using the compiled regex in §1.2: returns `{"date", "level", "service", "user_id": int | None}`. Returns `None` for lines that don't match. Test with an extra-spaces line and a garbage line.
2. **`run_length_encode("aaabccdddd") -> "a3b1c2d4"`** and `run_length_decode`. Assert `decode(encode(s)) == s` for several strings, including `""`.
3. **`parse_query_string("limit=10&page=2&tag=a&tag=b") -> {"limit": "10", "page": "2", "tag": ["a", "b"]}`**: repeated keys become lists. (The reverse of Day 2's `build_url`.)
4. **`RangeStats(nums)`** class: `__init__` builds prefix sums; `sum(l, r)` and `avg(l, r)` are O(1). Raise `IndexError` for an invalid range.

## 1.6 Check — Block 1
1. Why is `s[1:]` inside a loop over `s` an O(n²) trap?
2. `match` vs `search` vs `fullmatch`?
3. Why `seen = {0: 1}` in LC 560? Why doesn't sliding window work there?
4. What does the leading `0` in a prefix array buy you?

---

# Block 2 — `collections`, `itertools` & Exceptions (75 min)

## 2.1 `collections` — data structures beyond list/dict/set
```python
from collections import deque, Counter, defaultdict, OrderedDict, namedtuple

# deque: O(1) at BOTH ends (list.pop(0) is O(n))
q = deque([1, 2, 3])
q.append(4); q.appendleft(0); q.popleft(); q.pop()
window = deque(maxlen=3)             # auto-drops oldest: last-N events, rate limiters

# defaultdict: auto-creates missing values
graph = defaultdict(list)
graph["a"].append("b")               # no setdefault needed — graphs (Day 16) use this constantly

# Counter: counting + arithmetic
c = Counter("mississippi")
c.most_common(1)                     # [('i', 4)] — also ('s', 4); ties keep first-seen order
Counter("aab") - Counter("ab")       # Counter({'a': 1})

# OrderedDict: move_to_end + popitem(last=False) → an LRU cache in ~10 lines (Day 24 design question)
lru = OrderedDict()
lru["a"] = 1; lru["b"] = 2
lru.move_to_end("a")                 # mark "a" recently used
lru.popitem(last=False)              # evict least recently used → ('b', 2)

# namedtuple: lightweight immutable record
Point = namedtuple("Point", "x y")
p = Point(1, 2); p.x; x, y = p
```
**Real world:** `deque` for BFS queues and sliding-window rate limiting ("max 100 requests in the last 60 s"); `Counter` for top error codes in logs; `OrderedDict` LRU for caching.

## 2.2 `itertools` — the ones worth knowing
```python
from itertools import chain, islice, groupby, product, permutations, combinations, accumulate

list(chain([1, 2], [3]))                 # [1, 2, 3] — flatten one level
list(islice(huge_generator, 10))         # first 10 items without materializing everything
list(combinations("abc", 2))             # [('a','b'), ('a','c'), ('b','c')] — backtracking preview (Day 15)
list(permutations("ab"))                 # [('a','b'), ('b','a')]
list(product([0, 1], repeat=2))          # all 2-bit combos
list(accumulate([1, 2, 3]))              # [1, 3, 6] — prefix sums

# groupby groups CONSECUTIVE equal keys → sort first!
logs = sorted(records, key=lambda r: r["level"])
for level, group in groupby(logs, key=lambda r: r["level"]):
    print(level, len(list(group)))
```

## 2.3 Exceptions — production-grade error handling
```python
def load_user(user_id: str):
    try:
        uid = int(user_id)               # only the line that can fail goes in try
    except ValueError as e:
        raise InvalidInputError(f"bad user id: {user_id!r}") from e   # chain: keeps the original cause
    else:
        return db.get(uid)               # runs only if no exception
    finally:
        log.info("lookup attempted")     # ALWAYS runs: cleanup, closing, metrics
```
**Custom exception hierarchy.** Real services define their own, then map them to HTTP status codes (you'll do exactly this in FastAPI on Day 8):
```python
class AppError(Exception):
    status_code = 500
class NotFoundError(AppError):
    status_code = 404
class InvalidInputError(AppError):
    status_code = 400
class InsufficientFundsError(AppError):
    status_code = 409

try:
    ...
except AppError as e:                    # catches every subclass
    return {"error": str(e)}, e.status_code
```
**Rules:**
- ❌ Never bare `except:` or `except Exception: pass`. It swallows bugs (and Ctrl-C for bare except). Catch the **specific** exception you expect.
- Order matters: put specific `except` clauses before general ones.
- `raise` with no argument re-raises the current exception (log it, then let it propagate).
- **EAFP vs LBYL:** Python style is usually "Easier to Ask Forgiveness than Permission" (`try: d[k] except KeyError`) rather than "Look Before You Leap" (`if k in d`). EAFP avoids race conditions when another thread or process changes things between check and use.

## 2.4 LeetCode — Block 2

| # | Problem | Diff | Concept / Hint |
|---|---|---|---|
| 933 | [Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Easy | `deque`: append right, `popleft` while too old. This is literally a sliding-window rate limiter. |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium | `Counter` + `most_common()`, then a bucket version like 347. |
| 1189 | [Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/) | Easy | `Counter` division: `min(count[c] // need[c])`. |

## 2.5 Exercises — Block 2
1. **Exception hierarchy:** `AppError` → `NotFoundError`, `ValidationError`, `InsufficientFundsError`, each with `status_code`. Rewrite `BankAccount.withdraw` to raise `InsufficientFundsError`. Write `handle(func, *args)` that calls `func` and returns `(result, 200)` or `({"error": msg}, status_code)`. Test all paths.
2. **`top_errors(lines, n)`:** using your Block 1 `parse_log` + `Counter`, return the n most common `(service, count)` among ERROR lines. Skip unparseable lines without crashing, and count how many were skipped.
3. **`RateLimiter(max_requests, window_seconds)`** with `allow(timestamp) -> bool`, built on `deque`. Test bursts and window expiry.

## 2.6 Check — Block 2
1. Why is `deque.popleft()` O(1) but `list.pop(0)` O(n)?
2. What does `raise X from e` give you over plain `raise X`?
3. When does `else` in try/except run? When does `finally` run, and can it run after a `return`?
4. Why must you sort before `groupby`?

---

# Block 3 — Iterators, Generators, Decorators, Context Managers (2 hrs)

## 3.1 Iterators and generators
**Iterator protocol:** `for x in obj` calls `iter(obj)`, then `next()` repeatedly until `StopIteration`.
```python
it = iter([1, 2]); next(it); next(it); next(it)   # 1, 2, StopIteration
```
A **generator** is the easy way to write an iterator: a function with `yield`. It **pauses** at each `yield` and resumes on the next `next()`, so values are produced **lazily, one at a time**.
```python
def read_errors(path):
    with open(path) as f:
        for line in f:                     # a file object is itself a lazy iterator
            if " ERROR " in line:
                yield line.rstrip("\n")

for line in read_errors("app.log"):        # 50 GB log → constant memory
    ...

squares = (x * x for x in range(10**9))    # generator expression: instant, ~0 memory
# [x * x for x in range(10**9)] would try to build a billion-item list
```
**Pipelines** chain generators, the same shape as streaming data systems:
```python
lines  = read_errors("app.log")
parsed = (parse_log(l) for l in lines)
valid  = (p for p in parsed if p)
top    = Counter(p["service"] for p in valid).most_common(3)
```
`yield from other_gen` delegates to another generator (great for recursion, as in LC 341).
⚠️ A generator can be consumed **only once**.

**Real world:** streaming large files or DB rows (`for row in cursor`), paginating an API (`yield` each page's items), FastAPI `StreamingResponse`, and FastAPI dependencies with `yield` for DB sessions (Day 11).

## 3.2 Decorators — closures applied (Day 2 → real use)
A decorator is a function that **takes a function and returns a new function** wrapping it. `@timer` above `def f` is just `f = timer(f)`.
```python
import functools, time

def timer(func):
    @functools.wraps(func)                 # keeps func.__name__/docstring (debugging, FastAPI relies on it)
    def wrapper(*args, **kwargs):          # *args/**kwargs: forward ANY signature (Day 2!)
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
    return wrapper                          # wrapper is a closure: it remembers func

@timer
def slow_add(a, b):
    time.sleep(0.1)
    return a + b
```
**Decorator with arguments = one more layer** (a function that returns a decorator):
```python
def retry(times=3, exceptions=(ConnectionError,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

@retry(times=5)                  # retry(times=5) runs first → returns decorator → applied to fetch
def fetch(url): ...
```
**Built-ins you'll use:** `@functools.cache` / `@lru_cache(maxsize=…)` (memoization, key for DP on Day 21), `@property`, `@classmethod`, `@staticmethod`, `@dataclass`. In FastAPI, `@app.get("/users/{id}")` is a decorator with arguments that registers your function as a route.

## 3.3 Context managers — guaranteed cleanup
`with` guarantees setup and teardown **even if an exception happens**.
```python
with open("out.txt", "w") as f:         # file is closed no matter what
    f.write("hi")
```
Two ways to write one:
```python
class Timer:                             # class form
    def __enter__(self):
        self.start = time.perf_counter()
        return self                      # bound to the `as` name
    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False                     # False = don't swallow exceptions

from contextlib import contextmanager
@contextmanager                          # generator form (usually simpler)
def transaction(conn):
    try:
        yield conn                       # body of the `with` runs here
        conn.commit()
    except Exception:
        conn.rollback()                  # all-or-nothing: the ACID "A" (Day 10)
        raise
```
**Real world:** DB transactions, locks (`with lock:`), temporary directories, opening network connections. On Day 11, SQLAlchemy's `with Session() as session:` uses this.

## 3.4 LeetCode — Block 3

| # | Problem | Diff | Concept / Hint |
|---|---|---|---|
| 509 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy | Write plain recursion, time it with your `@timer` at n=30, then add `@functools.cache`. Complexity before/after? |
| 341 | [Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator/) | Medium | ⭐ Recursive generator with `yield from`; `__init__` creates it, `next`/`hasNext` pull from it. Handle `hasNext` with a one-item lookahead. |
| 284 | [Peeking Iterator](https://leetcode.com/problems/peeking-iterator/) | Medium | Stretch. Iterator protocol + caching one lookahead value. |

## 3.5 Exercises — Block 3
1. **`read_log_lines(path)`** generator plus a pipeline: errors → parsed → top 3 services. Create a sample `app.log` with ~20 lines (include malformed ones).
2. **`@retry(times, exceptions, delay=0)`:** test with a function that fails twice then succeeds (use a closure counter, Day 2!), and one that always fails (it must re-raise after `times` attempts).
3. **`@log_calls`:** prints `name(args, kwargs) -> result`. Stack it with `@timer`. Which runs first, and why?
4. **`Timer` context manager** in both forms; assert `elapsed > 0` and that an exception inside the block still propagates.
5. **`chunked(iterable, size)`** generator: `list(chunked(range(7), 3))` → `[[0,1,2],[3,4,5],[6]]`. Real use: batching DB inserts.

## 3.6 Check — Block 3
1. Memory use of a generator vs a list for 10⁸ items, and why?
2. What exactly does `@retry(times=5)` above `def f` expand to?
3. Why `functools.wraps`? What breaks without it?
4. What does `__exit__` returning `True` do, and why is that usually a bad idea?
5. In LC 509, why does `@cache` change the complexity from O(2ⁿ) to O(n)?

---

# Block 4 — Modules, venv/pip, File I/O (45 min)

## 4.1 Modules and packages
```
week01/Day_04/block4/
├── loganalyzer/
│   ├── __init__.py        # makes it a package (can be empty)
│   ├── parser.py          # parse_log
│   └── stats.py           # top_errors  →  from .parser import parse_log
└── main.py                # from loganalyzer.stats import top_errors
```
```python
# main.py
def main():
    ...
if __name__ == "__main__":     # runs only when executed directly, NOT when imported
    main()
```
Avoid `from module import *` (hides where names come from). Never name a file the same as a stdlib module (`random.py`, `json.py`, `re.py`): it shadows the real one, which is Day 1's built-in shadowing at file level.

## 4.2 Virtual environments and pip
Each project gets its **own isolated** set of packages, so project A's `fastapi 0.110` doesn't fight project B's `0.95`.
```bash
python -m venv .venv                     # create (already in your .gitignore)
source .venv/bin/activate                # macOS/Linux   (Windows: .venv\Scripts\activate)
pip install requests pytest
pip freeze > requirements.txt            # pin exact versions → reproducible installs
pip install -r requirements.txt          # what a teammate / CI / Docker does
deactivate
```
Commit `requirements.txt`, **never** `.venv/`. (Modern tools like `uv` and `poetry` do the same with lock files; it's good to know they exist.)

## 4.3 File I/O
```python
from pathlib import Path
import json, csv

path = Path("data") / "users.json"       # works on every OS
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps({"id": 1}, indent=2))
data = json.loads(path.read_text())

with open("report.csv", "w", newline="") as f:        # always `with`, always explicit mode
    writer = csv.DictWriter(f, fieldnames=["service", "errors"])
    writer.writeheader(); writer.writerows(rows)

with open("big.log", encoding="utf-8") as f:
    for line in f: ...                    # lazy, line by line; NEVER f.read() on huge files
```
Modes: `"r"` read, `"w"` overwrite, `"a"` append, `"x"` create-only (fails if the file exists), `"b"` binary.

## 4.4 Exercise — Block 4 (ties the whole day together)
Package your Block 1–3 code as `loganalyzer/` (parser, stats, decorators modules). `main.py`:
1. reads `app.log` with your generator,
2. writes `report.json` (top errors, skipped-line count) and `report.csv`,
3. is wrapped in your `Timer` context manager,
4. runs inside a venv with `requirements.txt` committed (even if it only lists `pytest`).

## 4.5 Check — Block 4
1. What does `if __name__ == "__main__":` do?
2. Why commit `requirements.txt` but not `.venv/`?
3. What's wrong with `data = open("10GB.log").read()`?

---

## 📤 Submit
1. Commit after **each block** (e.g. `Day 4: block 2 collections + exceptions, LC 933 451 1189`).
2. Put check answers for all blocks in `week01/Day_04/Day04_Submission.md`.
3. Take **`SQ1_Python.md`** (45 min, closed book) and add your answers to `week01/Day_04/SQ1_Answers.md`.
4. Send:
```
DAY 4 SUBMISSION
Repo link: __
Catch-up done? (HashMap, Cart, BankAccount, LC 706, comment fixes)
LeetCode solved / which needed a solution: __
SQ1 time taken: __
Where I got stuck: __
```
Next: Day 5 covers the mixed review set (re-solve 128, 347-bucket, 380 cold), Git branching/PRs/merge conflicts, Linux CLI, and pytest (your asserts become real tests).
