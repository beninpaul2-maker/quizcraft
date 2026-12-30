# QuizCraft - Terminal Quiz Trainer (Week 1)

A command-line quiz game built in Python that loads questions from a plain text file, shuffles them each round, scores your answers fairly, and reviews mistakes at the end.

## Features
- Loads questions from `questions.txt` and safely skips blank or malformed lines.
- Supports case-insensitive matching, whitespace trimming, and multiple accepted answers.
- Shuffles questions every run and lets you choose how many to answer.
- Displays final score, percentage, missed questions with correct answers, and a play-again loop.

## How to Run
Make sure Python 3 is installed, then run:

```bash
python quiz.py
```

## How to Add Questions
Open `questions.txt` and add one entry per line using the format:

```text
Your question here?|Primary Answer
```

To allow multiple accepted answers, separate them with commas:

```text
What port does SSH use?|22,Port 22
```
