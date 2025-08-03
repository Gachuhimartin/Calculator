a=input("Enter a number: ")
b=input("Enter an operation (+, -, *, /): ")
c=input("Enter another number: ")

if b=="+":
    result = float(a) + float(c)
elif b=="-":
    result = float(a) - float(c)
elif b=="*":
    result = float(a) * float(c)
elif b=="/":
    if float(c) != 0:
        result = float(a) / float(c)
    else:
        result = "Error: Division by zero"
else:
    result = "Error: Invalid operation"
print("Result:", result)
