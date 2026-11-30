#iterator
'''
a = [1,2,3]
print(a)
b = iter(a)
print(next(b))
print(next(b))
print(next(b))
print(next(b))
'''

#generator
'''
def calc(*a):
    b = 0
    for i in a:
        b=b+i
        yield b
for i in calc(1,2,3,4):
    print(i)
'''

#Closure
'''
def add1(a1):
    def add2(a2):
        return a1+a2
    return add2
fun = add1(5)
print(fun(5))

def add1(a1):
    def add2(a2):
        def add3(a3):
            return a1+a2+a3
        return add3
    return add2
fun1 = add1(5)
fun2 = fun1(5)
fun3 = fun2(5)
print(fun3)
'''

#decorator

def addition(add):
    return add
@addition
def sum1():
    print("hi")
sum1()








