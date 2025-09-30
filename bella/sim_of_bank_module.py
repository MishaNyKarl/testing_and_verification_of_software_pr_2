from decimal import Decimal, getcontext

getcontext().prec = 5

def open_account(owner: str, initial_balance: Decimal, rate, rating):
    if not owner:
        raise ValueError('owner is required')
    balance = initial_balance
    if balance <= Decimal('0'):
        raise ValueError('initial balance must be >= 0')

    account = {
        'owner': owner,
        'balance': balance,
        'rate': rate,
        'rating': rating,
        'history': []
    }
    return account

def deposit(account, note, amount):
    if amount <= Decimal('0'):
        raise ValueError('amount must be >= 0')

    account['balance'] += amount
    account['history'].append([f'+{amount}', note])
    return account

def withdraw(account, note, amount):
    if amount <= Decimal('0'):
        raise ValueError('amount must be >= 0')

    if account['balance'] < amount and account['rating'] < 50:
        raise ValueError('your rate is not so good for overdraft')

    account['balance'] -= amount
    account['history'].append([f'-{amount}', note])
    return account


def apply_interest(account, days, note):
    if days <= 0:
        raise ValueError('days must be >= 0')
    rate = account.get('rate', 0)
    if rate <= 0:
        return

    daily = (Decimal('1') + rate) ** (Decimal(1) / Decimal(365)) - Decimal('1')
    interest = account['balance'] * ((Decimal('1') + daily) ** Decimal(days) - Decimal('1'))
    if interest != 0:
        account['balance'] += interest
        account['history'].append([f'+{interest}. Interest accrued for {days} days', note])
    return account

def print_account_info(account):
    print('Account owner:', account['owner'])
    print('Balance for today:', account['balance'])
    print('Rating for today:', account['rating'])
    print('Rate for today:', account['rate'])
    print('With history:', account['history'])
