def basicdecorator(func):
    print("before wrapper executed")
    def wrapper():
        res=func()
        return res
    return wrapper
    


@basicdecorator
def TestFunction():
    print("hello world")

TestFunction()