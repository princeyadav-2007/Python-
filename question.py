name = input("Enter your Full name")
print(name[:3][::-1])
last_name = name.split()[-1]
print(last_name[::-1])
name = input("Enter your full name: ")

# First 3 letters in reverse
print("First 3 letters reversed:", name[:3][::-1])

# Last name reversed
last_name = name.split()[-1]
print("Last name reversed:", last_name[::-1])

sen = input("enyer any sentance :")
print("Even Position words :",sen[::2])
print("Even Position words :",sen[::-2])


print("---------- Palindrome-----------")
nm = input("Enter palindrome name : ")
lo=nm.lower()
print(lo)
pali = lo[::-1]
if nm == pali:
    print("This name is PALINDROME",pali)
else:
    print("This name is not palindrome :",nm)
