#ask the user the input
num1=int(input("Enter the first number: " ))
op=input("Enter the operator: "  )
num2=int(input("Enter the second number: " ))   
#perform calculation based on the operation
if op =="*":
    print(num1 *num2)
elif op =="/":
    print(num1 / num2)
elif op =="-":
    print(num1 - num2)
elif op =="+":
    print(num1 + num2)
else:
    print("invalid operator,try again")