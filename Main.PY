def intro(name):
    print("Hello friend")
    print("My name is ",name)
intro("Nat")

def add(x,y):
    return x+y
def sub(d,e):
    return d-e
def mult(a,b):
    return a*b
def div(g,h):
    return g/h
num1=int(input("enter num1"))
num2=int(input("enter num2"))
print("sum,",add(num1,num2))
print("sub,",sub(num1,num2))
print("mult,",mult(num1,num2))
print("div,",div(num1,num2))