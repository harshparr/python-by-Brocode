principal = 0
rate = 0
time = 0

while principal <= 0:
    principal = float(input("Enter the  priciple ammount :"))
    if principal <0:
        print("priciple cant less than or equal to zero")

while rate <=0:
    rate = float(input("Enter rate of intrest:"))
    if rate <0:
        print("rate cant less than or equal to zero")

while time <=0:
    time = int(input("Enter rate of intrest:"))
    if time <0:
        print("time cant less than or equal to zero")

total = principal * pow((1 + rate / 100),time)
print(f"The total interst in {time} yeras is :{total:.2f}₹")