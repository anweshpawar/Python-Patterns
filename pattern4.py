a = int(input("Enter a number: "))
b= 0
for i in range(0, a):
    for j in range(0, i+1):
        b = b +1
        print(b, end = " ")
        
    print("")


"""

output
Enter a number: 4
1 
2 3 
4 5 6 
7 8 9 10 


"""