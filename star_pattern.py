a = int(input("Enter a number: "))
b = 1
for i in range(1, a+1):
    print(" "*(a-i)+b*"*")
    b= b+2