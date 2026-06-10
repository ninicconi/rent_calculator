rent = int(input("your flat rent :" ))
food = int(input("the amount of food ordered: "))
electricity_spent = int(input("total electricity spent :"))
charge_per_unit = int(input("charge per unit: "))
people = int(input("the number of people living in the flat : "))

total_bill = electricity_spent * charge_per_unit

result = (food + rent + total_bill) // people

print ("the amount of money each person will pay :", result)

