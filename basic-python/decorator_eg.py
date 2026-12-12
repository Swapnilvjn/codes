
def decorator(func):
    def inner(*args, **kwargs):
        print("Before calling the function")
        result = func(*args, **kwargs)
        print("After calling the function")
        return result
    return inner

@decorator
def test(a, b):
    print("Inside test function")
    return a + b

print("test=", test(2,3))

