# numbers=[]
# for m in range(5):
#     num=int(input(f"enter a number{m+1} :"))
#     numbers.append(num)
# maximum=[]
# minimum=[]
# maximum=max(numbers)
# minimum=min(numbers)
# print(numbers)
# print("maximum number:",maximum)
# print("minimum number:",minimum)

# is_palindrone=str(input(f'enter the palindrone text:'))
# if is_palindrone==is_palindrone[::-1]:
#     print(True)
# else:
#     print(False)
# text=str(input(f'enter the palindrone text:'))
# def is_palindrone(text):
#     return text==text[::-1]
# print(is_palindrone(text))
# a=2
# b=5
# def add():
#     return a*b
# print(add())
# age=9
# while age<=8:
#     print("correct")
#     age+=1

# x=7
# while x<12:
#     print(x)
#     x+=1
    
# def my_grade(a,b,c):
#     print(a,b,c)
# print(my_grade(b=2,a=5,c=7))

# def my_function(**cars):
#     print(cars["a"])
# (my_function(a='toyota',b='benz',c='bmw'))

# digits=[45,7,9,10,56]
# solution=[m**2 for m in digits if m<50]
# print(solution) 


# file=open("my diary.txt","x")
# print(file.create())
# close()
# file=open("my life.txt","w")
# print(file.write('My name is caroline, I live at zone 11 area at osogbo in osun state'))
# print(file.write('I am a lady that appreciate my peace, all through my life, God has been God.'))
# print(file.write("I have 2 siblings named Roseline and Josephine"))

# print(file.write('All i see is grace'))
# file.close

# with open("my life.txt","r")as f:
#     print(f.read(2))

# import os
# # os.remove("my life.text")
# if os.path.exists("my life.text"):
#     os.remove("my life.text")
# else:
#     print("doesnt exist")

# file=open("my life.txt","a")
# print(file.write("i love to sleep"))
# file.close()

# # append_file=open("demo.txt","a")
# # print(append_file.write("i love to sleep"))
# # append_file.close()
# write_file=open("demofile.txt","w")
# write_file.write("1234")
# write_file.close
# import os

# with open("demo.txt","r")as f:
#     print(f.read(2))
#     print(f.readline())

# with open("demofiles.txt","x")as new_file:
#     print(new_file)

# os.remove("demofiles.txt")
# if os.path.exists("demofile.txt"):
#     os.remove("demofile.txt")
# else:
#     print("doesnt exist")
# import random
# # sol=random.randint(1,100)
# # print(sol)

# sol=random.randint(0,20)
# guess_number=12
# if(sol==guess_number):
#     print("You win!")
# else:
#     print("you lose,try again later")
# print(sol)
import random
# attempt=0
# while True :
#     attempt+=1
user_guess_number=[]
for m in range(2):
   y=int(input(f'enter a mumber{m+1}:'))
   user_guess_number.append(y)
computer_number=[]
for n in range (2):
    comp=random.randint(0,20)
    computer_number.append(comp)
    print("user number:",user_guess_number)
    print("computer number:",computer_number)
    if (user_guess_number==computer_number):
     print(f"You win! it took you{attempt}attempt(s).")
else:
    print("you lose,try again later")






















