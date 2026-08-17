def greet():
    print("Hi")
say_greet = greet
say_greet()


def outer():
    m = "Hello"
    def inner():
        print(m)
    inner()
outer()


def greet():
    def inner():
        print("Helloooo")
    return inner
func = greet()
func()


def outer():
    def inner():
        print("Hi")
    inner()
    return inner
func = outer()
func()

def greet(name):
    print("My name is", name)
def m1():
    print("Hi!")


''' 1. Create a function place_order(item)
    Write a decorator that prints:
    * “Function started” before execution
    * “Function ended” after execution
2.     Create a function greet(name)
    Write a decorator that adds:
    * “Welcome!” before
    * “Have a nice day!” after
3.     Create a function transfer_money()
    Write a decorator that prints:
    * “Transaction started”
    * “Transaction successful” / “Transaction failed” '''

def order_decorator(func):
    def wrapper(item):
        print("Function started")
        func(item)
        print("Function ended")
    return wrapper
def place_order(item):
    print(f"Order placed for {item}")




def greet_decorator(func):
    def wrapper(name):
        print("Welcome!")
        func(name)
        print("Have a nice day!")
    return wrapper
def greet(name):
    print(f"Hello, {name}")
greet("Sreeya")


'''Create a function start_system()
    Write a decorator that prints:
    * “System starting…” before execution
    * “System started successfully” after execution'''
def start_system():
    print("starting system.")
def dec1(func):
    def wrapper1():
        func()
        print("System started.")
    return wrapper1
start_system=dec1(start_system)
start_system()

'''Create a function show_message()
    Write a decorator that prints:
    * “Welcome!” before
    * “Goodbye!” after'''

def show_message():
    print("welcome message")
def dec2(func):
    def wrapper2():
        print("welcome!")
        func()
        print("Done displaying the message")
    return wrapper2
show_message=dec2(show_message)
show_message()


'''Create a function make_payment()
    Write a decorator that prints:
    * “Payment initiated”
    * “Payment successful”'''
def make_payment():
    print("Payment initiated")
def dec3(func):
    def wrapper3():
        func()
        print("Payment successful")
    return wrapper3
make_payment=dec3(make_payment)
make_payment()


def decorator1(func):
    def wrapper(*args, **kwargs):
        print("before calling")
        func(*args, **kwargs)
        print("after calling")
    return wrapper

def add(a,b):
    print(a+b)
add=decorator1(add)
add(10,20)

@decorator1
def add(a,b):
    print(a+b)
add(10,20)

'''Create a function get_message() that returns "hello user".
 Write a decorator using @ syntax that converts the output to uppercase.'''
def get_message(func):
    def wrapper(*args, **kwargs):
        res=func(*args, **kwargs)
        return str(res).upper()
    return wrapper
def greet(name):
    return f"Hello, {name}!"
print(greet("Nandini"))

'''Create a function get_number() that returns 10
    Use a decorator to return double the value.'''
def double_result(func):
    def wrapper():
        return func() * 2
    return wrapper
@double_result
def get_number():
    return 10
print(get_number())
'''Create a function place_order(item)
    Use a decorator to print:
    * “Order process started”
    * “Order process completed”'''
def order_decorator(func):
    def wrapper(item):
        print("Order process started")
        func(item)
        print("Order process completed")
    return wrapper
@order_decorator
def place_order(item):
    print(f"Order placed for {item}")
place_order("Laptop")



def login_decorator(func):
    def wrapper(username):
        print("Authenticating user...")
        func(username)
        print("Login successful")
    return wrapper
@login_decorator
def login(username):
    print("Welcome", username)
login("Sreeya")


def message_decorator(func):
    def wrapper(msg):
        print("Sending message...")
        func(msg)
        print("Message sent")
    return wrapper
@message_decorator
def send_message(msg):
    print(msg)
send_message("Hello")



def sum_decorator(func):
    def wrapper(a, b):
        print("Calculating sum...")
        result = func(a, b)
        print("Calculation done")
        return result
    return wrapper
@sum_decorator
def add(a, b):
    return a + b
print(add(10, 20))


def discount_decorator(func):
    def wrapper(price):
        print("Applying discount...")
        result = func(price)
        print("Discount applied")
        return result
    return wrapper
@discount_decorator
def apply_discount(price):
    return price * 0.9
print(apply_discount(1000))


'''A banking application has a function check_balance(). Create two decorators: verify_user, which prints "User verified",
and log_transaction, which prints "Transaction logged". Apply both decorators to check_balance() and display 
"Balance displayed" from the original function.'''

def verify_user(func):
    def wrapper():
        print("User verified")
        func()
    return wrapper
def log_transaction(func):
    def wrapper():
        print("Transaction logged")
        func()
    return wrapper
@verify_user
@log_transaction
def check_balance():
    print("Balance displayed")
check_balance()


'''An online examination system has a function start_exam(student). Before allowing the student to start the exam, 
the system must verify the student’s login and then log the exam activity. Create two decorators, login_required and 
log_activity, and apply both decorators to start_exam(). The function should finally display "Exam started for <student>".'''

def login_required(func):
    def wrapper(student):
        print("Login verified")
        func(student)
    return wrapper
def log_activity(func):
    def wrapper(student):
        print("Exam activity logged")
        func(student)
    return wrapper
@login_required
@log_activity
def start_exam(student):
    print("Exam started for", student)
start_exam("Sreeya")


'''An online shopping application has a function place_order(). Create two decorators: login_check to print "Login verified" 
and order_log to print "Order recorded". Apply both decorators to place_order() and display "Order placed successfully" 
from the original function.'''

def login_check(func):
    def wrapper():
        print("Login verified")
        func()
    return wrapper
def order_log(func):
    def wrapper():
        print("Order recorded")
        func()
    return wrapper
@login_check
@order_log
def place_order():
    print("Order placed successfully")
place_order()