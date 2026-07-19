row = int(input("enter the number of row:"))
columns = int(input("enter the number of columns:"))
symbol = input("enter the symbol to use:")

for x in range(row):
    for y in range(columns):
        print(symbol,end="")
    print()#for next line
    