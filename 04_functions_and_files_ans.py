#1. Area of a Circle
import math

def circle_area(r):
    area = math.pi * r ** 2
    return area

result = circle_area(7)

print("Area of circle =", round(result, 2))
#2. Maximum of Three
def max_of_three(a, b, c):
    largest = a

    if b > largest:
        largest = b

    if c > largest:
        largest = c

    return largest

print("Largest number =", max_of_three(12, 45, 30))
#3. CGPA to Percentage
def cgpa_to_percent(cgpa, factor=10):
    return cgpa * factor

print("Percentage =", cgpa_to_percent(8.6))
print("Percentage =", cgpa_to_percent(8.6, 9.5))
#4. Count Vowels with a Function
def count_vowels(text):
    count = 0

    for ch in text:
        if ch.lower() in "aeiou":
            count = count + 1

    return count

print(count_vowels("Hello World"))
print(count_vowels("Python Programming"))
print(count_vowels("Artificial Intelligence"))
#5. List Statistics
def summary(numbers):
    lo = min(numbers)
    hi = max(numbers)
    avg = sum(numbers) / len(numbers)

    return lo, hi, avg

lo, hi, avg = summary([23, 45, 12, 67, 34, 89])

print("Minimum =", lo)
print("Maximum =", hi)
print("Average =", round(avg, 2))
#6. Dice Roller
import random

count = 0

for i in range(10):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    print("Dice:", dice1, dice2)

    if dice1 == dice2:
        count = count + 1

print("Number of doubles =", count)
#7. Save and Read a To-Do List
f = open("todo.txt", "w")

f.write("Complete Python homework\n")
f.write("Practice LeetCode\n")
f.write("Study DSA\n")

f.close()

f = open("todo.txt", "a")

f.write("Revise Python\n")

f.close()

f = open("todo.txt", "r")

for i, task in enumerate(f, start=1):
    print(i, task.strip())

f.close()
#8. Safe Number Input
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))

        except ValueError:
            print("Please enter a valid number")

a = get_number("Enter first number: ")
b = get_number("Enter second number: ")

print("Sum =", a + b)
#9. Safe Division
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b

    print("Answer =", result)

except ValueError:
    print("Please enter numbers only")

except ZeroDivisionError:
    print("Cannot divide by zero")
#10. Accuracy Function
def accuracy(actual, predicted):
    count = 0

    for a, p in zip(actual, predicted):
        if a == p:
            count = count + 1

    result = (count / len(actual)) * 100

    return result

actual = ["rock", "paper", "scissors", "rock", "paper"]

predicted = ["rock", "paper", "rock", "rock", "scissors"]

print("Accuracy =", accuracy(actual, predicted))
