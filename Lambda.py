s = [("Joshi", 80), ("Nandini", 90), ("Sreeya", 85), ("Anu", 95)]
l1=sorted(s, key = lambda x : x[0])
l2=sorted(s, key = lambda x : x[1], reverse = True)
print(l1)
print(l2)


l = ["anu", "nandini", "joshi", "sreeya"]
l1 = sorted(l, key = lambda x : (len(x),x))
print(l1)

from functools import reduce
n = [10,20,30,40]
l1 = filter(lambda x : x%2 == 0 and x % 5 == 0, n)
mapped = map(lambda x : x+5, l1)
p = reduce(lambda a, b : a*b, mapped)
print(p)


'''Given a list of transactions where each transaction contains a type (credit or debit) and
an amount, write a program to filter only the credit transactions,
 apply a 5% bonus to each transaction amount using map(),
 sort the updated transactions in descending order based on the amount,
 and finally compute the total credited amount using reduce().'''
from functools import reduce
transactions = [
    {"type": "credit", "amount": 5000},
    {"type": "debit", "amount": 1500},
    {"type": "credit", "amount": 1000}
]
l=list(map(lambda x:x['amount']*5/100, list(filter(lambda x:x['type']=="credit",transactions))))
l.sort(reverse=True)
print(l)
l1 = reduce(lambda x, y: x + y, l)
print(l1)

'''Given a list of words:
* Filter words that start and end with the same letter
* Convert them to lowercase
* Sort by last character, then length
* Join all words into a single string using reduce()'''
from functools import reduce
words=["sres","joj","Nandini","sos","anna","bob"]
l=list(filter(lambda x:x[0].lower()==x[-1].lower(),words))
lower=list(map(lambda x:x.lower(),l))
lower.sort(key=lambda x: (x[-1],len(x)))
print(l)
print(lower)
print(reduce(lambda x,y: x+""+y,lower))

'''4. Given a list of integers, write a program to:
* Filter numbers divisible by 2 but not by 4
* Add 3 to each using map()
* Sort the result in descending order
* Find the product of all elements using reduce()'''
from functools import reduce
l=[55,89,35,14,22,4,10]
m=list(map(lambda x:x+3,list(filter(lambda x: x%2==0 and x%4!=0,l))))
l1=(sorted(m,reverse=True))
print(l1)
l2=reduce(lambda x,y:x*y,l1)
print(l2)

'''3. Given a list of integers, 
filter numbers divisible by both 2 and 5, 
add 5 to each using map(), 
then find the product using reduce().'''
from functools import reduce
l=[55,89,35,14,22,4,10,30]
l1=list(map(lambda x:x+5,list(filter(lambda x:x%2==0 and x%5==0,l))))
print(reduce(lambda x,y:x*y,l1))


'''1. Given a list of tuples (name, marks), sort the list:
    * first by marks (descending)
    * then by name (ascending)'''
l=[('Nandini',80),
   ('joshi',90),
   ('anu',88),
   ('sreeya',97)]
print(sorted(l,key=lambda x:x[1],reverse=True))
print(sorted(l,key=lambda x:x[0]))



import copy
original = [[1,2], [3,4]]
s = copy.copy(original)
d = copy.deepcopy(original)
original[0][1] = 100
print(s)
print(d)


def cal_total(price, tax = 5, discount = 0):
    total = price + tax - discount
    print(total)
cal_total(100, 20, 0)
cal_total(50,4)
cal_total(200)
cal_total(300, discount = 2)


def create_profile(name, *skills, **details):
    print("Name")
    print("Skills")
    for skills in skills:
        print("-", skills)
    print("Additional Details")
    for key, value in details.items():
        print(f"{key} : {value} ")
create_profile("Sreeya", "Python", "Java", "SQL", age = 21, city = "Hyderabad", experience = 0)


def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a * b
fun = { '+'  : add, '-' : sub, '*' : mul}
o = input("Enter operation")
print(fun[o](20,30))


square = lambda x : x ** 2
print(square(5))
print(square(4))

cube = lambda x : x**3
print(cube(5))

larger = lambda a, b : a if a>b else b
print(larger(40, 30))

l = [3,2,7,42,35,12,94,25]
l.sort(key = lambda x : x)
print(l)

add = lambda x,y : x +y
m = lambda a ,b : a*b + add(a,b)
print(m(20,30))

l = [1,2,3,4]
p = list(map(lambda x : x**2, l))
print(p)

def square(x):
    return x**2
x = list(map(square, l))
print(x)

l = [2,5,7,11]
s = list(map(lambda x : x//2, l))
print(s)

def isEven(x):
    if x%2 == 0:
        return True
    else:
        return False
l = [10,20,25,32,21]
even = list(filter(isEven, l))
print(even)

'''An online store stores product prices in a list.
Write a program using map() to apply a 10% tax to each product price
and display the updated prices. '''
l = [1000,300,550,600]
s = list(map(lambda x: x * 10/100, l))
print(s)

'''A list of usernames is stored in lowercase.
Use map() to format them so that the first letter is uppercase.'''

def my_map(func, lst):
    result = []
    for i in lst:
        x = func(i)
        result.append(x)
    return result
def func(x):
    return x ** 2
lst = [10,2000,400]
print(list(filter(lambda x : x > 300, my_map(func, lst))))



def my_map(func, lst):
    result = []
    for item in lst:
        result.append(func(item))
    return result
nums = [1, 2, 3, 4]
s = list(my_map(lambda x: x*2, filter(lambda x : x%2 == 0,nums)))
print(s)


def greet(name, prefix='Hello', formatter=lambda x: x):
    message = f"{prefix}, {name}"
    return formatter(message)
print(greet("Sreeya"))
print(greet("Sreeya", formatter = str.upper))


student_records = [{'name' : 'Kenny', 'score' : 85}, {'name' : 'Harry', 'score' : 87},
                    {'name' : 'Joe', 'score' : 53}, {'name' : 'Marcus', 'score' : 48},
                   {'name' : 'Clara', 'score' : 90}]

p = filter(lambda x: x['score'] >= 60, student_records)
g = map(lambda x: {**x, 'grade': 'Pass'},p)
final = sorted(g, key = lambda s: s['score'], reverse = True)
print(final)