g = (x for x in [1, 2, 3, 4, 5, 6] if x > 3)
print(list(g))


def announce(func):
    def wrapper():
        result = func()
        print("Запуск")
        return result
    return wrapper

@announce
def hello():
    print("Привет!")

hello()
