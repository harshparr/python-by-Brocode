principal = 0
rate = 0
time = 0

while True:
    principal = float(input("Enter the  priciple ammount :"))
    if principal <0:
        print("priciple cant less than or equal to zero")
    else:
        break

while True:
    rate = float(input("Enter rate of intrest:"))
    if rate <0:
        print("rate cant less than or equal to zero")
    else:
        break

while True:
    time = int(input("Enter rate of intrest:"))
    if time <0:
        print("time cant less than or equal to zero")
    else:
        break

total = principal * pow((1 + rate / 100) ,time)
print(f"The total interst in {time} yeras is :{total:.2f}₹")