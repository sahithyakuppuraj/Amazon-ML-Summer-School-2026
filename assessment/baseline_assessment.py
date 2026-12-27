# Amazon ML Summer School 2026
# Week 1 - Baseline Assessment

questions = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. define", "D. fun"],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. bool", "D. list"],
        "answer": "C"
    },
    {
        "question": "What is the output of 5 // 2 in Python?",
        "options": ["A. 2", "B. 2.5", "C. 3", "D. 1"],
        "answer": "A"
    },
    {
        "question": "Which Python library is commonly used for data analysis?",
        "options": ["A. Flask", "B. Pandas", "C. Turtle", "D. Pygame"],
        "answer": "B"
    },
    {
        "question": "What does ML stand for?",
        "options": [
            "A. Machine Learning",
            "B. Multiple Language",
            "C. Main Logic",
            "D. Manual Learning"
        ],
        "answer": "A"
    },
    {
        "question": "Which method is commonly used to display the first five rows of a Pandas DataFrame?",
        "options": ["A. head()", "B. start()", "C. first()", "D. show()"],
        "answer": "A"
    },
    {
        "question": "In supervised learning, training data generally contains:",
        "options": [
            "A. Only images",
            "B. Labeled examples",
            "C. No input data",
            "D. Random instructions"
        ],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!--", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "Which task is an example of classification?",
        "options": [
            "A. Predicting house prices",
            "B. Grouping customers by similarity",
            "C. Identifying spam emails",
            "D. Finding average salary"
        ],
        "answer": "C"
    },
    {
        "question": "What is the main purpose of a test dataset in machine learning?",
        "options": [
            "A. To evaluate model performance on unseen data",
            "B. To delete training data",
            "C. To write Python code",
            "D. To increase file size"
        ],
        "answer": "A"
    }
]


def run_assessment():
    score = 0
    total = len(questions)

    print("=" * 55)
    print(" AMAZON ML SUMMER SCHOOL 2026")
    print(" WEEK 1 - BASELINE ASSESSMENT")
    print("=" * 55)

    print("\nInstructions: Enter A, B, C, or D.")
    input("\nPress Enter to start the assessment...")

    for index, item in enumerate(questions, start=1):
        print(f"\nQuestion {index}: {item['question']}")

        for option in item["options"]:
            print(option)

        while True:
            choice = input("Your answer: ").strip().upper()
            if choice in ["A", "B", "C", "D"]:
                break
            print("Invalid choice. Please enter A, B, C, or D.")

        if choice == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")

    percentage = (score / total) * 100

    print("\n" + "=" * 55)
    print("ASSESSMENT COMPLETED")
    print(f"Your Score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")
    print("=" * 55)

    with open("results/baseline_results.txt", "w") as file:
        file.write("Amazon ML Summer School 2026\n")
        file.write("Week 1 - Baseline Assessment\n")
        file.write(f"Score: {score}/{total}\n")
        file.write(f"Percentage: {percentage:.2f}%\n")

    print("\nResults saved to results/baseline_results.txt")


if __name__ == "__main__":
    run_assessment()