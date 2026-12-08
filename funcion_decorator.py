def name(ser):
    def first():
         print("Prince")
         ser()
         print("Hello")
    return first
     

@name
def nam():
    
    print("welcome")
@name
def ser():
    print("Yadav")

nam()
ser()
def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

@changecase
def otherfunction():
  return "I am speed!"

print(myfunction())
print(otherfunction())

     
