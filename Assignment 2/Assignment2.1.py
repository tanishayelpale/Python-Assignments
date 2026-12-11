# Write a program to display :
# Value , 
# Type 
# Memory address for variable using appropriate built-in function

print("Enter value of x is: ")
x = int(input())                                       # Value
print(type(x))                                         # Type 
print(id(x))

print("Enter value of y is: ")                        
y = float(input())                                     # Value 
print(type(y))                                         # Type
print(id(y))

print("Enter value of z is: ")                         
z = str(input())                                       # Value 
print(type(z))                                         # Type
print(id(z))
