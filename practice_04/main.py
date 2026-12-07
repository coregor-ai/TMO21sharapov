# 1
x = 33


def show():
    x = 23
    print(x)


show()
print(x)

# 23
# 33

# Внутри show() используется локальное x = 23
# Снаружи show() используется внешнее x = 33


# 2
def total(*args):
    return sum(args)


print(total(23, 24, 25))


# 3
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age


print(person(name="Артур", age=19))


# 4
def increase(x):
    return x + 3


def apply(func, value):
    return func(value)


print(apply(increase, 4))


# 5
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)


countdown(4)
