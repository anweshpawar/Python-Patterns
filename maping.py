import math

min =  math.inf
max = -math.inf

def mapping(min, max, m):
    slope = 180/(max-min)
    angle = slope*(m- min)
    return angle

while True:

    n = float(input("Enter the reading:"))

    if n<=min:
        min = n
    if n>=max:
        max = n

    if max == min:
        pass
    else:
        print("The angle is: ",mapping(min, max, n))