print("="*60)
print("\Welcome To love you Zindagi Caffe")
print("="*60)
print("Enter 1 for tea ")
print("Enter 2 for Coffe ")
print("Enter 3 for Juice ")
print("Enter 4 for Cold Drink")

choice=int(input("Enter Your Choice :"))

if choice==1:
    print("1.Milk Tea-\u20B9 20/")
    print("2.Black Tea-\u20B9 30 /")
    print("3.Green Tea-\u20B9 40/")
    print("="*60)
    ch1=int(input("Enter Your choice :"))
    if ch1==1:
        qnt=int(input("Enter your Quantity of Milk Tea :"))
        print("Your order is Recived")
        print(f"Your Finall Bill is \u20B9{20*qnt}")
        print("Thanks visit Agian ")
    elif ch1==2:
        qnt=int(input("Enter Your Quanitity of Black Tea :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{30*qnt}")
        print("Thanks visit Again")
    elif ch1==3:
        qnt=int(input("Enter Your Quanitity of Green tea :"))
        print("Your order is Recived")
        print(f"Your Finall Bill is \u20B9{40*qnt}")
        print("Thanks visit Agian ")
elif choice==2:
    print("1.Black Coffe-\u20B9 70/")
    print("2.Cold Coffe-\u20B9 60 /")
    print("3.Normal Coffe-\u20B9 30/")
    ch1=int(input("Enter Your choice :"))
    if ch1==1:
        qnt=int(input("Enter Your Quanitity of Black coffe :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{70*qnt}")
        print("Thanks visit Again")
    elif ch1==2:
        qnt=int(input("Enter Your Quanitity of cold coffe :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{60*qnt}")
        print("Thanks visit Again")
    elif ch1==3:
        qnt=int(input("Enter Your Quanitity of Normal coffe :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{30*qnt}")
        print("Thanks visit Again")
elif choice==3:
    print("1.Orange Juice-\u20B9 70/")
    print("2.Pineaple Juice -\u20B9 60 /")
    print("3.Mango Juice-\u20B9 30/")
    ch1=int(input("Enter Your choice :"))
    if ch1==1:
        qnt=int(input("Enter Your Quanitity of Orange Juice :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{70*qnt}")
        print("Thanks visit Again")
    elif ch1==2:
        qnt=int(input("Enter Your Quanitity of pineapple:"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{60*qnt}")
        print("Thanks visit Again")
    elif ch1==3:
        qnt=int(input("Enter Your Quanitity of Mango Juice :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{30*qnt}")
        print("Thanks visit Again")
elif choice==4:
    print("1.Sprite-\u20B9 50/")
    print("2.Fruite-\u20B9 50 /")
    print("3.Redbull-\u20B9 115/")
    ch1=int(input("Enter Your choice :"))
    if ch1==1:
        qnt=int(input("Enter Your Quanitity of Sprite :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{50*qnt}")
        print("Thanks visit Again")
    elif ch1==2:
        qnt=int(input("Enter Your Quanitity of Fruite :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{50*qnt}")
        print("Thanks visit Again")
    elif ch1==3:
        qnt=int(input("Enter Your Quanitity of Redbull :"))
        print("Your Order is Recived")
        print(f"Your Finall Bill is \u20B9{115*qnt}")
        print("Thanks visit Again")
else:
    print("Enter Agian Invaild Input")
    
