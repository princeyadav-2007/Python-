hindi = float(input("enter marks hindi"))
Math = float(input("enter marks Math"))
english = float(input("enter marks english"))
science = float(input("enter marks science"))
social_science = float(input("enter marks social_science"))
total_marks = hindi+Math+english+science+social_science
avarage = total_marks/5
if(avarage>90):
    print("Grade A+ ",avarage)
elif(avarage>80):
        print("Grade A ",avarage)
elif(avarage>70):
        print("Grade B ",avarage)
elif(avarage>60):
        print("Grade C ",avarage)
elif(avarage>50):
    print("Grade D ",avarage)
elif(avarage>40):
    print("Grade E ",avarage)
else:
    print("fail")
