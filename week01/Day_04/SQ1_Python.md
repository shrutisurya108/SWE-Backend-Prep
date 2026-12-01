# Skill Questionnaire 1 — Python

**45 minutes · closed book · no running code until you've written your answer.**
Write answers in `week01/Day_04/SQ1_Answers.md`. For "what does this print" questions, give the output **and** a one-line reason. Partial answers are fine; write what you know.

**Scoring:** 40 points. **≥ 32 → move on** · 24–31 → move on + a short targeted review block on Day 5 · < 24 → half a day of Python reinforcement before Day 6.

---

## Part A — Predict the output (1 pt each, 12 pts)

```python
# A1
print(-7 // 2, -7 % 2, 7 / 2)

# A2
a = [1, 2]; b = a; a = a + [3]
print(b)

# A3
a = [1, 2]; b = a; a += [3]
print(b)

# A4
def f(x, items=[]):
    items.append(x)
    return items
f(1); print(f(2))

# A5
grid = [[0] * 2] * 2
grid[1][0] = 9
print(grid)

# A6
print(bool("0"), bool(0), bool([]), bool([0]), bool(None))

# A7
funcs = [lambda: i for i in range(3)]
print([fn() for fn in funcs])

# A8
x = 10
def g():
    print(x)
    x = 5
g()

# A9
d = {}
d[1] = "int"; d[1.0] = "float"; d[True] = "bool"
print(d)

# A10
def gen():
    yield 1
    yield 2
g2 = gen()
print(list(g2), list(g2))

# A11
class C:
    tags = []
    def __init__(self, name):
        self.name = name
c1, c2 = C("a"), C("b")
c1.tags.append("x")
c2.name = "z"
print(c2.tags, c1.name)

# A12
try:
    print("try"); raise ValueError("boom")
except ValueError:
    print("except")
else:
    print("else")
finally:
    print("finally")
```

## Part B — Complexity (1 pt each, 6 pts)
Time complexity of each, with a one-line reason.
```python
# B1
for x in nums:
    if x in other_list: ...      # len(nums)=n, len(other_list)=m

# B2
i = n
while i > 1:
    i //= 2

# B3
result = ""
for word in words:               # n words, average length k
    result += word

# B4
sorted(set(nums))[:k]

# B5
for i in range(n):
    for j in range(i, i + 3):
        ...

# B6
for row in matrix:               # r rows, c columns
    if target in set(row): ...
```

## Part C — Short answer (2 pts each, 12 pts)
- **C1.** Explain how a `dict` lookup works internally, including collisions and what happens when it fills up.
- **C2.** Why must dict keys be hashable? What breaks if `__eq__` is defined but `__hash__` isn't consistent with it?
- **C3.** `@classmethod` vs `@staticmethod` vs a regular method: when do you use each? One real example each.
- **C4.** What is a closure? Show a 4-line example and explain what `nonlocal` is for.
- **C5.** Generator vs list: when does the choice matter in a backend service? Give a concrete scenario.
- **C6.** Composition vs inheritance: which would you use for an `OrderService` that sends notifications, and how does that choice make it easier to test?

## Part D — Write code (10 pts)

**D1 (4 pts).** Write a decorator `@cache_with_ttl(seconds)` that caches a function's result per argument tuple and recomputes after `seconds` have passed. Use `time.time()`. Assume arguments are hashable. Include `functools.wraps`.

**D2 (6 pts).** Design `Inventory`:
- `add(sku: str, qty: int)` adds stock (`qty` must be > 0, else `ValueError`).
- `reserve(order_id: str, sku: str, qty: int)` holds stock for an order. Raises a custom `OutOfStockError` (subclass of your own `InventoryError`) if not enough is **available** (= stock minus already-reserved).
- `release(order_id)` cancels all of that order's reservations; `commit(order_id)` permanently removes reserved stock.
- `available(sku) -> int`.
- Every operation is O(1) average except `release`/`commit`, which may be O(reservations in that order).
- Include ≥ 5 asserts covering normal use and edge cases (unknown sku, double release, over-reserve).

*Real-world note: this is the core of every e-commerce checkout (Week 6, Project 2). The reserve/commit/release split is how you avoid overselling while payment is in progress.*
