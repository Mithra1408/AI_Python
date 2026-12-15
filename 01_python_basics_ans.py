#Exercise 1: About me
name = "Mithra"
department = "CSE"
age = 19
cgpa = 8.6
print("I am",name," from ",department,",age ",age,",CGPA ",cgpa)
print("")

#Exercise 2: Find the type
print(type(2026))
print(type(98.5))
print(type("2026"))
print(type(False))
print(type(3 > 2))
print("")

#Exercise 3: Total and average
mark1 = float(input("Enter mark 1: "))
mark2 = float(input("Enter mark 2: "))
mark3 = float(input("Enter mark 3: "))

total = mark1 + mark2 + mark3
average = total / 3

print("Total =",total)
print("Average =",average)
print("")

#Exercise 4: Celsius to Fahrenheit
c = float(input("Enter Celsius: "))

f = c * 9 / 5 + 32

print("Fahrenheit =", f)
print("")

#Exercise 5: Area and perimeter
l = float(input("Enter length: "))
b = float(input("Enter breadth: "))

area = l * b
perimeter = 2 * (l + b)

print("Area =", area)
print("Perimeter =", perimeter)
print("")

#Exercise 6: Minutes to hours
n = int(input("Enter minutes: "))

hours = n // 60
minutes = n % 60

print(hours, "hours and", minutes, "minutes")
print("")
#Exercise 7: Swap two numbers
a = 15
b = 40

a, b = b, a

print("a =", a)
print("b =", b)
print("")
#Exercise 8: Simple interest
P = float(input("Enter principal: "))
R = float(input("Enter rate: "))
T = float(input("Enter time: "))

SI = P * R * T / 100
amount = P + SI

print("Simple Interest =", SI)
print("Total Amount =", amount)
print("")

#Exercise 9: Exam eligibility
attendance = float(input("Enter attendance: "))
internal = float(input("Enter internal marks: "))

eligible = attendance >= 75 and internal >= 20

print(eligible)
print("")
#Exercise 10: Model accuracy
correct = int(input("Enter correct predictions: "))
total = int(input("Enter total images: "))

accuracy = (correct / total) * 100

print("Accuracy =", round(accuracy, 1), "%")
