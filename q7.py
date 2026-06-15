name=input("Enter name")
age=int(input("Enter age"))
meal input("do you want to add meal(yes/No)")
if (meal=="yes"):
 print("meal added")
 meal_price=200
elif(meal=='no'):
 print('no extra charges')
 meal_price=0
print("choose which class :\n1.first class \n2.second class \n3.sleeper class\n")  
choice=input("Enter choice(1/2/3):")
if(choice=="1"):
 ticket_price=1500
elif(choice=="2"):
 ticket_price=1000
elif(choice=="3"):
 ticket_price=500
if(age<5):
 print("ticket is free")
 ticket_price=ticket_price-ticket_price
elif(age>60):
 print("20% discount")
 ticket_price=ticket_price-(ticket_price*0.20)
final_price=ticket_price+meal_price
print(name)
print(age) 
print("final price=",final_price)
print("meal added=,meal")
print("enjoy your journey")
