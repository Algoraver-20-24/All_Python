tup = ( 1,2,3,4,5)
print(tup[1])

print(tup[1:4])
print(tup[4:1:-1])

# tuples are immutable unlike list

# they are also knoen as read only list , they are 10 times faster

tup1 = ( 1,2,3,4)
tup2 = tup + tup1   # this whole will be new object 

t2 = (5,)  #* a coma is necessary
print(type(t2))


l3 = 1,2,3,3
print(type(l3))
#* A tuple is defined by commas; parentheses are often used to make the grouping explicit.
# this is called tuple packing.

# tupl unpacking
a,b,c,d = l3
print(a)
print(b)


def foo() :
    a = 1 
    b = 2 
    c = 3
    return a,b,c

x,y,z = foo()

print("x","y","z")
print(x,y,z)



#* Dictionary

# dic = {}
# dic1 = dict()
# they are unordered therefore no indexing

dic = { "p" : 1 , "q" : 2 , "r" : 3}
print(dic)

# get() is a dictionary method used to retrieve the value associated with a key without 
# raising a KeyError if the key doesn't exist. It can optionally return a default value instead.


print(dic.get("r",0))
print(dic.get("t"))

#* since keys are immutable , therefore use immutabble data strcutres for it such as int , str , float , dict etc

# Hashing helps locate a dictionary entry; it does not create the value associated with a missing key.

print(hash("main"))
print(hash("r"))


# hash() answers:

# "What is the hash value of this object?"

# Dictionary lookup answers:

# "Does this key exist, and if so, what value is associated with it?"


dic.pop("q")
print(dic)

dic[(12,3)] = "tuple"

print(dic)

print(dic.items())  # this will return the key value in tuple 

for i in dic.items():
    print(i)
    
for i,v in dic.items():
    print(i,v)    
    
EMP_DB = { 
          'HR' :{
              1 : 101,
              2 : 202
          },
          'Tech' :{
              3:303,
              4:404
          },
          'Sales' :
              {5:5000,6:6000}}

#  the task is to fidn the avergae of the salary in evry dept 

for dept in EMP_DB :
    total = 0
    for emp in EMP_DB[dept] :
        total += EMP_DB[dept][emp]
    avg = total/len(EMP_DB[dept])
    print(dept ,avg)
    
for dept in EMP_DB:
    values = list(EMP_DB[dept].values())    
    print(dept,sum(values)/len(EMP_DB[dept]))
    
    
    
# * SETS

sentence = "be the change you want to see in the world"
print(len(sentence.split(" ")))
print(set(sentence.split(" ")))



#* FUNCTIONAL PROGRAMMING 

def cube(x) :
    return x**3

#  this is called anonymous fucntion
func = (lambda x : x**3)
print((lambda x : x**3) (4))
print ( func (5))

whole_square = (lambda x,y : x**2 + y **2 + 2*x*y)
print(whole_square(2,3))


# * imp : higher order fucntions are those which return another fucntion or takes another fucntion as an argument 
#  evry thing in python is an object , if it is a fucntion then it is of class fucntion 

def create_multiple (num):
 return lambda n : num*n 

mul_7 = create_multiple(7)
ans = mul_7(5)
print(ans)


def content(x):
  x[0] = 12
  return x

x= [1,2,3]
print(x)
print(content(x))  # here we have made the change in the refernce only
print(x)


def content1(x):
    x = [4,5,6]
    return x

x = [1,2,3,4]
print(x)
print(content1(x))  # actually here new list will be returned
print(x)


# * also we weere able to chaneg since lsit was mutable though they all are passed by refernce only

ans = 0
def func1(x,y):
    global ans
    ans = x+y 
    return ans

print(ans)
print(func1(2,3))
print(ans)

# * global tells Python that when you assign to that variable,
# * you mean the global variable rather than creating a new local variable.



#* do search about it fucntion programming paradigm

#  map , filter , reduce 


lst = [1,2,4,5,6,7]
#map ()  # does one to one mapping  ie Take each element from an iterable, pass it through a function, and produce the transformed results.

m = map ( lambda x : x**2 , lst)
print(lst)
print(list(m))

heights = [ 152 , 182 , 175 , 165 , 170, 146, 151 , 167 , 189]
def size(height):
    if height >= 140 and height <= 155:
       return "small"
    elif height >= 156 and height <= 170 :
        return "medium"
        
    else :
        return "huge_ass" 

map1 = map(size,heights)        
print(list(map1))


print(list(filter(lambda h : h  >=160 , heights) )) # filter will return the elements which satisfy the condition

# * REDUCE
from functools import reduce
print(reduce(lambda x,y : x+y  , heights) )

x = [1,2,3,4,6]
y = [2,3,4,5]

print(type(zip(x,y)))
print(list(zip(x,y)))
    
    
