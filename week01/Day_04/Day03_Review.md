# Day 3 Review — Arrays & Hashing + OOP

**Score: 7.5 / 10** · Your **algorithms are strong now**. 238 with O(1) extra space, 380, the 1656 pointer approach and the corrected 1512 are all interview-grade, and you added 8 extra problems on your own. Your **OOP concepts are mostly right too**, but the OOP *code* has several bugs that crash or give wrong results. Nearly all of them have one root cause: **methods that were never called in a test.** The fix is a habit, not more theory.

**Verdict: ✅ Move on to Day 4**, starting with a 60-minute catch-up: fix the HashMap and the Cart (model solutions are below; type them yourself, don't copy-paste).

I cloned your repo and ran every file. Everything marked 🐞 was reproduced.

---

## 🧭 Theme of this review: untested code = broken code

| File | What I ran | Result |
|---|---|---|
| `oop_exercises.py` HashMap | `m.put("a", 1)` | 🐞 `TypeError` — crashes on the **first** insert |
| `oop_exercises.py` BankAccount | `withdraw(-50)` | 🐞 balance goes **up** by 50 (money bug!) |
| `extra_exercise.py` Stack | `s.pop()` | 🐞 `AttributeError` |
| `extra_exercise.py` Point | `repr(p)` | 🐞 `AttributeError` |
| `mini_project.py` Cart | apply 10%, then add an item | 🐞 total ignores the new item |

All five files "ran OK" because the broken methods were never called. **Rule from today: every public method gets at least one `assert`, plus one for an edge case** (empty, zero, negative, missing key). On Day 5 you'll turn these into pytest tests.

---

## 🔴 1. HashMap — rebuild it (highest priority)

Problems in your version:
1. `if self.load_factor > 0.75` is missing `()`, so it compares a *method* to a float → `TypeError` on the first `put`.
2. **No chaining.** Each bucket holds one flat `[key, value]`. On a collision the code does `pass`, so **the new key is silently lost**. Silent data loss is the worst kind of bug.
3. `__setitem__` raises `KeyError` for new keys, so `m["x"] = 5` can never insert.
4. `resize` moves whole buckets by `hash(i[0])`. With real chains you must re-insert **every pair** individually.
5. `remove` assumes one pair per bucket.

**Model solution** (type it yourself, then run the tests):
```python
class HashMap:
    _INITIAL_CAPACITY = 8
    _MAX_LOAD = 0.75

    def __init__(self):
        self._buckets = [[] for _ in range(self._INITIAL_CAPACITY)]   # NOT [[]] * 8 — that's 8 refs to ONE list
        self._size = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:          # key exists → update in place
                pair[1] = value
                return
        bucket.append([key, value])     # new key → add to the chain (handles collisions)
        self._size += 1
        if self._size / len(self._buckets) > self._MAX_LOAD:
            self._resize()

    def get(self, key):
        for k, v in self._bucket(key):
            if k == key:
                return v
        raise KeyError(key)

    def remove(self, key):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return
        raise KeyError(key)

    def _resize(self):
        old_pairs = [pair for bucket in self._buckets for pair in bucket]
        self._buckets = [[] for _ in range(len(self._buckets) * 2)]
        self._size = 0
        for k, v in old_pairs:          # every pair goes to its NEW slot: hash % new_capacity
            self.put(k, v)

    def __len__(self):            return self._size
    def __contains__(self, key):
        try:
            self.get(key)
            return True
        except KeyError:
            return False
    def __getitem__(self, key):   return self.get(key)
    def __setitem__(self, key, v): self.put(key, v)     # insert OR update, like dict

# get: average O(1) (short chains), worst O(n) (every key in one chain)
# put: amortized O(1). Each resize costs O(n), but capacity doubles, so resizes happen at
#      sizes 6, 12, 24, 48… Total resize work ≈ 6 + 12 + 24 + … + n < 2n → O(1) per insert on average.

# Tests — including a forced collision and a resize
m = HashMap()
m["a"] = 1; m["a"] = 2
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
```
Note that the `1` vs `1.0` test checks a subtle rule: keys that are equal (`1 == 1.0`) must hash the same and land on the same entry.

**Your `resize` comment explanation was correct**, so the concept is right. This is purely an implementation and testing gap.

---

## 🔴 2. Shopping Cart mini project — "derive, don't store"

Your driver output looked almost right, but the cart **caches totals in attributes** (`_total_cents`, `_subtotal`) that go stale:

```
apply 10% on $89.99            → $81.00   ✅
then just *read* subtotal      → total becomes $89.99   🐞 reading a value erased the discount
apply 10%, then add a mouse    → total still $81.00 (expected $103.49)   🐞
new cart, total_cents()        → 0 until something reads subtotal   🐞
```
Your `subtotal` **getter** has a side effect (`self._total_cents = sumt`). Getters should never change state.

**The principle (real backend engineering):** don't store a value you can compute from other stored values. Store the *source of truth* (the lines and the current discount) and compute totals on demand. The same rule applies to database design (Day 10, normalization): store `price` and `qty`, not also `line_total`, or they *will* drift apart.

Other issues:
- `format_money(123456789)` → `$1234567.89`; the spec asked for `$1,234,567.89`.
- `__repr__` has the **labels swapped** (`sub_total=` prints the total) and doesn't match the expected format.
- `__len__` uses a local variable named `len`, shadowing the built-in **inside the method that implements `len`**. Same lesson as Day 1's `sum`.
- `MinSpend` doesn't inherit `Discount`, and the stretch's "why composition beats a subclass" comment is missing.
- `PercentOff(0)` is accepted (spec: `0 < percent`); `FlatOff(-500)` *adds* $5.
- `Product.__eq__` crashes on `keyboard == "KB-1"`. Return `NotImplemented` for other types.
- Error messages differ from spec (`"Price must be positive!"` vs `"price must be positive"`). When tests or API clients compare strings, exact text matters.

**Model solution:**
```python
from abc import ABC, abstractmethod

def format_money(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    dollars, rem = divmod(abs(cents), 100)
    return f"{sign}${dollars:,}.{rem:02d}"           # :, adds thousands separators; :02d pads 5 → 05

class Product:
    def __init__(self, sku: str, name: str, price_cents: int):
        if price_cents <= 0:
            raise ValueError("price must be positive")
        self.sku, self.name, self.price_cents = sku, name, price_cents

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented                     # lets Python try other.__eq__ / fall back to False
        return self.sku == other.sku

    def __hash__(self):
        return hash(self.sku)

    def __repr__(self):
        return f"Product({self.sku!r}, {self.name!r}, {self.price_cents})"

class Discount(ABC):
    @abstractmethod
    def amount_off(self, subtotal_cents: int) -> int: ...

class PercentOff(Discount):
    def __init__(self, percent: int):
        if not 0 < percent <= 100:
            raise ValueError("percent must be in (0, 100]")
        self.percent = percent
    def amount_off(self, subtotal_cents):
        return subtotal_cents * self.percent // 100

class FlatOff(Discount):
    def __init__(self, cents: int):
        if cents <= 0:
            raise ValueError("discount must be positive")
        self.cents = cents
    def amount_off(self, subtotal_cents):
        return min(self.cents, subtotal_cents)        # never below $0

class MinSpend(Discount):
    """Composition: wraps ANY discount. A subclass approach would need MinSpendPercentOff,
    MinSpendFlatOff, MinSpendBuyOneGetOne… one class per combination (class explosion)."""
    def __init__(self, threshold_cents: int, inner: Discount):
        self.threshold_cents, self.inner = threshold_cents, inner
    def amount_off(self, subtotal_cents):
        return self.inner.amount_off(subtotal_cents) if subtotal_cents >= self.threshold_cents else 0

class Cart:
    def __init__(self):
        self._lines: dict[str, list] = {}             # sku → [product, qty]; O(1) merge/remove by sku
        self._discount: Discount | None = None        # source of truth: lines + discount. Nothing else.

    def add(self, product: Product, qty: int = 1):
        if qty <= 0:
            raise ValueError("qty must be positive")
        if product.sku in self._lines:
            self._lines[product.sku][1] += qty
        else:
            self._lines[product.sku] = [product, qty]

    def remove(self, sku: str):
        if sku not in self._lines:
            raise KeyError(sku)
        del self._lines[sku]

    def apply(self, discount: Discount):
        self._discount = discount

    def subtotal_cents(self) -> int:                  # computed every time → can never be stale
        return sum(p.price_cents * q for p, q in self._lines.values())

    def total_cents(self) -> int:
        sub = self.subtotal_cents()
        return sub - (self._discount.amount_off(sub) if self._discount else 0)

    def __len__(self):
        return sum(q for _, q in self._lines.values())

    def __repr__(self):
        return f"Cart(lines={len(self._lines)}, items={len(self)}, total={format_money(self.total_cents())})"
```
**Trade-off to say in an interview:** recomputing is O(lines) per call. For a cart (≤ 100 lines) that's nothing. If it ever mattered, you'd cache *and* invalidate on every write, which is more complex and exactly where bugs like yours come from. Start simple and correct.

---

## 🔴 3. BankAccount
🐞 `withdraw(-50)` **increases** the balance by 50. In a real payments API, that's a way to create money. Validate **every** input.
🐞 `deposit(0)` is accepted (`< 0` should be `<= 0`).
🐞 `BankAccount("o", history=[...])` → `AttributeError`: when `history` *is* passed, `self.history` is never set. (Same bug in your `Cart(items=...)` fix.)
🐞 `from_dollars("12.5")` → **125 cents** instead of 1250. Joining the digits loses the decimal position.

```python
from decimal import Decimal, InvalidOperation

class BankAccount:
    def __init__(self, owner: str, balance_cents: int = 0):
        if balance_cents < 0:
            raise ValueError("opening balance can't be negative")
        self.owner = owner
        self._balance = balance_cents
        self.history: list[tuple[str, int]] = []      # per-instance list

    @property
    def balance(self) -> int:
        return self._balance

    @staticmethod
    def _require_positive(cents: int):
        if cents <= 0:
            raise ValueError("amount must be positive")

    def deposit(self, cents: int):
        self._require_positive(cents)
        self._balance += cents
        self.history.append(("deposit", cents))

    def withdraw(self, cents: int):
        self._require_positive(cents)                 # ← the missing check
        if cents > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= cents
        self.history.append(("withdraw", cents))

    @classmethod
    def from_dollars(cls, owner: str, dollars: str):
        try:
            amount = Decimal(dollars)                 # "12.5" → Decimal('12.5'), exact (no float)
        except InvalidOperation:
            raise ValueError(f"invalid amount: {dollars!r}")
        if amount != amount.quantize(Decimal("0.01")):
            raise ValueError("more than 2 decimal places")
        return cls(owner, int(amount * 100))

    def __repr__(self):
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"

assert BankAccount.from_dollars("a", "12.5").balance == 1250
assert BankAccount.from_dollars("a", "0.05").balance == 5
```
If you want to accept an optional list argument, the safe pattern is `self.history = list(history) if history is not None else []`. `list(...)` copies it, so the caller's list and yours can't affect each other.

---

## 🟠 4. Extra exercises

- 🐞 **Stack:** `self.stack.is_empty()` should be `self.is_empty()`. `self.stack` is a plain list; `is_empty` is *your* method on `self`. Also `peep` should be `peek`. No tests → neither bug surfaced.
- 🐞 **Point `__repr__`:** `type(self.__name__())` crashes. Use `return f"Point(x={self.x}, y={self.y})"`.
- **Point test:** you added `p1` **twice**. That passes even *without* `__eq__`/`__hash__`, because it's literally the same object. The meaningful test is `{Point(1, 2), Point(1, 2)}` → length 1: two *different* objects that are *equal*.
- **Big-O `g` is wrong: it's O(n²), not O(n).** `result = ch + result` builds a **new string** each time, copying all of `result`: 1 + 2 + … + n characters = O(n²). This is Day 1 §2.4 (`"".join`) in disguise. Space is O(n), since only the current string stays alive.
- **Big-O `f`:** answer correct, but your reasoning swapped rows and columns (each row sum is *n* work, done for *m* rows).
- a, b, c, d, e, h ✅. Your `h` (O(n + q) time, two letters) shows Day 2's lesson stuck.

---

## 🟡 5. OOP exercises you asked about

**Exercise 3 — Notifiers.** Correct and well structured. To make it production-shaped:
- A real notifier needs a **recipient**: `EmailNotifier("a@x.com")`, stored in `__init__`.
- `make_service` is a vague name. Methods are verbs about the domain: `place_order(order_id)`.
- The *point* of composition is testability, so show it:
```python
class FakeNotifier(Notifier):
    def __init__(self):
        self.sent = []
    def send(self, message):
        self.sent.append(message)     # records instead of emailing anyone
        return "ok"

fake = FakeNotifier()
OrderService(fake).place_order(42)
assert fake.sent == ["Order 42 placed"]
```
That's exactly **Daily Check Q9**, and your answer is correct. The full version: with an injected dependency, tests (1) send no real emails or SMS, (2) can **assert on what was sent**, and (3) can simulate failures (a notifier that raises) to test error handling. As a bonus, switching from SendGrid to SES later doesn't touch `OrderService` at all.

**Cart bug hunt (Ex 5)** ✅ explanation. It prints `['book']` (one list), not "book" for both. Your fix has the `history`-style bug (passing `items` leaves `self.items` unset).

### Q7 — `@classmethod` vs `@staticmethod`, made concrete
Ask one question: **what does the method need access to?**

| Needs… | Use | First parameter |
|---|---|---|
| this object's data (`self.balance`) | regular method | `self` |
| the **class itself**, usually to *create* an object | `@classmethod` | `cls` |
| nothing from the class or object; just logically belongs here | `@staticmethod` | none |

```python
class User:
    def __init__(self, email: str, name: str):
        self.email, self.name = email, name

    @classmethod
    def from_json(cls, payload: dict):          # alternative constructor: builds a User from an API body
        return cls(payload["email"], payload["name"])

    @staticmethod
    def is_valid_email(email: str) -> bool:     # pure helper: no self, no cls needed
        return "@" in email and "." in email.split("@")[-1]

user = User.from_json({"email": "a@x.com", "name": "Asha"})
User.is_valid_email("bad")                       # False — called without any User existing
```
**Why `cls` instead of hardcoding `User(...)`:** if `AdminUser(User)` calls `AdminUser.from_json(...)`, `cls` is `AdminUser`, so you get an `AdminUser` back. Hardcoding `User(...)` would break that. Real examples: `datetime.fromtimestamp()`, `dict.fromkeys()`, `int.from_bytes()` are all classmethods. Your `BankAccount.from_dollars` is one too, so you've already written one correctly in shape.

---

## 🟢 6. LeetCode

| # | Verdict | Notes |
|---|---|---|
| 1 Two Sum | ✅ | Clean complement lookup. |
| 49 Group Anagrams | ✅ | Approach 3 (`ord(ch) - ord('a')`) is the idiomatic version. 🟡 Approach 1 complexity comment says O(n log k); it's **O(n · k log k)**, since each of the n words is sorted. (Your Daily Check Q4 answer had it right.) |
| 128 Longest Consecutive ⭐ | ✅ | Correct, with a correct O(n) argument (each number visited once across all while loops). That's the key insight, and you explained it. `while seq <= n` is an unusual guard; `while j + 1 in num_set:` is simpler. |
| 217 Contains Duplicate | ✅ | **Your question "why does Approach 1 exit earlier?":** it `return`s the moment it finds the first duplicate. For `[1, 1, 2, …1M items]` it stops after 2 elements. `set(nums)` always processes **all** n elements before comparing lengths. Same worst case O(n), but much better best/typical case. |
| 232 Queue via Stacks | ✅ correct, 🟡 not optimal | See below. |
| 238 Product Except Self ⭐ | ✅ Excellent | O(1) extra space, and you knew the output array isn't counted. Remove the `len == 0 / 1` branches: they return an `int` instead of a list (wrong type), and the constraints guarantee n ≥ 2. |
| 242 Valid Anagram | ✅ | 🟡 Counter isn't "faster in Big-O"; both are O(n). Counter is implemented in C, so it's a constant factor faster. The *early exit* here is your `len(s) != len(t)` check, which you did add. Unicode follow-up ✅: a dict handles any character, while a fixed `[0] * 26` array would break. Space is O(1) for lowercase letters only (at most 26 keys), O(k) for k distinct Unicode characters. |
| 268 Missing Number (extra) | ✅ | 4 approaches, nice. Bonus: XOR all indices and values; pairs cancel, leaving the missing number. |
| 303 Range Sum (extra) | ✅ | 🟡 Delete the stale bottom comment (it describes the old approach). Cleaner: `prefix = [0]` + running sums, then `sumRange = prefix[r+1] - prefix[l]`, so there's no need to keep `self.nums`. |
| 347 Top K ⭐ | ✅ | 🟡 Complexity is **O(n)**, not O(n·u). The walk visits n+1 buckets, and *all* buckets together hold u ≤ n items total, so it's O(n + u) = O(n). When analyzing nested loops, count **total** inner work across the whole run, not "outer × max inner" (same idea as 128). |
| 380 Insert/Delete/GetRandom (extra) | ✅ Excellent | Swap-with-last + pop is the textbook trick, and you implemented it cleanly. Edge case worth noting: removing the *last* element (swaps with itself) works with your ordering. |
| 705 / 706 HashSet/Map (extra) | 🟡 Accepted, but O(n) | These problems *are* the HashMap exercise. A list scan defeats the purpose. Port your rebuilt chained HashMap into them. Also, `self.hashset.remove(i)` inside `for i in self.hashset` mutates a list while iterating it, which skips elements in general. |
| 1603 Parking (extra) | ✅ | Shorter: `self.slots = [0, big, medium, small]`, then `if self.slots[carType] == 0: return False`. Data instead of if/elif chains. |
| 1656 Ordered Stream (extra) | ✅ | Pointer approach is right. 🟡 Complexity: one insert can be O(n), but the pointer **only moves forward**, so all inserts together do O(n) total, which is **amortized O(1)** per insert. Same reasoning as HashMap resizing. |
| 1512 / 771 re-solves | ✅ | 1512 now uses c·(c−1)/2 ✅. 771 complexity should be **O(n + m)** (building the set is O(m)). |
| 1365 | 🟡 | Approach 3 comment still says **O(n)**. It's **O(n log n)** because of `sorted()`. That was flagged in the Day 2 review, so please fix it this time. |

### LC 232 — the amortized O(1) version (you asked for review)
Your version moves **everything back and forth on every pop/peek** → O(n) each. Key insight: once elements are moved to the second stack, they're already in queue order. **Leave them there**, and only refill when it's empty.
```python
class MyQueue:
    def __init__(self):
        self._in, self._out = [], []

    def push(self, x):
        self._in.append(x)                    # O(1)

    def _shift(self):
        if not self._out:                     # refill ONLY when empty
            while self._in:
                self._out.append(self._in.pop())

    def pop(self):
        self._shift()
        return self._out.pop()

    def peek(self):
        self._shift()
        return self._out[-1]

    def empty(self):
        return not self._in and not self._out
```
**Why amortized O(1):** each element is pushed to `_in` once, moved to `_out` once, and popped once. That's 3 operations per element over its whole life, no matter how calls interleave. ⚠️ Your `empty()` only checks `s1`; in the 2-stack design you must check both.

### About reading solutions for 128, 347 (bucket) and 380
That's the right call when stuck. **Re-solve all three from scratch on Day 5's review set without looking.** Reading a solution only counts once you can reproduce it cold a few days later.

---

## ✅ Daily Check

| Q | Verdict | Notes |
|---|---|---|
| 1 | ✅ | Good walkthrough. Precise detail: lookup also **compares the key** (`==`) after finding the slot, which is how two colliding keys are told apart. |
| 2 | ✅ | |
| 3 | ✅ Perfect | `[3,3], target 6` is exactly the right example. |
| 4 | ✅ | Correct for both keys. |
| 5 | ✅ | Clear. The core reason in one line: frequencies are bounded by n, so they can be used as **array indices**, and indexing doesn't need comparisons. |
| 6 | ✅ | Good example. |
| 7 | ❌ → see §5 | |
| 8 | 🟡 | `__repr__`/`__str__` ✅. The `__hash__` reason is wrong: it's not "to avoid collisions". It's to keep the rule **equal objects must have equal hashes**. The default `__hash__` is based on object identity, so two equal-by-value objects would get *different* hashes, and dicts and sets would treat them as different keys. Python sets `__hash__ = None` so you're forced to define a consistent one. |
| 9 | ✅ | Your last line is correct; see §5 for the full version. |
| C1–C4 | ✅ | C2 wording: the inner loop runs **log n** times every iteration (it depends on n, not on j's final value). C4: exact count is 10 · n(n+1)/2, still O(n²). Your closures file ✅, with an excellent late-binding explanation. The sort task asked for **two separate** sorts: `sorted(words, key=str.lower)` and `sorted(words, key=len, reverse=True)`. |

---

## 🔧 Git & repo housekeeping

Your commit history is good: several focused commits per day with descriptive messages. That's exactly how engineers work. A few fixes:

```bash
# 1. Keep course docs separate from your code
mkdir -p docs/lessons docs/reviews notes
git mv week01/Day_01/00_Roadmap.md docs/
git mv week01/Day_0*/Day0*_Lesson.md docs/lessons/
git mv week01/Day_0*/Day0*_Review.md docs/reviews/
git mv week01/Day_03/*.docx notes/
git commit -m "Move lessons, reviews and study notes into docs/ and notes/"

# 2. Apply today's fixes as separate commits
git commit -am "Rebuild HashMap with chaining and correct resize"
git commit -am "Cart: compute totals on demand, fix discount validation"
git commit -am "Fix BankAccount validation, Stack and Point bugs, add tests"
git push
```
- **README progress table** stops at Day 2. Add Day 3 (your README is the first thing recruiters see).
- `771_Jewels_and_stones.py` → `0771_...` so it sorts with the rest.
- `.docx` notes are fine to keep, but Markdown (`.md`) renders on GitHub and diffs cleanly. Consider it for future notes.
