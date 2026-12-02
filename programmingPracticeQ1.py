#Q15. Write A Program  to input name of product ,qnt and Rate and create invoice with gst


print("="*55)
pn=input("Enter Name of Product :")
print("-"*55)
pq=int(input("Enter Qnt of product :"))
print("-"*55)
pr=int(input("Enter Rate of product :"))
print("-"*55)
noc=input("Enter Name of customer :")

tot=pq*pr
gst=tot*18/100
bill=tot+gst

print("="*55)
print("-----------------Your final bill------------------------- ")
print("="*55)
print(f"Name of customer :{noc}")
print(f"Name of Product :{pn}")
print(f"Qty of Product  :{pq}")
print(f"Rate of product :{pr}")
print(f"Gst of Product  :{gst}")
print(f"bill of product :{bill}")