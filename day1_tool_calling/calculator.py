def calculator(a, b, operation):
    if operation=="add":
        return a+b
    elif operation=="subtract":
        return a-b
    elif operation=="multiply":
        return a*b
    elif operation=="divide":
        if(b==0):
            raise ValueError("Division by zero")
        return a/b
    else:
        raise ValueError("Unsupported operation")

# print(calculator(125, 36, "multiply"))
# print(calculator(100, 20, "divide"))