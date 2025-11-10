# logical operator

temp=25
if temp > 0 and temp < 30:
    print('the temp is good')
else:
    print('the temp is bad')
    if temp < 0 and temp > 30:
        print('temp is good')
    else:
        print('temp is bad')

score=60
age=16
if score > 50 and age > 15:
    print('perfect')
else:
    print('bad')

complexion=('dark')
name=('carol')

if complexion ==('dark') or name == ('caro'):
   print('accurate')
else:
  print('wrong')

nam=('carol')
print('! nam')

x= True
print(not x)
y=('caro')
print(not y)
# assignment operator

a=20
b=5

print(a:=a+ b)
b%=4
print(b)

score +=8
age +=9

print(score:=score+age)

ade=15
gender=('female')

if not ade is (15) and gender is ('male'):
    print('teen')
else:
    print('wrong')
a+=2
ade%=6
print(a:=a+ade)

#dictionary
#key pair value
data={'name':'carol','state':'ondo'}
print(type(data))
data['name'] =('bolu')
print(data)

# comparision
a=3
b=8
print(a>b)
print(a!=b)

# how to input data
name=(input("whats your name:"))
age=(input("whats your age:"))
if name == "tobi" and age == 10:
    print("boy")
else:
    print("girl")


score=(input("whats your exam score:"))

print(f"i scored{score}")
