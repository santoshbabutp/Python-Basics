print("bmi calculator")
weight=float(input("enter a weight(kg): "))
height=float(input("enter a height(m): " ))
bmi=weight/(height**2)
print("your bmi is",round(bmi,2))
if bmi<18.5:
    print("you are underweight")
elif bmi>=18.5 and bmi<24.9:
    print("you are normal weight")
elif bmi>=24.9 and bmi<29.9:
    print("you are overweight")
else:
    print("you are obese")