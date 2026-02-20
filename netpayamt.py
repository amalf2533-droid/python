#read bill amount from user and display discount amount and net payable

n=int(input("Enter bill amount:"))
if n<1000:
    print("no discount")
    print("how much need to purchase to get discount:",1000-n);

if n>=1000 and n<2500:
    b=(5/100)*n
    c=1000-b
    print("dicount amount:",c)
if n>=2500 and n<3000:
    b=(10/100)*n
    c=1000-b
    print("dicount amount:",c)
if n>=3000 and n<5000:
    b=(15/100)*n
    c=1000-b
    print("dicount amount:",c)
