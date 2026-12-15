days = int(input("Enter number of days: "))
cost = float(input("Enter cost per day: "))
dinners = int(input("Enter number of special dinners: "))
food_cost = days * cost
special_cost = dinners * 60
total = food_cost + special_cost
gst = (total * 5 )/ 100
grand_total = total + gst
print("")
print("MESS BILL")
print("Food Cost = Rs.", round(food_cost, 2))
print("Special Dinner Cost = Rs.", round(special_cost, 2))
print("GST (5%) = Rs.", round(gst, 2))
print("Grand Total = Rs.", round(grand_total, 2))
