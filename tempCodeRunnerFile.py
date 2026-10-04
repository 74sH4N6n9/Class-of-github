Num1=23
Num2=26
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
sum=num1+num2
Sum=Num1+Num2
print(f"The sum of {num1} and {num2} is {sum} and sum of {Num1} and {Num2} is {Sum}")
print(f"The type of {num1} is {type(num1)}")
print(f"The type of {num2} is {type(num2)}")
print(f"The type of {sum} is {type(sum)}")
print(f"The type of {Sum} is {type(Sum)}")


# True and False value
# if and is used then it returns False, if both are True then it returns True
# If or is used then it returns True if any one is True if not is used then it returns opposite value of the boolean value
print(6 and 7)
print(0 and "")
print(6 or 7)
print(ord('😊'))
print(0 and "")
print(ord('a'))
print(chr(128522))

print("Hello \"hello\"") # to add quote inside print

a= [1,2,3]
b= [1,2,3]
c=a
print(a is b) #false
print( a is c) #true
print(a == b) #true
print(id(a))
print(id(b))
print(id(c))