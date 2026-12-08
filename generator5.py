def square():
    for i in range(1, 6):
        yield i * i

for num in square():
    print(num)