#Arithmatic operator
print(3+6)#9 + is for addition
print(3-6)#-3  - is for subtraction
print(3*6)#18 * is for multiplication
print(3**2)#9 ** is for power or exponentiation
#always / returns float value
print(3/6)#0.5 / is for division
#// returns integer value
print(3//6)#0 // is for floor division
print(3%6)#3 % is for modulus or remainder

#Comparison operator
print("apple">"banana")#False > is for greater than
print(3<6)#True < is for less than
print("Python"== "python")#False == is for equal to
print(3!=6)#True != is for not equal to
print(3>=6)#False >= is for greater than or equal to
print(3<=6)#True <= is for less than or equal to

#Assignment operator
a= 10 # = is for assigning value to variable
print(a)#10
a+= 5 # a= a+5 += is for add assign operator
print(a)#15
a-= 3 # a= a-3 -= is for subtract assign operator
print(a)#12
a*= 2 # a= a*2 *= is for multiply assign operator
print(a)#24
a/= 4 # a= a/4 /= is for divide assign operator
print(a)#6.0
a//= 2 # a= a//2 //= is for floor divide assign operator
print(a)#3.0
a%= 2 # a= a%2 %= is for modulus assign operator
print(a)#1.0
a**= 3 # a= a**3 **= is for exponentiation assign operator
print(a)#1.0

#Logical operator
#falsy values are returned first and if all variables have truthy values, the last one is returned
print(0 and 6)#0 and is for logical and operator
#truthy values are returned first and if all variables have falsy values, the last one is returned
print(3 or 6)#3 or is for logical or operator
#not always returns opposite value of the boolean value
print(not("hello"))#False not is for logical not operator

#Bitwise operator
#first convert the number to binary and then perform the operation and then convert it back to decimal
print(5 & 3)#1 & is for bitwise and operator
print(5 | 3)#7 | is for bitwise or operator
print(5 ^ 3)#6 ^ is for bitwise xor operator
print(~5)#-6 ~ is for bitwise not operator where the complement of the number is returned or -(n+1) is returned where n is the number
print(5 << 2)#20 << is for left shift operator where the number is multiplied by 2 to the power of n where n is the number of bits to be shifted
print(5 >> 2)#1 >> is for right shift operator where the number is divided by 2 to the power of n where n is the number of bits to be shifted

#Membership operator
a= [1,2,3]
print(3 in a)#True in is for membership operator where it checks if the value is present in the list or not
print(6 not in a)#True not in is for membership operator where it checks if the value is not present in the list or not

#Identity operator
# is checks if both variables refer to the same object whereas == checks if both variables have the same value
a= ["apple","banana","mango"]
b= ["apple","banana","mango"]
print(a is b)#False is is for identity operator where it checks if both variables refer to the same object
print(a is not b)#True is not is for identity operator where it checks if both variables refer to different objects