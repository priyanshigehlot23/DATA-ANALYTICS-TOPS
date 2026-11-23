"""Build a console program that 
calculates and displays the final bill for a food delivery order based on order
 value and delivery distance. Prompt the user to enter the order value (Rs ) 
 
 Display the item total, delivery 
an appropriate error message and stopping execution.
Prompt the user to enter the order value (Rs ) and 
delivery distance (km) as separate inputs. Apply these fee 
rules using conditional statements: free delivery if
 order value >= Rs 500; Rs 30 fee if distance <= 5 km; Rs 60 fee if distance > 5 km.
   Display the item total, delivery fee, and final amount payable in a 
   clearly formatted output. Handle the case where the user enters a
     negative distance or negative order value by
 printing an appropriate error message and stopping execution."""
order_value=float(input("enter order value(rs)"))
distance=float(input("enter distance(km)"))
if order_value<0 and distance<0:
    print("invalid value")
else:
    if order_value>500:
     deliveryfee=0
    if distance<=5:
     deliveryfee=30
    if distance>5:
       deliveryfee=60
total=order_value+deliveryfee
print("\n-----FOOD DELIVERY BILL---")
print("item total :rs",order_value)
print("delivery fee  :rs",deliveryfee)
print("--------------------------")
print("total price: ",total)









