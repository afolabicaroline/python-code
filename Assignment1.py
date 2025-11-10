# use type() to check the type of values 10,3.5,"Hello",True
# create a dictionary with the details of your laptop(brand,RAM,storage,OS),Print each key value pair

num=10
num_1=3.5
greetings=("Hello")
Educated=True

print(type(num))
print(type(num_1))
print(type(greetings))
print(type(Educated))

# Dictionary
my_laptop={"brand":"Dell","RAM":"8.00GB","storage":"237GB","OS":21996.1}
print(my_laptop)
print(my_laptop["brand"])
print("brand",":","Dell")
print("RAM",":","8.00GB")
print("storage",":","237GB")
print("OS",":","21996.1")

# python operators
a=7
b=4.5
print(a+b)
print(a*b)
print(a%b)
# logical operators
x= True
y= False

print(x and y)
print(x or y)
print( not x)

# comparision operators
print(a > b)
print(a <= b)
print(a == b)

# assignement operators
print(a % b)
b %= 4

name=(input("whats your name:"))
age=(input("whats your age:"))
print(f"Hello {name}, you are {age} years old.")
#
p=10
u=10
print(p!=u)

print(p/u)

num=int[input("enter a number:")]
if(num%2==0):
    print("yes")
else:
    print("no")