#Starting print
print("In this program I have used is and is not operator")

x = 10
y = 20

if (x is y):
    print("x and y have same identity")

y = 30
if (x is not y):    
    print("x and y have different identity")

x = 5.5
if (type(x) is float):
    print("True")
else:
    print("False")

y = "Hi"
if (type(y) is not float):
    print("True")
else:
    print("False")