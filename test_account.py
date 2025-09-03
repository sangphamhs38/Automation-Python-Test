import pytest
from Main_Bank_VersionX import Account
from Bank import Bank
from unittest.mock import patch

@pytest.fixture
def init_account():
    account = Account('test', '123', 500)
    return account
@pytest.fixture
def joe_account():
    return Account("Joe", "123", 500)

@pytest.fixture
def mary_account():
    return Account("Mary", "456", 1000)
def test_positive(init_account):
    assert init_account.show() > 0

# Test case for deposit method
def test_deposit(joe_account):
    joe_account.deposit(100)
    assert joe_account.balance == 600

# Test case for withdraw method
def test_withdraw(joe_account):
    joe_account.withdraw(200)
    assert joe_account.balance == 300
# Test case for positive balance
def test_positive(init_account):
    assert init_account.show() > 0
# Test case for insufficient funds in withdraw method

def test_withdraw_insufficient_funds():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    withdrawal_amount = 550
    account.withdraw(withdrawal_amount)
    assert account.balance <= 0


# Test case for overdraft protection in withdraw method
def test_withdraw_overdraft_protection():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    withdrawal_amount = 700
    account.withdraw(withdrawal_amount)
    assert account.balance < 0

# Test case for multiple account objects
def test_multiple_accounts(joe_account, mary_account):
    assert joe_account.name == "Joe"
    assert joe_account.password == "123"
    assert joe_account.balance == 500
    assert mary_account.name == "Mary"
    assert mary_account.password == "456"
    assert mary_account.balance == 1000
    joe_account.deposit(100)
    assert joe_account.balance == 600
    mary_account.deposit(2000)
    assert mary_account.balance == 3000

def test_valid_withdrawal(joe_account):
    initial_balance = joe_account.balance
    withdrawal_amount = 200
    joe_account.withdraw(withdrawal_amount)
    assert joe_account.balance == initial_balance - withdrawal_amount





def test_withdraw_entire_balance():
    with patch('Main_Bank_VersionX.Account.withdraw') as mock_withdraw:
        result = test_withdraw_entire_balance()
        mock_withdraw.assert_called_once_with(500)
        assert result == 0

# Test case for withdrawing the entire balance
def test_withdraw_entire_balance(joe_account):
    initial_balance = joe_account.balance
    joe_account.withdraw(initial_balance)
    assert joe_account.balance == 0



    

# Test case for withdrawing from an account with zero balance
def test_withdraw_zero_balance():
    account = Account("Joe", "123", 0)
    initial_balance = account.balance
    account.withdraw(100)
    assert account.balance < initial_balance

# Test case for initializing an account
def test_initialize_account():
    account = Account("Joe", "123", 500)
    assert account.name == "Joe"
    assert account.password == "123"
    assert account.balance == 500


# Test case for withdrawing from one account and depositing into another
def test_withdraw_and_deposit():
    joes_account = Account("Joe", "123", 500)
    marys_account = Account("Mary", "456", 1000)
    withdrawal_amount = 200
    joes_account.withdraw(withdrawal_amount)
    marys_account.deposit(withdrawal_amount)
    assert joes_account.balance == 300
    assert marys_account.balance == 1200
    
# Test case for depositing a valid amount
def test_valid_deposit():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    deposit_amount = 200
    account.deposit(deposit_amount)
    assert account.balance == initial_balance + deposit_amount

# Test case for checking account balance
def test_check_account_balance():
    account = Account("John", "password", 1000)
    current_balance = account.show()
    assert current_balance == account.balance

# Test case for depositing cash into the account
def test_deposit_into_account():
    account = Account("John", "password", 1000)
    deposit_amount = 300
    account.deposit(deposit_amount)
    assert account.balance == 1300

# Test case for withdrawing a negative amount (invalid withdrawal)
def test_invalid_withdrawal():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    account.withdraw(-50)
    assert account.balance >= initial_balance

# Test case for withdrawing more than the balance (should have no effect)
def test_withdraw_more_than_balance():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    withdrawal_amount = 1000
    account.withdraw(withdrawal_amount)
    assert account.balance <= initial_balance

def test_negative_balance_withdrawal():
    account = Account("Joe", "123", 100)
    withdrawal_amount = 200
    account.withdraw(withdrawal_amount)
    assert account.balance < 0

def test_invalid_deposit():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    account.deposit(-50)
    assert account.balance <= initial_balance

def test_decimal_transactions():
    account = Account("Joe", "123", 500)
    deposit_amount = 75.50
    withdrawal_amount = 30.25
    account.deposit(deposit_amount)
    assert account.balance == 575.50
    account.withdraw(withdrawal_amount)
    assert account.balance == 545.25

def test_balance_consistency():
    account = Account("Joe", "123", 500)
    initial_balance = account.balance
    account.deposit(100)
    account.withdraw(50)
    account.deposit(200)
    account.withdraw(75)
    assert account.balance == initial_balance + 100 - 50 + 200 - 75

def test_account_details_after_transactions():
    account = Account("Joe", "123", 500)
    account.deposit(100)
    account.withdraw(50)
    assert account.name == "Joe"
    assert account.password == "123"
    assert account.balance == 550

def test_insufficient_funds_withdrawal():
    account = Account("Joe", "123", 100)
    withdrawal_amount = 150
    account.withdraw(withdrawal_amount)
    assert account.balance <= 100

def test_check_wrong_password():
    account = Account("Joe", "123", 500)
    assert account.password!="456"


# Run the test cases
if __name__ == "__main__":
    pytest.main()
