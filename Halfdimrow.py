row = int(input("Enter the number of rows:"))
if row%2 == 0:
    halfdimrow = int(row/2)
else:
    halfdimrow = int(row/2)+1
space = halfdimrow - 1

for i in range(1, halfdimrow + 1):
    for j in range(1, space + 1):
        print(end = " ")
    space = space - 1
    num = 1
    for j in range(2*i-1):
        print(end = str(num))
        num = num + 1
    print()
space = 1
for i in range(1, halfdimrow):
    for j in range(1, space + 1):
        print(end = " ")
    space = space + 1
    num = 1
    for j in range(1, 2 * (halfdimrow - i)):
        print(end = str(num))
        num = num + 1
    print()