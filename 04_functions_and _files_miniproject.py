questions = {
    "What does AI stand for?": "artificial intelligence",
    "Which language are we learning?": "python",
    "What does CPU stand for?": "central processing unit",
    "Which data type stores True or False?": "bool",
    "What does HTML stand for?": "hypertext markup language"
}

name = input("Enter your name: ")

score = 0

for question, answer in questions.items():
    reply = input(question + " ")

    if reply.strip().lower() == answer:
        print("Correct!")
        score = score + 1
    else:
        print("Wrong!")

print("Your score =", score, "/ 5")

if score == 5:
    print("Excellent")
elif score >= 3:
    print("Good")
else:
    print("Keep practising")

f = open("scores.txt", "a")
f.write(name + " - " + str(score) + "/5\n")
f.close()

print("Score saved successfully!")
