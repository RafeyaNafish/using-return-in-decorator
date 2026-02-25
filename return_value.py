def deco(func):
    def wrapper():
        return func() + 5
    return wrapper
@deco
def num():
    return 10
print(num())