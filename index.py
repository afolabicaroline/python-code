# DATATYPE
# NUMBER DATA: int,float,complex
# TEXT DATA: str
# BOOLEAN: True, False
# SEQUENTIAL/COLLECTIVE DATATYPE: lst [], tuple (),set{}
# MAPPING : dict{}

# PYTHON OPERATOR
# ARITHMETIC: USED FOR MATHEMATICAL EXPRESSION; +,-,%,*,/
# LOGICAL: AND,NOT,OR: USED FOR CONDITIONAL STATEMENT
# cOMPARISION: OUTPUT(BOOL)->,<,>=,<=,!=,==
# ASSIGNMENT: USED TO ASSIGN VALUE TO VARIBLE
#                             EXCERCISE
int=6
float=34.9
complex=3.9j
print(type(int))
print(type(float))
print(type(complex))
name=('caroline')
print(len(name))
are_you_are_female= ('yes')
are_you_not_male= ('no')
print(bool(are_you_are_female))
print(bool(are_you_not_male))
names=['bolu','grace','glory']
print(type(names))
names.append('joy')

names.append('carol')
print(names)
names.pop(2)
print(names)

states=['ondo','ogun','osun']
states.append('kogi')
print(states)
states.pop(1)
print(states)


states=['ondo','ogun','osun']
states[1]= ('kogi')
print(states)

data={'name':'carol','age':'3','state':'kogi'}
print(type(data))
data['age']=5
print(data)
print(data['name'])
print(data['age'])
data={'name':'carol','age':'3','state':'kogi'}
data['name']=('ope')
print(data)
#operators
p=10
u=10
print(p-u)
print(p/u)
print(p%u)
if p>u and p%u==9:
    print('accurate')
else:
    print('wrong')
if p>u or p%u==10:
    print('accurate')
else:
    print('wrong')
if not p>u or p%u==9:
    print('accurate')
else:
    print('wrong')
print(p>=u)
print(p!= u)

name=(input('whats your name:'))
lived=(input('where do you live:'))
print(name)
print(lived)
print(f'Hello, My name is {'caroline'},i lived at {'abere'}')

state=("ebonyi")
print(f'i am serving in {"state"} state')

name=(input('enter your name'))
age=(input('enter your age'))
print(f'Hello, i am {name},and i am {age} years old.')

state=(input('which state are serving'))
print(f'i am serving in {state} state')