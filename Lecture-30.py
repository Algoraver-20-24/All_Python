print(3.5 + 1)
print('hi \n there')
print("hi \n there")
x =5
print(type(x))

print(8//3)
#* 8 //3 this is called integer division as well as the florr divison

print(8/3)
#* 8 /3 this is called float division


print(-8//3)
#* this is called floor division 

# * floor is always the lower number

# floor : The greatest integer that is less than or equal to the number.
# -3 ≤ -2.49   ✅
# -2 ≤ -2.49   ❌


# exponential opeartor 
print(2**3)

print(-8%3)
# a = (b × (a // b)) + (a % b)
# -8 = (3 × -3) + remainder
# -8 = -9 + remainder
#* take the floor divison then multiply it by divisor then think of remainder accordingly 


print(8%3)

age = 32
if ( age >= 34):
    print("you are allowed to vote")
elif( age <33):
    print ( " you are godfather")    
else :
    print("you are fool , why to vote ")  
    

# ternary opeartor 

signal = "green"
action = "go"  if signal == "red"      else "stop"
print(action)


# range() is a built-in Python function used to generate a sequence of numbers, 
# most commonly when you want to repeat something a certain number of times.
# range(start, stop, step)



for i in range ( 2 , 12 , 5) :
 print(i)

name = input("enter your name ")
print(name+"Chaturvedi")


while name != "Starc":
    print(name)
    name = input("enter the name")
    

def even1(num):
    """ this fucntion will specify the num s even or not """
    if ( num % 2 == 0):
        return True
    else :
        return False

  
print(even1(7))  
    
    

###* IBUILT FUCNTIONS 

#* 1.)  LIST

# they are heterogenous ie they can store any type of data    
# A list is a Python data type used to store multiple values/items together in a single variable.

marks = [ 1, 2 , 3 ,4 ,5 ,6 ]
print ( marks[0])

print(len(marks))


print(marks[-3])  
print(marks[-6])    


# list slicing (or simply slicing).    

print(marks[1:5])

print(marks[1:7:3])


# * equality comparison opeartor 
## == is checking equality, not simply checking whether the types are identical. 
# Numeric types have special equality rules that allow int and float values representing the same number to compare equal.


a = [1,2,3]
b= a
c=[1,2,3]
d= list(a)
e = a[:]

print(a==b)
print(c==a)
print(d==a)
print(e==a)



a[0] = 100 
print(a==b)
print(c==a)
print(d==a)
print(e==a)

# but similar thing is not possible for the immutable data structures like string and int.
#* Interning means Python may store certain immutable values once and reuse the same object whenever the same value is needed.
print(id(a))
print(id(b))

print(a is b)
print( e is a )

ent = [ 1,2,4]
ent.append([10,20])
print(ent)
ent.extend([30,40])
print(ent)

#* actually new memory location is created
s= "hello world"
print(id(s))
s+= "welcome back"
print(id(s))  


# 1. f-string  #* ( formatted string literal. )

# An f-string is a convenient way to put variables or expressions inside a string.


name = "Anurag"
age = 22

print(f"My name is {name} and I am {age} years old.")



# 3. split()

# split() is used to break a string into smaller pieces and return them as a list.


text = "I love Python"

result = text.split()

print(result)



# 4. join()

# join() does almost the opposite of split().
words = ["I", "love", "Python"]

print(",".join(words))
