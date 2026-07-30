row = int(input("Enter number of column: "))
col = int(input("Enter number of row: "))
b = 1
arr=[[] for k in range(row)]
for h in arr:
    for e in range(0, col):
        h.append(0)
# print(arr)

for i in range (0, row):
    for j in range(0, col):
        arr[i][j]= b
        # print(b)
        b = b+1
# print(arr, end= "\n \n")


m, n = 0, 0
c = 0
while ((c<col)|(n<row)):
    for m in range(row):
        if m%2!=0:
            print(arr[m][-(n+1)], end= " ")
        else:
            print(arr[m][n], end = " ")
    print("")
    c= c+1
    n = n+1