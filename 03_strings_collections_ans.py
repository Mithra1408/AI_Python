#Exercise 1: Palindrome check
word = input("Enter a word: ")
word = word.lower()
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


#Exercise 2: Count vowels
sentence = input("Enter a sentence: ")
count = 0
for ch in sentence:
    if ch.lower() in "aeiou":
        count = count + 1
print("Number of vowels =", count)


#Exercise 3: Email username
email = input("Enter email: ")
pos = email.find("@")
username = email[:pos]
domain = email[pos+1:]
print("Username =", username)
print("Domain =", domain)

#Exercise 4: Marks analyser
marks = [56, 78, 91, 45, 67, 88, 39, 72]
print("Highest =", max(marks))
print("Lowest =", min(marks))
average = sum(marks) / len(marks)
print("Average =", round(average, 2))
count = 0
for mark in marks:
    if mark >= 50:
        count = count + 1
print("Students scored 50 or above =", count)

#Exercise 5: Remove duplicates, keep order
roll_numbers = [105, 101, 103, 101, 108, 105, 110]
new_list = []
for num in roll_numbers:
    if num not in new_list:
        new_list.append(num)
print(new_list)


#Exercise 6: Even and odd lists
even = [n for n in range(1, 21) if n % 2 == 0]
odd = [n for n in range(1, 21) if n % 2 != 0]
print("Even numbers =", even)
print("Odd numbers =", odd)

#Exercise 7: Phone book
phone_book = {
    "Asha": "9876543210",
    "Ravi": "9876543211",
    "Kiran": "9876543212",
    "Meena": "9876543213"
}
name = input("Enter name: ")
print(phone_book.get(name, "Not found"))

#Exercise 8: Word frequency
sentence = input("Enter a sentence: ")
words = sentence.lower().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
for word in counts:
    print(word, "=", counts[word])

#Exercise 9: Common subjects
a = {"Python", "AI", "Drones", "Robotics"}
b = {"AI", "IoT", "Python", "Design"}
print("Common electives =", a & b)
print("All electives =", a | b)
print("Only student A =", a - b)


#Exercise 10: Simple spam checker
spam_words = {"win", "free", "prize", "click", "offer", "lottery"}
message = input("Enter a message: ")
words = message.lower().split()
count = 0
for word in words:
    if word in spam_words:
        count = count + 1
print("Spam words =", count)
if count >= 2:
    print("SPAM")
else:
    print("NOT SPAM")
