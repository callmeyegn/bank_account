class BankAccount:
    """کلاس مدیریت حساب بانکی"""

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self._history = []
        # اول حساب را فعال می‌گذاریم تا ثبت موجودی اولیه خطا ندهد
        self.is_active = True
        self.balance = balance
        self.is_active = is_active

    # ---------- موجودی ----------
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    # ---------- عملیات ----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    def close_account(self):
        self.is_active = False

    # ---------- تاریخچه ----------
    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    # ---------- نمایش ----------
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    # ---------- مقایسه ----------
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    # ---------- عملگرهای ریاضی ----------
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance
        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # ---------- تبدیل نوع و وضعیت منطقی ----------
    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    print("--- 1) ساخت حساب ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    print("\n--- 2) عملیات و تاریخچه ---")
    account.deposit(2000)
    account.withdraw(1000)
    account += 500
    print(account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("اولین تراکنش:", account[0])
    print("دومین تراکنش:", account[1])
    try:
        account.withdraw(100000)
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 3) اعتبارسنجی موجودی ---")
    try:
        account.balance = -500
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 4) حساب دوم ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\n--- 5) مقایسه ---")
    print(account == acc2)
    print(account > acc2)

    print("\n--- 6) جمع دو حساب ---")
    acc3 = account + acc2
    print(acc3)

    print("\n--- 7) غیرفعال کردن حساب ---")
    account.close_account()
    try:
        account.deposit(1000)
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 8) تبدیل نوع و وضعیت منطقی ---")
    print(float(account))
    if account:
        print("حساب فعال است و موجودی دارد")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()
