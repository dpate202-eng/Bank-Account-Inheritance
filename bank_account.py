# bank_account.py

class BankAccount:
    bank_title = "First National Python Bank"

    def __init__(self, customer_name, current_balance, minimum_balance,
                 account_number, routing_number):

        self.customer_name = customer_name
        self._current_balance = current_balance  # protected
        self._minimum_balance = minimum_balance  # protected
        self.__account_number = account_number  # private
        self.__routing_number = routing_number  # private

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self._current_balance += amount
            print(f"{self.customer_name} deposited ${amount}")
        else:
            print("Invalid deposit amount")

    # Withdraw method
    def withdraw(self, amount):
        if self._current_balance - amount >= self._minimum_balance:
            self._current_balance -= amount
            print(f"{self.customer_name} withdrew ${amount}")
        else:
            print("Withdrawal denied: below minimum balance")

    # Getter for private account number
    def get_account_number(self):
        return self.__account_number

    # Getter for private routing number
    def get_routing_number(self):
        return self.__routing_number

    def display_balance(self):
        print(f"{self.customer_name}'s Balance: ${self._current_balance}")