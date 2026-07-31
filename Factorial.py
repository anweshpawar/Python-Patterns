a = int(input("Enter a number to find it's factoria:"))

if a<0:
    print("Factorial of a negative number is not defined")

else:
    fact = 1
    for i in range(1, a+1):
        fact = fact*i
    print(f"The factoria of {a} is: {fact}")