name=input("Enter customer name:")
units=int(input("Enter number of units consumed:"))
if units<=100:
    amount=units*3
elif units<=200:
    amount=(100*3)+(units-100)*5
else:
    amount=(100*3)+(100*5)+(uits-200)*7
meter_rent=50
total_bill=amount+meter_rent
print("\ncustomer Name:",name)
print("Units consumed:",units)
print("Bill amount:",amount)
print("Meter rent:",meter_rent)
print("Total bill:",total_bill)
