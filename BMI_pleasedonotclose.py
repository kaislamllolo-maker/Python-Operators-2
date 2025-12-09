weight=int(input("Enter your weight."))
height=float(input("please enter you height in meters"))
bmi=weight/height*height
if bmi <=18.4:
    print("you are underweight ")
elif bmi <= 24.9:
    print("you are healthy") 
else:
    print("you are over weight")