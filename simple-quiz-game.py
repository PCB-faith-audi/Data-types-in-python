def quiz_game():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C"
        },
        {
            "question": "Which language is this quiz written in?",
            "options": ["A) Java", "B) Python", "C) C++", "D) Ruby"],
            "answer": "B"
        },
        {
            "question": "Who created Microsoft?",
            "options": ["A) Steve Jobs", "B) Bill Gates", "C) Mark Zuckerberg", "D) Elon Musk"],
            "answer": "B"
        }
    ]
    score = 0
    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)
        answer = input("Your answer (A/B/C/D): ").upper()
        if answer.upper() == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print("❌ Wrong!")
    print(f"\nYour final score is {score} out of {len(questions)}.")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again == "yes":
        quiz_game()

quiz_game()