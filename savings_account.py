# savings_account.py

from bank_account import BankAccount


class SavingsAccount(BankAccount):

    def __init__(self, customer_name, current_balance, minimum_balance,
                 account_number, routing_number, interest_rate):
        super().__init__(customer_name, current_balance,
                         minimum_balance, account_number, routing_number)
        self.interest_rate = interest_rate

    # Add interest method
    def add_interest(self):
        interest = self._current_balance * self.interest_rate
        self._current_balance += interest
        print(f"Interest added: ${interest}")