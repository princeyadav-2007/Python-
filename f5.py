def count(n):
    if n == 100:
        return

    print(n)
    count(n + 1)

count(1)
