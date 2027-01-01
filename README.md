# QuizCraft - Flashcard & Quiz Trainer

A modular Python terminal quiz trainer built across the SkillMe Python Internship.

## Week 2: Decks, Classes & Saved Progress
- **Modular structure**: `models.py` (`Question`, `Deck`, `QuizSession`), `storage.py` (JSON load/save & stats), and `main.py` (menu UI).
- **Multiple decks & question types**: Supports both typed answers and A/B/C/D multiple-choice questions loaded from `decks.json`.
- **Per-player stats**: Automatically creates and updates `progress.json` to track attempts and best scores per player and per deck.

### How to Run (Week 2)
```bash
python main.py
```

## Week 1: Terminal Quiz from a Text File
Run the original single-file quiz with:
```bash
python quiz.py
```
