#odd or even
n=int(input("enter a number"))
if n%2==0:
    print("Even")
else:
    print("odd")


#print largest of three numbers
n1=int(input("enter a number"))
n2=int(input("enter a number"))
n3=int(input("enter a number"))
if n1>n2 and n1>n3:
    print(n1," is greater")
elif n2>n1 and n2>n3:
    print(n2," is greater")
else:
    print(n3," is greater")

#electricity bill
units = int(input("Enter units consumed: "))
if units <= 100:
    bill = 0
elif units <= 200:
    bill = (units - 100) * 2.25
else:
    bill = (100 * 2.25) + (units - 200) * 4.50
print("Electricity Bill = Rs.", round(bill, 2))

#Leap year
year = int(input("Enter year: "))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")

#Sum of 1 to n
n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum =", total)

#Multiples of 3 and 5
count = 0
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print(i)
        count = count + 1
print("Count =", count)

#Factorial
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print("Factorial =", fact)

#Count the digits
n = int(input("Enter a number: "))
count = 0
while n > 0:
    n = n // 10
    count = count + 1
print("Number of digits =", count)

#Number pyramid
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

#Prime number check
n = int(input("Enter a number: "))
count = 0
if n <= 1:
    print("Not a prime number")
else:
    for i in range(2, n):
        if n % i == 0:
            count = 1
            break
    if count == 0:
        print("Prime number")
    else:
        print("Not a prime number")
