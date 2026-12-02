# Suggested implementation from Day_03 review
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






# practice exercise - 1: My implementation with corrections
# BankAccount: balance stored as integer cents behind a read-only balance property;
# deposit(cents) and withdraw(cents) raise ValueError for non-positive amounts or insufficient funds;
# keep a history list of ("deposit", 500) tuples (watch the class-attribute trap!); __repr__.
# Add a @classmethod from_dollars(owner, dollars: str) that converts "12.34" to 1234 cents without float (hint: decimal.Decimal, or split on ".").
class BankAccount:
    def __init__(self, owner, balance=0, history=None):
        if balance<0:
            raise ValueError("Opening balance cannot be negative!")
        self.owner = owner
        self._balance = balance
        if history is None:
            self.history = []
        else:
            self.history = history

    @property
    def balance(self):
        return self._balance

    def deposit(self, cents):
        if cents <= 0:
            raise ValueError("Non-positive amount for deposit!")
        self._balance += cents
        self.history.append(("deposit", cents))

    def withdraw(self, cents):
        if cents <= 0:
            raise ValueError("Cannot withdraw negative amount!")
        if cents > self._balance:
            raise ValueError("Insufficient funds!")
        self._balance -= cents
        self.history.append(("withdraw", cents))

    def __repr__(self):
        return f"{type(self).__name__}(owner: {self.owner}, balance: {self.balance}, history: {self.history})"

    @classmethod
    def from_dollars(cls, owner, dollars: str):
        if '.' not in dollars:
            cents = int(dollars)*100
        else:
            if len(dollars.split('.')[1]) == 1:
                dollars = dollars+'0'
            cents = (int("".join(dollars.split('.'))))
        return cls(owner, cents)

a = BankAccount(1, 100)
assert(repr(a)) == "BankAccount(owner: 1, balance: 100, history: [])"
a.deposit(200)
assert(repr(a)) == "BankAccount(owner: 1, balance: 300, history: [('deposit', 200)])"
a.withdraw(150)
assert(repr(a)) == "BankAccount(owner: 1, balance: 150, history: [('deposit', 200), ('withdraw', 150)])"
# a.withdraw(200) # Checked their Value error, showing correctly
# a.deposit(-2)
b = BankAccount.from_dollars(2, "20.00")
assert(repr(b)) == "BankAccount(owner: 2, balance: 2000, history: [])"

assert BankAccount.from_dollars("a", "12.5").balance == 1250
assert BankAccount.from_dollars("a", "0.05").balance == 5