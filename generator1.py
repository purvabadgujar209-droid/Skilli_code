def my_generator():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

for i in my_generator():
    print(i)