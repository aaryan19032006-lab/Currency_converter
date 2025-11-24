print("Available currencies:","\n","1: USD","\n","2: INR","\n","3: EUR")
h=int(input("Enter the no. of currency you want converted:"))
m=int(input("Enter the no. of currency you want to convert to :"))
p=int(input("Enter amount:"))
if h==1 and m==2:
    print(p,"USD is equal to",p*87,"INR")
elif h==1 and m==3:
    print(p,"USD is equal to",p*0.87,"EUR")
elif h==2 and m==3:
    print(p,"INR is equal to",p*0.0097,"EUR")
elif h==3 and m==1:
    print(p,"EUR is equal to",p*1.15,"USD")
elif h==3 and m==2:
    print(p,"EUR is equal to",p*102.97,"INR")
elif h==2 and m==1:
    print(p,"INR is equal to",p*0.011,"USD")
else:print("None")