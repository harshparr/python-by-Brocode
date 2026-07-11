weight = float(input("enter your weight :"))
unit = input("enter Unit kilogram or pounds (type K or L):")

if unit == "K":
    weight = weight * 2.205
    unit = "lbs."
    print(f"your weight is :{round(weight,1)} {unit}:")

elif unit =="L":
    weight = weight /2.205
    unit = "kgs."
    print(f"your weight is :{round(weight,1)} {unit}:")

else:
    print(f"{unit} is not valid :(")
