import os

# 2. Custom Insufficient Balance Error
class InsufficientBalanceError(Exception):
    """Exception raised when there are insufficient funds in the account."""
    pass

# 1. BankAccount Class with private balance and logging
class BankAccount:
    def __init__(self, initial_balance=0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.__balance = float(initial_balance)
        self.account_type = "Standard"

    def get_balance(self):
        return self.__balance

    def _set_balance(self, value):
        self.__balance = value

    def log_transaction(self, transaction_type, amount):
        # 4. Append 
        with open('transactions.txt', 'a') as f:
            f.write(f"{self.account_type} Account: {transaction_type} of ₹{amount:.2f}. New Balance: ₹{self.__balance:.2f}\n")

    def deposit(self, amount):
        # 2. Reject zero or negative amounts
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self.log_transaction("Deposit", amount)
        print(f"Successfully deposited ₹{amount:.2f}. Balance is ₹{self.__balance:.2f}.")

    def withdraw(self, amount):
        # 2. Reject zero or negative amounts
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise InsufficientBalanceError(f"Insufficient balance. Cannot withdraw ₹{amount:.2f} (Current: ₹{self.__balance:.2f}).")
        self.__balance -= amount
        self.log_transaction("Withdrawal", amount)
        print(f"Successfully withdrew ₹{amount:.2f}. Balance is ₹{self.__balance:.2f}.")

# 3. SavingsAccount 
class SavingsAccount(BankAccount):
    MIN_BALANCE = 1000.0

    def __init__(self, initial_balance=5000):
        if initial_balance < self.MIN_BALANCE:
            raise ValueError(f"Savings account requires a minimum starting balance of ₹{self.MIN_BALANCE}.")
        super().__init__(initial_balance)
        self.account_type = "Savings"

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        
        if self.get_balance() - amount < self.MIN_BALANCE:
            raise InsufficientBalanceError(
                f"Withdrawal of ₹{amount:.2f} rejected. Savings account must maintain a minimum balance of ₹{self.MIN_BALANCE:.2f}. "
                f"Current balance: ₹{self.get_balance():.2f}. Maximum withdrawable: ₹{self.get_balance() - self.MIN_BALANCE:.2f}."
            )
        super().withdraw(amount)

    
if os.path.exists('transactions.txt'):
    os.remove('transactions.txt')

print("=== Initializing Savings Account with ₹5,000 ===")
account = SavingsAccount(5000)
print(f"Initial balance: ₹{account.get_balance():.2f}\n")

# Test Case 1: Deposit -100
print("--- Test 1: Deposit ₹-100 ---")
try:
    account.deposit(-100)
except ValueError as e:
    print(f"Error expected & caught: {e}\n")

# Test Case 2: Withdraw 4,500 
print("--- Test 2: Withdraw ₹4,500 ---")
try:
    account.withdraw(4500)
except InsufficientBalanceError as e:
    print(f"Error expected & caught: {e}\n")

# Test Case 3: Withdraw 2,000 
print("--- Test 3: Withdraw ₹2,000 ---")
try:
    account.withdraw(2000)
except Exception as e:
    print(f"Unexpected error: {e}\n")

print(f"\nFinal Balance: ₹{account.get_balance():.2f}")

# Display 
print("\n=== contents of transactions.txt ===")
if os.path.exists('transactions.txt'):
    with open('transactions.txt', 'r') as f:
        print(f.read())
else:
    print("No transactions logged.")


#output
#     === Initializing Savings Account with ₹5,000 ===
# Initial balance: ₹5000.00

# --- Test 1: Deposit ₹-100 ---
# Error expected & caught: Deposit amount must be positive.

# --- Test 2: Withdraw ₹4,500 ---
# Error expected & caught: Withdrawal of ₹4500.00 rejected. Savings account must maintain a minimum balance of ₹1000.00. Current balance: ₹5000.00. Maximum withdrawable: ₹4000.00.

# --- Test 3: Withdraw ₹2,000 ---
# Unexpected error: 'charmap' codec can't encode character '\u20b9' in position 31: character maps to <undefined>


# Final Balance: ₹3000.00
