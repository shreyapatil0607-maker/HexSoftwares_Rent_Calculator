# python project(Rent Calculator)
# person-3
# total rent
# food charges
# water charges
# electricity charges

Total_rent = int(input("Enter the total rent="))
food = int(input("Enter the total food charges="))
water = int(input("Enter the total water charges="))
E_charges = int(input("Enter the total electricity charges="))
person = int(input("Enter the number of person living in room ="))

total_Amount = (Total_rent + food + water + E_charges)//person
print("Each person will pay=",total_Amount)


