#write A Program student have four subject which on of the subject got hightest marks an which on of the student got lowest marks show me
print("="*60)
s1=int(input("Enter subject 1 Marks :"))
print("-"*60)
s2=int(input("Enter Subject 2 Marks :"))
print("-"*60)
s3=int(input("Enter Subject 3 Marks :"))
print("-"*60)
s4=int(input("Enter subject 4 Marks :"))

if s1>s2 and s1>s3 and s1>s4:
    hm=s1
elif s2>s3 and s2>s4:
    hm=s2
elif s3>s4:
    hm=s3
else:
    hm=s4

if s1<s2 and s1<s2 and s1<s3 and s1<s4:
    lm=s1
elif s2<s3 and s2<s4:
    lm=s2
elif s3<s4:
    lm=s3
else :
    lm=s4

print("="*60)

print(f"Your Higest is :{hm}")
print(f"Your Lowest Marks is :{lm}")