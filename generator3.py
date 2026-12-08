def my_generator():
    yield 10
    yield 20
    yield 30

g = my_generator()

print(next(g))
print(next(g))
print(next(g))