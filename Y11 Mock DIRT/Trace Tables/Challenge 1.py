def mystery(num):
    x = num
    y = 0
    while x > 0:
        x = x // 10
        y = y + 1
    return y

print(mystery(10))