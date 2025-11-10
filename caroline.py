# python data collection (array)

# number data
# text data
# boolean datatype
# sequential/grouped/collective datatype

# list []:orderded,changeable,duplicate
# tuple ():ordered,unchangeable,duplicate
# set {}:unordered,unchangeable,no duplicate
# dictionary {}:ordered,changeable,no duplicate

fruits=["orange","banana","apple","guava","coconut"]
print(type(fruits))
# ADD WATERMELON AND PEA
fruits.append("watermelon")
print(fruits)
# ADD PEA
fruits.append("pea")
print(fruits)
# REMOVE COCONUT
fruits.pop(4)
print(fruits)
# list allows duplication,then add apple again
fruits.append("apple")
print(fruits)
fruits.pop(-1)
print(fruits)
# list allows change,then change apple to cashew
fruits[2]=("cashew")
print(fruits)

# TUPLE
data=("ondo","lagos","osun","rivers",20,30+8j)
print(type(data))

# SET
states={"osun","ebonyi","calabar"}
print(type(states))
print(len(states))
A={1,2,3,9,0}
B={1,2,3}

print(A.intersection(B))
print(B.union(A))

# dictionary
voters_details={"name":"caroline","complexion":"dark","gender":"female"}
print(type(voters_details))
# since dic can be change, change complexion to fair
voters_details["complexion"]=("fair")
print(voters_details)