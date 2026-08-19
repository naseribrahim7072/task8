def greet_print(name):
    print("Hello, " + name)

def greet_return(name):
    return "Hello, " + name

print("Version 1:")
result1 = greet_print("Nasser")
print(result1)

print("Version 2:")
result2 = greet_return("Nasser")
print(result2)

# return gives the result back so we can store it in a variable, but print only shows the result on the screen.