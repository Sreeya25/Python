def sum(a,b):
    print(a + b)
sum(10,20)
def sub(a,b):
    print(a - b)
sub(20,30)
def mul(a,b):
    print(a * b)
mul(400,20)
def div(a,b):
    print(a / b)
div(100,20)
def mod(a,b):
    print(a % b)


def say_hello():
    print("Welcome to python")
say_hello()
#write a function add(a,b) that return sum of 2 numbers
def add(a,b):
    print("This is add method")
    print(a+b)
add(1,2)


'''write a function area of rectangle(length,width) that returns length * width.call it with values 6 and 4'''
def area_of_rectangle(length,width):
    x = length * width
    return x
print(area_of_rectangle(6,4))
area = area_of_rectangle(6,4)
print(area)


def multiply(a,b,c):
    return a*b*c
x = multiply(10,20,30)
print(x)


def describe_pet(animal, name):
    print("My " + animal + " is named " + name)
describe_pet("Dog", "Sonu")


def power(base, exponent):
    return base ** exponent
print(power(3,2))


def full_name(first, middle, last):
    return first + ' ' + middle + ' ' + last
print(full_name("Shiva", "mani", "gopal"))


def cal_bill(price, quantity):
    total = price * quantity
    if total < 200:
       return total + 40
    return total
#price = int(input("Enter the Price"))
#quantity = int(input("Enter the Quantity"))
#total = cal_bill(price, quantity)
#print(total)
print(cal_bill(int(input("Enter the Price")), int(input("Enter the Quantity"))))


def objective(name,strength1,strength2, strength3):
    print("My name is ",name)
    print("My strengths are ",strength1,strength2,strength3)
objective("Sreeya","hardworking;","quick learner;","adaptable;")
objective(strength1="quick learner;",name="Sreeya",strength2="adaptable;",strength3="hardworking;")



#write a python program to build a simple uber application that has a function called trip details with parameters like driver name, pickup location, drop location, total price. Now call this function using positional arguments once and keyword arguments once.
def trip_details(driver,pick_loc,drop_loc,total_price):
    print("Driver name is",driver)
    print("Pick-up location is",pick_loc)
    print("Drop location is",drop_loc)
    print("Total price is",total_price)
trip_details("Krishna","KPHB","JNTU",11)
trip_details(driver="Krishna",drop_loc="JNTU",total_price=11,pick_loc="KPHB")


def final_amt(amt,dis_amt):
    return amt - dis_amt
print(final_amt(1000,200))
print(final_amt(100,2000))
print(final_amt(dis_amt=100,amt=2000))


def power(base, exponent = 2):
    print("The power is : " base ** exponent)
power(3,2)
power(3,exponent=2)
power(base = 5,exponent=3)


def connect(host,port= 3306,protocol='TCP'):
    print("connecting to port :",port)
    print("using protocol :",protocol)
    print("host :",host)
connect("loaclhost")
connect("loaclhost",1234)
connect("localhost",9870,"SMTP")
connect(host = "abc")
connect(host = "xyz",protocol = "HTTP")
connect(host = "dijf",port = "234",protocol = "HTTP")



#positional arguments
def add(*args):
    print(args)
    print(type(args))
add(10,20,30)

def add(*l):
    sum=0
    for i in l:
        sum+=i
    print(sum)
add(10,20,30)
add(10,20,30,40,50)



def emp_details(**kwargs):
    print(kwargs)
emp_details(emp_name="nandini",emp_id=3884,emp_salary=50000000)
emp_details(emp_name="joshi",emp_id=3844,emp_salary=5000078,emp_designation="HR",emp_department="HR & RD")
emp_details(emp_name="sreeya",emp_id=3834,emp_salary=5000070,emp_designation="MD",emp_department="Infosys company")

def multiply_all(*args):
    prod = 1
    for i in args:
        prod = prod * i
    print(prod)
multiply_all(1,2,3,4,5)


def cal_bill(*bill):
    total_bill = 0
    for i in bill:
        total_bill = total_bill + i
    return total_bill
def app_insurance(*insurance):
    total_claim = 0
    for key,value in insurance.items():
        print(key, ":", value)
        total_claim += value
    return amount - total_claim
def cal_taxes(amount, **tax):
    total_tax = 0
    for key, value in tax:
        print(key, ":", value)
        total_tax += value
    return amount + total_tax
print(calculate_taxes(apply_insurance(calculate_bill(500, 2000, 20000), LIC=1000, Star=4500), SGST=100, CGST=200))


def calculate_total(prices):
    return sum(prices)
def apply_discount(*amount):
    total = amount[0]
    if total > 1500:
        total = total - (total * 0.10)
    return total
def final_bill(**details):
    amount = details.get("amount", 0)
    tax = details.get("tax", 0)
    packing_charge = details.get("packing_charge", 0)
    return amount + tax + packing_charge
prices = [500, 600, 700]
print("Final Payable Bill:",
      final_bill(
          amount=apply_discount(calculate_total(prices)),
          tax=100,
          packing_charge=50
      ))


def cal_total(*charges):
    total = 0
    for charge in charges:
        total += charge
    return total
def apply_discount(*price):
    total = price[0]
    if total > 1500:
        return total - (total * 0.1)
    return total
def final_bill(**details):
    total_bill = 0
    for service, charge in details.items():
        print(service, ":", charge)
        total_bill += charge
    print("your final bill is: Rs", total_bill)
# item1 = int(input("Enter the 1st item price : "))
# item2 = int(input("Enter the 2nd item price : "))
# item3 = int(input("Enter the 3rd item price: "))
# total = cal_total(item1, item2, item3)
# total = apply_discount(total)
# final_bill(total_bill = total, packaging_charges = 250, shipping_charges = 300, GST = 200)
final_bill(total_bill = apply_discount(cal_total(int(input("Enter the 1st item price : ")),
                                                 int(input("Enter the 2nd item price : ")),
                                                 int(input("Enter the 3rd item price : "))))
                     ,packaging_charges = 250, shipping_charges = 300, GST = 200)

