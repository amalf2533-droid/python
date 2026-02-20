#grade calculation
marks=int(input("Enter your marks(out of 50)"))
if marks>40 and marks<=50:
    print("grade A")
elif marks>30 and marks<=40:
    print("grade B")
elif marks>20 and marks<=30:
    print("grade C")
if marks<=20:
    print("failed")
