# Simple Quiz Game in Python

# Questions and answers stored in a list of dictionaries
quiz = [
    {"question": "What is the capital of Nepal?", "answer": "Kathmandu"},
    {"question": "Which language is primarily used for web development?", "answer": "JavaScript"},
    {"question": "What is 5 + 7?", "answer": "12"},
    {"question": "Who developed Python?", "answer": "Guido van Rossum"},
    {"question": "Which planet is known as the Red Planet?", "answer": "Mars"}
]

score = 0

print("Welcome to the Quiz Game!\n")

# Loop through each question
for q in quiz:
    print(q["question"])
    user_answer = input("Your answer: ")

    if user_answer.strip().lower() == q["answer"].lower():
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer is {q['answer']}\n")

# Final score
print(f"Your final score is {score}/{len(quiz)}")
