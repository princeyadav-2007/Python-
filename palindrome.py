word = input("Enter word and check palidrome")
palindrome = word[::-1]
if word == palindrome:
    print("This word is a palindrome")
else:
    print("this word is not a palidrome")
