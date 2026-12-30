import random


def load_questions(path):
    """Read questions from a text file in 'question|answer' format."""
    questions = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_num, raw_line in enumerate(file, start=1):
                line = raw_line.strip()
                if not line:
                    continue

                if "|" not in line:
                    print(f"Warning: Skipping line {line_num} (missing '|' separator).")
                    continue

                question_text, answer_part = line.split("|", 1)
                question_text = question_text.strip()
                answers = [a.strip() for a in answer_part.split(",") if a.strip()]

                if not question_text or not answers:
                    print(f"Warning: Skipping line {line_num} (empty question or answer).")
                    continue

                questions.append({
                    "question": question_text,
                    "answers": answers,
                })
    except FileNotFoundError:
        print(f"Error: Could not find '{path}'.")
    return questions


def ask_question(q):
    """Display one question, read user input, and return True if correct."""
    print(f"\nQ: {q['question']}")
    user_answer = input("Your answer: ").strip().lower()
    accepted = [ans.lower() for ans in q["answers"]]
    return user_answer in accepted


def show_summary(score, total, wrong_questions):
    """Print final score, percentage, and any missed questions."""
    percentage = (score / total) * 100 if total > 0 else 0
    print("\n" + "=" * 45)
    print("                 QUIZ SUMMARY")
    print("=" * 45)
    print(f"Score:      {score} / {total}")
    print(f"Percentage: {percentage:.1f}%")

    if wrong_questions:
        print("\nReview Missed Questions:")
        for item in wrong_questions:
            correct_str = " / ".join(item["answers"])
            print(f"  - {item['question']}")
            print(f"    Correct answer: {correct_str}")
    else:
        print("\nFlawless run! All answers were correct.")
    print("=" * 45)


def get_question_count(max_questions):
    """Prompt the user for how many questions they want to attempt."""
    while True:
        choice = input(
            f"\nHow many questions would you like to answer? (1-{max_questions}, Enter for all): "
        ).strip()
        if not choice:
            return max_questions
        if choice.isdigit() and 1 <= int(choice) <= max_questions:
            return int(choice)
        print(f"Please enter a number between 1 and {max_questions}.")


def run_quiz(questions):
    """Shuffle questions, run one quiz session, and display the summary."""
    count = get_question_count(len(questions))
    selected = questions.copy()
    random.shuffle(selected)
    selected = selected[:count]

    score = 0
    wrong_questions = []

    for index, q in enumerate(selected, start=1):
        print(f"\n[{index}/{count}]", end="")
        if ask_question(q):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answers'][0]}")
            wrong_questions.append(q)

    show_summary(score, count, wrong_questions)


def main():
    questions = load_questions("questions.txt")
    if not questions:
        print("No valid questions loaded. Exiting.")
        return

    print(f"Welcome to QuizCraft! Loaded {len(questions)} questions.")

    while True:
        run_quiz(questions)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing QuizCraft!")
            break


if __name__ == "__main__":
    main()
