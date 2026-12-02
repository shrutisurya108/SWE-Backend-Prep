# Implementation from Day_03 review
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


keyboard = Product("KB-1", "Mechanical Keyboard", 8999)
mouse = Product("MS-1", "Wireless Mouse", 2499)
cable = Product("CB-1", "USB-C Cable", 999)

cart = Cart()
cart.add(keyboard)
cart.add(mouse, 2)
cart.add(cable, 3)
cart.add(mouse)                         # merges → mouse qty 3
print(len(cart))
print(format_money(cart.subtotal_cents()))
cart.apply(PercentOff(10))
print(format_money(cart.total_cents()))
cart.remove("CB-1")
print(cart)
cart.apply(FlatOff(50_000))
print(format_money(cart.total_cents()))
print(mouse == Product("MS-1", "Mouse v2", 1999), len({mouse, Product("MS-1", "x", 1)}))

for bad in (lambda: Product("X", "x", 0), lambda: cart.add(mouse, 0), lambda: cart.remove("NOPE")):
    try:
        bad()
    except (ValueError, KeyError) as e:
        print(type(e).__name__, e)

# Expected output:

# 7
# $194.93
# $175.44
# Cart(lines=2, items=4, total=$148.47)
# $0.00
# True 1
# ValueError price must be positive
# ValueError qty must be positive
# KeyError 'NOPE'

exit() # Just to ensure program runs only till here for this script.


# My orginal implementation
"""
🛠️ Mini Project · Shopping Cart (LLD)

This is a classic low-level design interview question. Money is stored in integer cents (Day 1 lesson!).

Classes to build:

Class	Responsibilities
Product(sku, name, price_cents)	ValueError if price ≤ 0. __eq__/__hash__ by sku. __repr__
Discount (ABC)	abstract amount_off(subtotal_cents) -> int
PercentOff(percent)	ValueError unless 0 < percent ≤ 100. Discount = subtotal * percent // 100
FlatOff(cents)	discount = cents, but never more than the subtotal (total can't go negative)
Cart	stores lines in a dict keyed by sku (why? Big-O!). add(product, qty=1) merges into an existing line;
        remove(sku) raises KeyError if absent; __len__ = total item count; subtotal_cents();
        apply(discount) (one discount at a time, replaces previous); total_cents(); __repr__

Also write a helper format_money(cents: int) -> str (19493 → "$194.93", 5 → "$0.05", 123456789 → "$1,234,567.89").
Don't use float. Hint: // and % by 100.

Driver code (paste at the bottom):

python
keyboard = Product("KB-1", "Mechanical Keyboard", 8999)
mouse = Product("MS-1", "Wireless Mouse", 2499)
cable = Product("CB-1", "USB-C Cable", 999)

cart = Cart()
cart.add(keyboard)
cart.add(mouse, 2)
cart.add(cable, 3)
cart.add(mouse)                         # merges → mouse qty 3
print(len(cart))
print(format_money(cart.subtotal_cents()))
cart.apply(PercentOff(10))
print(format_money(cart.total_cents()))
cart.remove("CB-1")
print(cart)
cart.apply(FlatOff(50_000))
print(format_money(cart.total_cents()))
print(mouse == Product("MS-1", "Mouse v2", 1999), len({mouse, Product("MS-1", "x", 1)}))

for bad in (lambda: Product("X", "x", 0), lambda: cart.add(mouse, 0), lambda: cart.remove("NOPE")):
    try:
        bad()
    except (ValueError, KeyError) as e:
        print(type(e).__name__, e)

Expected output:

7
$194.93
$175.44
Cart(lines=2, items=4, total=$148.47)
$0.00
True 1
ValueError price must be positive
ValueError qty must be positive
KeyError 'NOPE'

Stretch: add MinSpend(threshold_cents, inner_discount), which applies inner_discount only if the subtotal ≥ threshold.
This is composition (a discount that has a discount). Explain in a comment why that beats making it a subclass.
"""

from abc import ABC, abstractmethod

def format_money(amount):
    pass
    dollars = amount//100
    cents = amount%100
    if cents<10:
        cents = f"0{(cents)}"
    money = f"${dollars}.{cents}"
    return money

class Product:
    def __init__(self, sku, name, price_cents):
        self.sku = sku
        self.name = name
        self.price_cents = price_cents

    @property
    def price_cents(self):
        return self._price_cents
    @price_cents.setter
    def price_cents(self, price_cents):
        if price_cents <= 0:
            raise ValueError("price must be positive!")
        else:
            self._price_cents = price_cents

    def __eq__(self, other_product):
        if not isinstance(other_product, Product):
            return NotImplemented
        return self.sku == other_product.sku

    def __hash__(self):
        return hash(self.sku)

    def __repr__(self):
        return f"{type(self).__name__}, sku={self.sku}!r, name={self.name}, price_cents={self.price_cents}!r"

class Discount(ABC):
    @abstractmethod
    def amount_off(self, subtotal_cents):
        raise NotImplementedError

class PercentOff(Discount):
    def __init__(self, percent):
        self.percent = percent

    @property
    def percent(self):
        return self._percent

    @percent.setter
    def percent(self, percent):
        if percent <= 0 or percent > 100:
            raise ValueError("Percent should be between 0 and 100!")
        else:
            self._percent = percent

    def amount_off(self, subtotal_cents):
        return subtotal_cents * self.percent // 100

class FlatOff(Discount):
    def __init__(self, cents):
        if cents < 0:
            raise ValueError("FlatOff amount must be positive!")
        self.cents = cents

    def amount_off(self, subtotal_cents):
        if subtotal_cents >= self.cents:
            return self.cents
        else:
            return subtotal_cents

class MinSpend(Discount):
    def __init__(self, threshold_cents, inner_discount):
        self.threshold_cents = threshold_cents
        self.inner_discount = inner_discount

    def amount_off(self, subtotal_cents):
        if subtotal_cents >= self.threshold_cents:
            return self.inner_discount.amount_off(subtotal_cents)
        else:
            return 0

class Cart:
    def __init__(self):
        self.cart = {}
        self._total_cents = 0
        self._subtotal = 0
        self.applied_discount = None

    def add(self, product, qty=1):
        if qty < 1:
            raise ValueError("qty must be positive!")
        if self.cart.get(product.sku):
            self.cart[product.sku][1] += qty
        else:
            self.cart[product.sku] = [product, qty]

    def remove(self, sku):
        self.cart.pop(sku)
        if self.applied_discount:
            self.apply(self.applied_discount)

    def __len__(self):
        len=0
        for item in self.cart.values():
            len += item[1]
        return len

    @property
    def subtotal(self):
        sumt = 0
        for item in self.cart.values():
            sumt += item[0].price_cents * item[1]
        self._total_cents = sumt
        self._subtotal = sumt
        return self._subtotal

    @subtotal.setter
    def subtotal(self, new_val):
        self._subtotal = new_val

    def apply(self, discount):
        self.applied_discount = discount
        amount_to_be_deducted = discount.amount_off(self.subtotal)
        original_val = self.subtotal
        self._total_cents = original_val - amount_to_be_deducted

    def subtotal_cents(self):
        return self.subtotal

    def total_cents(self):
        return self._total_cents

    def __repr__(self):
        return f"{type(self).__name__} (lines={len(list(self.cart.keys()))}, items={self.__len__()}, sub_total={format_money(self.total_cents())}, total={format_money(self.subtotal)})"



keyboard = Product("KB-1", "Mechanical Keyboard", 8999)
mouse = Product("MS-1", "Wireless Mouse", 2499)
cable = Product("CB-1", "USB-C Cable", 999)

cart = Cart()
cart.add(keyboard)
print(cart)
cart.add(mouse, 2)
cart.add(cable, 3)
cart.add(mouse)                         # merges → mouse qty 3
print(len(cart))
print(format_money(cart.subtotal_cents()))
cart.apply(PercentOff(10))
print(format_money(cart.total_cents()))
cart.remove("CB-1")
print(cart)
cart.apply(FlatOff(50_000))
print(format_money(cart.total_cents()))
print(mouse == Product("MS-1", "Mouse v2", 1999), len({mouse, Product("MS-1", "x", 1)}))

for bad in (lambda: Product("X", "x", 0), lambda: cart.add(mouse, 0), lambda: cart.remove("NOPE")):
    try:
        bad()
    except (ValueError, KeyError) as e:
        print(type(e).__name__, e)

# Expected output:

# 7
# $194.93
# $175.44
# Cart(lines=2, items=4, total=$148.47)
# $0.00
# True 1
# ValueError price must be positive
# ValueError qty must be positive
# KeyError 'NOPE'
discount2 = PercentOff(1)
cart.apply(MinSpend(200, discount2))
print(cart)
# Result: Cart (lines=2, items=4, sub_total=$163.32, total=$164.96)