def numbers():
    for i in range(1, 11):
        yield i

for num in numbers():
    print(num)