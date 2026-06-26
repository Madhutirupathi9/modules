#modules
'''def greetings(name):
    print("welcome",name)'''

'''a=int(input("a value"))
b=int(input("b value"))
print("the sum is",a+b)'''

'''details={"idnos":[10,20,30],
         "names":["harshith","gopi","anand"],
         "marks":[70,80,90]}'''

'''def dummy():
    if __name__=="__main__":
        print("this prigram is run as script")
    else:
        print("this program is run as module")
dummy()'''

#math module
'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,2))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(6.9))
print(math.ceil(0.4))
print(math.floor(4.9))
print(math.factorial(9))'''


'''from math import pi,sqrt,log
print(pi)
print(sqrt(2))
print(log(20))'''

#sys module
'''import sys
print(sys.path)

for i in sys.path:
    print(i)

print(sys.version)'''

#os module
'''import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.mkdir("june26"))
print(os.chdir("C:\\Users\\CDMA\\Destop"))
print(os.listdir())'''

#random module
# To generate random number in python,randing function is used-this function is defined in random module.
# Python defines a set functions that are used to generate or manupliate random numbers through the random module.

#random module
'''import random
a=random.sample(range(10,40),9)
print(a)'''

#randint()
'''import random
a=random.randint(20,50)
print(a)'''

#choice()
'''import random
a=[10,20,30,40,50]
b=random.choice(a)
print(b)'''
#dice code
import random
'''while True:
    a=int(input("enter the roll of dice:"))
    b=random.randint(1,6)
    print(b)
    d=input("Do you want to continue:").lower()
    if d=="yes":
        print(Pass)
    if d=="no":
        print(Stop)'''
#25/06/2026
#calendar module
'''import calendar
year=2026
month=6
print(calendar.month(year,month))'''

'''import calendar
year=2026
print(calendar.calendar(year))'''

'''import calendar
year=int(input("enter the year"))
month=int(input("enter the month"))
print(calendar.month(year,month))'''

'''import calendar
year=int(input("enter the year"))
month=int(input("enter the month"))
print(calendar.month(year,month))'''

#date & time
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)

import time
a=time.time()
print(a)#epoich time

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}-{b.tm_wday},{b.tm_yday}")'''

'''import random,time
for i in range(10):
    a=random.randint(0,10)
    print(a)
    time.sleep(2)'''

#error handling
#syntax error -> compiler error
#runtime error -> during execution time
#logical error -> error in logic(it can't visible)

#syntax error
'''for i in range(10)
print(i)'''

#run_time error
'''a=int(input("a value"))
b=int(input("b vlaue"))
print=(a\\b)'''

#logical error
'''a=10
if a<5:
    print("true")'''

#exception handling
#try-> Instructions from which we are expecting the exceptions.
#except-> Exception is raised in try block.it will be handle by this block.
#else-> optional (no-exceptions)
#finally->(Always)

'''while True:
    try:
        a=int(input("a value"))
        b=int(input("b value"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends........")'''

while True:
    a=int(input("a value"))
    b=int(input("b value"))
    try:
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends........")  



