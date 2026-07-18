temp=float(input("Enter the Temp in Cel or Fahren :"))
unit=input("Enter Unit of temp in (C or F):")

if unit=="C":
    temp=round((9 * temp) / 5+32,2)
    print(f"the temp in Fahren: {temp}F")
elif unit=="F":
    temp=round((temp -32)*5/9,2)
    print(f"the temp in Cel:{temp}C")
else:
    print(f"The {unit} is an invaild of measurment")