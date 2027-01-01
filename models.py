import random
from datetime import datetime


class Question:
    """Represents a typed or multiple-choice quiz question."""

    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    @property
    def is_multiple_choice(self):
        return len(self.choices) > 0

    def check(self, user_answer):
        cleaned = user_answer.strip().lower()
        target = self.answer.strip().lower()

        if self.is_multiple_choice and len(cleaned) == 1 and "a" <= cleaned <= "z":
            idx = ord(cleaned) - ord("a")
            if 0 <= idx < len(self.choices):
                return self.choices[idx].strip().lower() == target

        return cleaned == target


class Deck:
    """A named collection of Question objects."""

    def __init__(self, name, questions):
        self.name = name
        self.questions = questions

    @classmethod
    def from_list(cls, name, raw_questions):
        questions = [
            Question(
                text=item["text"],
                answer=item["answer"],
                choices=item.get("choices"),
            )
            for item in raw_questions
        ]
        return cls(name=name, questions=questions)


class QuizSession:
    """Runs one round of a Deck and returns the scored result."""

    def __init__(self, deck):
        self.deck = deck

    def run(self):
        questions = self.deck.questions.copy()
        random.shuffle(questions)
        total = len(questions)
        score = 0
        wrong = []

        print(f"\n--- Starting Deck: {self.deck.name} ({total} questions) ---")

        for index, q in enumerate(questions, start=1):
            print(f"\n[{index}/{total}] {q.text}")
            if q.is_multiple_choice:
                for i, option in enumerate(q.choices):
                    letter = chr(65 + i)
                    print(f"  {letter}) {option}")
                user_answer = input("Your answer (A/B/C/D): ")
            else:
                user_answer = input("Your answer: ")

            if q.check(user_answer):
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! Correct answer: {q.answer}")
                wrong.append(q)

        pct = (score / total) * 100 if total > 0 else 0
        print("\n" + "=" * 45)
        print(f"  RESULTS: {self.deck.name}")
        print("=" * 45)
        print(f"Score:      {score} / {total} ({pct:.1f}%)")
        if wrong:
            print("\nMissed Questions:")
            for item in wrong:
                print(f"  - {item.text} -> {item.answer}")
        else:
            print("Flawless run!")
        print("=" * 45)

        return {
            "deck": self.deck.name,
            "score": score,
            "total": total,
            "date": datetime.now().isoformat(timespec="seconds"),
        }
