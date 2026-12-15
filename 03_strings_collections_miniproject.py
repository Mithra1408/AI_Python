results = {
    "Asha": [88, 92, 79],
    "Ravi": [45, 60, 52],
    "Kiran": [35, 48, 41],
    "Meena": [95, 89, 97],
    "Arun": [70, 66, 58]
}
pass_count = 0
topper = ""
highest = 0
for name in results:
    marks = results[name]
    total = sum(marks)
    average = total / 3
    if marks[0] >= 50 and marks[1] >= 50 and marks[2] >= 50:
        result = "Pass"
        pass_count = pass_count + 1
    else:
        result = "Fail"
    print("Student:", name)
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Result:", result)
    print("")
    if total > highest:
        highest = total
        topper = name
pass_percentage = (pass_count / len(results)) * 100
print("Class Topper:", topper)
print("Pass Percentage:", pass_percentage, "%")
