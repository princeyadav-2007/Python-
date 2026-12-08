name = input("Enter full name: ")

print("First 3 reversed:", name[:3][::-1])

parts = name.split()
last = parts[-1]

print("Last name reversed:", last[::-1])
