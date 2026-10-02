# This is for single line comment
""" This is for multi line comment in windows shift + alt + a and for mac shift + option + a"""
name= input("Enter your name: ")
age = int(input("Enter your age: "))
address = input("Enter your address: ")
 #These three lines are for f string formatting in python 3.6 and above
print (f"My name is {name}")     
print (f"I am {age} years old")
print(f"I live in {address}")
# This is for concate method of printing in python
print("My name is "+ name + "and I am " + str(age) + " years old"+"and I live in " + address) 

# This is for old method of printing in python or formatting method of printing in python
print("My name is %s, age is %d and I live in %s " % (name, age,address))

#This is the updat
print ("My name is {0} and age is {1} and I live in {2}".format(name,age,address))