# checking_account.py

from bank_account import BankAccount


class CheckingAccount(BankAccount):

    def __init__(self, customer_name, current_balance, minimum_balance,
                 account_number, routing_number, transfer_limit):

        super().__init__(customer_name, current_balance,
                         minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit

    # Transfer method with limitation
    def transfer(self, amount):
        if amount > self.transfer_limit:
            print("Transfer denied: exceeds transfer limit")
        elif self._current_balance - amount >= self._minimum_balance:
            self._current_balance -= amount
            print(f"Transferred ${amount}")
        else:
            print("Transfer denied: insufficient funds")