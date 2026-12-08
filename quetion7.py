
print("Dictionaries Method: ")

list1 = [
    {"Name": "Prince", "course": "Python", "Fee": 5000},
    {"Name": "Prince", "course": "Python", "Fee": 5000},
    {"Name": "Prince", "course": "Python", "Fee": 5000}
]

for i in list1:
    print(f"Name: {i['Name']} | Course: {i['course']} | Fee: {i['Fee']}")
