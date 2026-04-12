print("hello world")
a= "anurag here"
print(a[5])
b = ' is doing nothing'
z = a+b
print(z[2:6])
print(a+b)

print(z)
print(type(z))
 
print(4/2)
print(4//2)


# List

my_list = [1,1.2 , "Anurag" , 'a']
print(my_list[3])

my_list.insert(0,"i addded it in 0 index")

my_list.append(24)
print(my_list)

my_list.append([1,2,3,5])
my_list.extend([1,2,3,5])
print(my_list)

## range(start, stop, step) 
for i in range(10):  
 print(i)

l = list(range(0,10,2))

print(l)
print(l[0:4:1])


### Dictionary

dic = {"name":"anurag","age":[23,24,25]}
print(dic)

dic['name'] = "Shikhar"

print(dic['age'])

dic['country'] = ["India","Australia"]
print(dic['age'][1])


print(dic)


# Sets & Boolean

let_list = [ 1,1,1,1,2,2,2]

set_ex = set(let_list)
print(set_ex)

set_ex.add(5)
print(set_ex)


# Tuples

tuple_ex = ( 1,1,2,"anurag")
print(tuple_ex)
print(tuple_ex[1:3])   


# conditional statements 

a = 8 
b = 90

if a>b :
 print("a is greater")

elif b>a : 
   print( " b is greater ")
 
else : 
    print('none of the case')


for i in range(0,-5 , -1):
 print(i)

for i in 'anurag':
 print(i)

users = list( range(10))

for user in users:
  print(f"this is my user {user}")

i = 0 

while ( i < len(users)) :
  user = users[i]
  print(f"here is {user}")
  i=i+1

import math

print(pow(2,2))
print(math.pow(3,2))


nums = [ i*i for i in range(5)]
print(nums)

names = [ 'ravi' , 'kisan' , 'anurag']
hello = ['hello ' + name for name in names]
print(hello)

# try:
#     # Code that might cause an error
#     num = int(input("Enter a number: "))
#     result = 10 / num
#     print("Result:", result)

# except ZeroDivisionError:
#     # Runs if user enters 0
#     print("Error: Cannot divide by zero")

# except ValueError:
#     # Runs if input is not a number
#     print("Error: Invalid input, please enter a number")

# finally:
#     # Always runs (whether error occurs or not)
#     print("Execution completed")


### with open(...) as f: automatically closes the file after the block ends

with open("2. Python Basics/myfile.txt", "w") as f:
  f.write("this is my file \n")
  f.write("second line")

with open("2. Python Basics/myfile.txt", "r") as f:
  for line in f:  ### This loop already reads the entire file line by line After the loop ends, the file pointer is at the end (EOF)
    print(line)
  content = f.read()
  # for line in content:
  # print(line)
  print(content)


def addition(a,b):
  return a+b

result = addition(4,5)
print(result)


def argu(num = 1) :
  print(num*2)

argu(6)
argu()

def multi(*args):
  for arg in args:
    print(arg)

multi(1,2,3,4,5,6)  

def divi(**kwargs):
    print(kwargs)

divi(name="anurag",age="23")

add = lambda a,b,c:a+b+c
print(add(1,2,3))


### OOPS
s = "my name is khan"
print(type(s))

class Sample:
    def __init__(self, value):   # constructor
        self.value = value      # variable (attribute)

    def show(self):             # method
        print("Value is:", self.value)

x = Sample(10)
print(x)

x.show()
print(x.value)

class dog(object):
  def __init__(self,breed):
    self.breed = breed

sam = dog(breed="pamerian")
print(sam.breed)

class dog:
  def __init__(self,breed):
    self.breed = breed

sam = dog("pamerian")
print(sam.breed)

class circle:
  pi = 3.14

  def __init__(self,radius):
    self.radius = radius

  def area(self):
    return self.radius*self.radius*circle.pi

abc = circle(10)
print(abc.area())



class Employee:
    company = "Google"   # class variable (static data)

    def __init__(self, name, salary):
        self.name = name        # instance variable
        self.salary = salary    # instance variable

    # 1️⃣ Instance Method
    def show_details(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Company: {Employee.company}")

    # 2️⃣ Class Method
    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name

    # 3️⃣ Static Method
    @staticmethod
    def is_high_salary(salary):
        return salary > 50000


# Creating objects
e1 = Employee("Anurag", 60000)
e2 = Employee("Rahul", 40000)

# Using instance method
e1.show_details()
e2.show_details()

# Using static method
print(Employee.is_high_salary(60000))  # True
print(Employee.is_high_salary(30000))  # False

# Using class method
Employee.change_company("Microsoft")

# Check updated company
e1.show_details()
e2.show_details()


## Numpy

import numpy as np    
my_list = [1,2,3,45,7]
print(my_list)
print(np.array(my_list) )   

my_list_1 = [[1,2,3] , [2,3,4],[3,4,5]]
arr = np.array(my_list_1)
print(np.array(my_list_1))

print(arr.shape)
print(arr.reshape)

print(arr.dtype)

print(np.arange(0, 10))


## Pandas

import pandas as pd

lit = [ 1, 2.5, "string"]
arr1 = pd.Series(lit)
print(arr1)
print(arr1.dtype)
print(arr1.values)

ser1 = pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])
ser2 = pd.Series([1, 2, 5, 4], index=['a', 'b', 'z', 'd'])

print(ser1['a'])
print(ser2)
print(ser1+ser2)  # If a value is missing in either Series → result becomes NaN


df = pd.DataFrame([[1,2,3],[2,3,4],[4,5,6]])
print(df)

df1 = pd.DataFrame([[1,2,3],[2,3,4],[3,4,5]],index= ['a','b','c'],columns=['x','y','z'])
print(df1)

# 👉 .loc is used for label-based indexing

# It selects data using row labels (index) and column names

print(df1.loc['a'])
print(df1.loc['a','x'])

weatherdf4 = pd.read_csv("4. Python Advance/data/weather_2012.csv")
print(weatherdf4.head())
print(weatherdf4.shape)
print(weatherdf4.index)

print(weatherdf4['Date/Time'].head())
type(weatherdf4['Date/Time'])


weatherdf4['Date/Time']= pd.to_datetime(weatherdf4['Date/Time'])
print(weatherdf4['Date/Time'].head())

type(weatherdf4['Date/Time'])

print(weatherdf4.info())
print(weatherdf4['Date/Time'].value_counts().iloc[2])

col = weatherdf4['Weather']
print(type(col))
print(col.head())
# print(weatherdf4.head())

two_cols = weatherdf4[['Weather' , 'Temp (C)']]
print(two_cols.head())

print(weatherdf4.loc[0:5,['Weather','Temp (C)']])
print(weatherdf4.iloc[0:10,2][['Weather','Temp (C)']])

