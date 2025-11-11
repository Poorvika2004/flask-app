name ="Poorvika"
age =20
b=False
print(type(name))
print(type (b))
name=input('enter ur name')
print("Hallo",name)
age=bool(input("Enter ur age "))
if age>18 and age <21:
    print("Eligible to vote")
elif age>21:
    print("Eligible for voting and clubing ")
else:
    print("not eligible for voting and clubbing")