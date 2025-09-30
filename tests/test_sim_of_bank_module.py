# tests/test_bank_account_module.py
import pytest
from decimal import Decimal
from bella.sim_of_bank_module import (
    open_account,
    deposit,
    withdraw,
    apply_interest,
    print_account_info,
)

# ---------- open_account ----------

def test_open_account_ok():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 60)
    assert acc['owner'] == 'Ann'
    assert acc['balance'] == Decimal('100.00')
    assert acc['rate'] == Decimal('0.10')
    assert acc['rating'] == 60
    assert isinstance(acc['history'], list)
    assert acc['history'] == []  # стартовая история пустая в текущей реализации

@pytest.mark.parametrize('owner', ['', None])
def test_open_account_owner_required(owner):
    with pytest.raises(ValueError):
        open_account(owner, Decimal('100'), Decimal('0.05'), 50)

@pytest.mark.parametrize('initial', [Decimal('0'), Decimal('-0.01'), Decimal('-10')])
def test_open_account_balance_must_be_positive(initial):
    with pytest.raises(ValueError):
        open_account('Bob', initial, Decimal('0.05'), 50)


# ---------- deposit ----------

def test_deposit_increases_balance_and_logs():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 60)
    deposit(acc, 'salary', Decimal('50'))
    assert acc['balance'] == Decimal('150.00')
    # формат истории: ['+{amount}', note]
    assert acc['history'][-1] == ['+50', 'salary']

@pytest.mark.parametrize('amount', [Decimal('0'), Decimal('-1')])
def test_deposit_non_positive_amount_raises(amount):
    acc = open_account('Ann', Decimal('100'), Decimal('0.10'), 60)
    with pytest.raises(ValueError):
        deposit(acc, 'invalid', amount)


# ---------- withdraw ----------

def test_withdraw_decreases_balance_and_logs():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 60)
    withdraw(acc, 'atm', Decimal('30'))
    assert acc['balance'] == Decimal('70.00')
    assert acc['history'][-1] == ['-30', 'atm']

def test_withdraw_overdraft_blocked_when_low_rating():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 40)  # rating < 50
    with pytest.raises(ValueError):
        withdraw(acc, 'big purchase', Decimal('150'))

def test_withdraw_overdraft_allowed_when_high_rating():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 80)  # rating >= 50
    withdraw(acc, 'big purchase', Decimal('150'))
    assert acc['balance'] == Decimal('-50.00')
    assert acc['history'][-1] == ['-150', 'big purchase']

@pytest.mark.parametrize('amount', [Decimal('0'), Decimal('-5')])
def test_withdraw_non_positive_amount_raises(amount):
    acc = open_account('Ann', Decimal('100'), Decimal('0.10'), 60)
    with pytest.raises(ValueError):
        withdraw(acc, 'oops', amount)


# ---------- apply_interest ----------

def test_apply_interest_days_must_be_positive():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 60)
    with pytest.raises(ValueError):
        apply_interest(acc, 0, 'zero days')
    with pytest.raises(ValueError):
        apply_interest(acc, -5, 'negative days')

def test_apply_interest_zero_rate_no_change():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.00'), 60)
    history_len = len(acc['history'])
    apply_interest(acc, 30, 'no rate')
    assert acc['balance'] == Decimal('100.00')
    assert len(acc['history']) == history_len

def test_apply_interest_positive_increases_balance_and_logs():
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 60)
    history_len = len(acc['history'])
    apply_interest(acc, 30, 'monthly interest')
    assert acc['balance'] > Decimal('100.00')
    assert len(acc['history']) == history_len + 1
    last = acc['history'][-1]
    assert 'Interest accrued for 30 days' in last[0]
    assert last[1] == 'monthly interest'

def test_apply_interest_missing_rate_key():
    acc = {"owner": "Ann", "balance": Decimal("100.00"), "rating": 60, "history": []}
    # Нет ключа "rate"
    result = apply_interest(acc, 10, "no rate key")
    # Баланс не должен измениться
    assert acc["balance"] == Decimal("100.00")

# ---------- print_account_info ----------

def test_print_account_info_captures_output(capsys):
    acc = open_account('Ann', Decimal('100.00'), Decimal('0.10'), 60)
    deposit(acc, 'topup', Decimal('10'))
    print_account_info(acc)
    out = capsys.readouterr().out
    assert 'Account owner: Ann' in out
    assert 'Balance for today:' in out
    assert 'Rating for today: 60' in out
    assert 'Rate for today: 0.10' in out
    assert "With history:" in out

def test_print_account_info_includes_history_content(capsys):
    acc = open_account("Bob", Decimal("50"), Decimal("0.05"), 60)
    deposit(acc, "salary", Decimal("10"))
    print_account_info(acc)
    out = capsys.readouterr().out
    assert str(acc["history"]) in out

def test_print_account_info_history_label_exact(capsys):
    acc = open_account("Alice", Decimal("200"), Decimal("0.05"), 70)
    print_account_info(acc)
    out = capsys.readouterr().out
    assert "With history:" in out