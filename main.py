# main.py

from savings_account import SavingsAccount
from checking_account import CheckingAccount

def main():

    print("Welcome to First National Python Bank")
    print("-------------------------------------")

    # Create two savings accounts
    savings1 = SavingsAccount("Diya", 1000, 100,
                              "SAV001", "RT001", 0.05)

    savings2 = SavingsAccount("Kenzie", 2000, 200,
                              "SAV002", "RT002", 0.03)

    # Create two checking accounts
    checking1 = CheckingAccount("Litzy", 1500, 100,
                                "CHK001", "RT003", 500)

    checking2 = CheckingAccount("Jasmine", 800, 50,
                                "CHK002", "RT004", 300)

    print("\n--- Scenario: Checking Account Withdrawal ---")
    checking1.withdraw(200)
    checking1.display_balance()

    print("\n--- Scenario: Checking Account Transfer ---")
    checking2.transfer(400)   # exceeds transfer limit
    checking2.transfer(200)
    checking2.display_balance()

    print("\n--- Scenario: Savings Interest ---")
    savings1.add_interest()
    savings1.display_balance()

    savings2.add_interest()
    savings2.display_balance()


if __name__ == "__main__":
    main()