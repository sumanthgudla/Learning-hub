def BeforeMessage(func):
    def wrapper(*a):
        print("before decorator")
        func(*a)
    return wrapper



@BeforeMessage
def message(name):
    print("Hello"+name)
    
message("Sumanth")