class InsufficientFundsError(Exception):
    pass

def withdraw(bal,amt):
    if amt<=bal:
        bal = bal - amt
        return bal
    else:
        raise InsufficientFundsError('Amount > than balance amount')

bal = int(input('Enter the balance:'))
amt = int(input('Enter the amount to be withdrawn:'))

try:
   balance = withdraw(bal,amt)
   print('Final balance is:',balance)
except InsufficientFundsError as e :
    print(e)
