def outer():
    x=20
    def inner():
        nonlocal x
        x=x+20
        print(x)
    return inner

x=outer()
x()


def createaccount():
    initial_balance=1000
    def deposit(amount):
        nonlocal initial_balance
        initial_balance=initial_balance+amount
        print(initial_balance)
    return deposit
x=createaccount()
print(x(500))
print(x(1000))