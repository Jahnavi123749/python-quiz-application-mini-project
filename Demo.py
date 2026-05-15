# Advanced Quiz Application in Core Python

import time

# Questions, options, and answers
quiz_questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "2. Which keyword is used to create a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "3. What is the output of 5 + 3?",
        "options": ["A. 6", "B. 7", "C. 8", "D. 9"],
        "answer": "C"
    },
    {
        "question": "4. Who developed Python?",
        "options": [
            "A. James Gosling",
            "B. Dennis Ritchie",
            "C. Guido van Rossum",
            "D. Elon Musk"
        ],
        "answer": "C"
    },
    {
        "question": "5. Which data type stores True or False values?",
        "options": ["A. int", "B. bool", "C. float", "D. string"],
        "answer": "B"
    }
]

score = 0

print("===================================")
print("     WELCOME TO PYTHON QUIZ")
print("===================================")

name = input("Enter your name: ")
print(f"\nHello {name}! Quiz is starting...")
time.sleep(1)

# Start quiz
for q in quiz_questions:
    print("\n" + q["question"])

    # Print options
    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    # Check answer
    if user_answer == q["answer"]:
        print("✅ Correct Answer!")
        score += 1
    else:
        print("❌ Wrong Answer!")
        print("Correct Answer is:", q["answer"])

# Final Result
print("\n===================================")
print("           QUIZ RESULT")
print("===================================")

print(f"Name  : {name}")
print(f"Score : {score}/{len(quiz_questions)}")

percentage = (score / len(quiz_questions)) * 100
print(f"Percentage : {percentage}%")

# Grade System
if percentage >= 80:
    print("Grade : A")
    print("Excellent Performance 🎉")
elif percentage >= 60:
    print("Grade : B")
    print("Good Job 👍")
elif percentage >= 40:
    print("Grade : C")
    print("Average Performance 🙂")
else:
    print("Grade : Fail")
    print("Better Luck Next Time 😔")

print("\nThank You for Participating!")